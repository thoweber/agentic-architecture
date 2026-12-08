#!/usr/bin/env python3
"""Deterministic prose-tightening and deduplication pipeline using `agy -p`."""

from __future__ import annotations

import argparse
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
import json
import re
import subprocess
import sys
import tempfile
from pathlib import Path

# Match standard Markdown tables and blockquoted tables (`> | ... |`).
TABLE_RE = re.compile(
    r"(?m)^ {0,3}(?:>\s*)*\S[^\n]*\|[^\n]*\n"
    r" {0,3}(?:>\s*)*\|?(?:\s*:?-+:?\s*\|)+\s*(?::?-+:?\s*\|?)?[ \t]*\n"
    r"(?: {0,3}(?:>\s*)*\S[^\n]*\|[^\n]*(?:\n|$))+"
)

TOKEN_RE = re.compile(r"\[\[PRESERVED_(\d+)\]\]")
HEADING_RE = re.compile(r"^(#{1,3})\s+(.*)$")

CLAIMS_SCHEMA = {
    "type": "object",
    "properties": {
        "claims": {"type": "array", "items": {"type": "string"}},
    },
    "required": ["claims"],
}

PLAN_SCHEMA = {
    "type": "object",
    "properties": {
        "sections": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "id": {"type": "string"},
                    "title": {"type": "string"},
                    "keep_claims": {"type": "array", "items": {"type": "string"}},
                    "drop_duplicates": {"type": "array", "items": {"type": "string"}},
                },
                "required": ["id", "title", "keep_claims", "drop_duplicates"],
            },
        }
    },
    "required": ["sections"],
}

AUDIT_SCHEMA = {
    "type": "object",
    "properties": {
        "results": {
            "type": "array",
            "items": {
                "type": "object",
                "properties": {
                    "claim": {"type": "string"},
                    "status": {
                        "type": "string",
                        "enum": ["retained", "partial", "dropped"],
                    },
                    "reason": {"type": "string"},
                },
                "required": ["claim", "status", "reason"],
            },
        }
    },
    "required": ["results"],
}

REWRITE_RULES = """
- Cut throat-clearing openers, meta-transitions, and closing summary paragraphs.
- Replace nominalizations and passive phrasing with direct active verbs.
- Merge redundant bullets; keep concrete examples and numbers intact.
- Preserve every [[PRESERVED_N]] placeholder verbatim on its own line in its logical position. Never alter, duplicate, or omit a placeholder.
- Never mention or re-explain anything listed under EXCLUDE.
- Output only the rewritten section body in Markdown (do not repeat the section heading or introduce new #, ##, or ### headings).
""".strip()


@dataclass
class Section:
    """Represents one parsed Markdown section or passthrough heading."""

    id: str
    heading: str
    title: str
    body: str
    has_hr: bool
    tokens: list[str]
    orig_words: int
    rewrite: bool


def _stash_fenced_blocks(
    md: str, blocks: dict[str, str]
) -> str:
    """Replace CommonMark fenced code blocks with [[PRESERVED_N]] placeholders."""
    lines = md.splitlines(keepends=True)
    out: list[str] = []
    i = 0
    open_re = re.compile(r"^ {0,3}(`{3,}|~{3,})(.*)$")

    while i < len(lines):
        line = lines[i]
        stripped = line.rstrip("\r\n")
        m = open_re.match(stripped)
        if m:
            fence = m.group(1)
            info = m.group(2)
            # CommonMark: backtick fence info strings cannot contain backticks.
            if fence[0] == "`" and "`" in info:
                out.append(line)
                i += 1
                continue

            close_re = re.compile(
                rf"^ {{0,3}}{re.escape(fence[0])}{{{len(fence)},}}[ \t]*$"
            )
            block_lines = [line]
            j = i + 1
            while j < len(lines):
                block_lines.append(lines[j])
                if close_re.match(lines[j].rstrip("\r\n")):
                    j += 1
                    break
                j += 1

            token = f"[[PRESERVED_{len(blocks)}]]"
            blocks[token] = "".join(block_lines).strip("\r\n")
            if out and not out[-1].endswith("\n"):
                out.append("\n")
            out.append(f"{token}\n")
            i = j
        else:
            out.append(line)
            i += 1

    return "".join(out)


def extract_preserved_blocks(md: str) -> tuple[str, dict[str, str]]:
    """Replace fenced code blocks first, then Markdown tables, with placeholders."""
    blocks: dict[str, str] = {}
    text = _stash_fenced_blocks(md, blocks)

    def stash_table(match: re.Match[str]) -> str:
        token = f"[[PRESERVED_{len(blocks)}]]"
        blocks[token] = match.group(0).strip("\r\n")
        return f"\n{token}\n"

    text = TABLE_RE.sub(stash_table, text)
    return text, blocks


def restore_preserved_blocks(
    text: str, expected_tokens: list[str], blocks: dict[str, str], section_title: str
) -> str:
    """Restore placeholders and recover any token accidentally dropped by the model."""
    for token in expected_tokens:
        if token not in text:
            print(
                f"Warning: {token} dropped in '{section_title}', appending to end.",
                file=sys.stderr,
            )
            text = f"{text.rstrip()}\n\n{token}"
        elif text.count(token) > 1:
            first, rest = text.split(token, 1)
            text = first + token + rest.replace(token, "")

    expected_set = set(expected_tokens)

    def replace_match(match: re.Match[str]) -> str:
        tok = match.group(0)
        if tok in expected_set and tok in blocks:
            return blocks[tok]
        return tok

    return TOKEN_RE.sub(replace_match, text)


def count_prose_words(text: str) -> int:
    """Count words outside [[PRESERVED_N]] placeholders."""
    prose_only = TOKEN_RE.sub("", text)
    return len(prose_only.split())


def compute_target_words(orig_words: int, ratio: float) -> int:
    """Compute a prose budget that respects ratio without expanding short sections."""
    if orig_words <= 0:
        return 0
    return max(1, min(orig_words, int(round(orig_words * ratio))))


def split_sections(md: str) -> list[Section]:
    """Split sanitized Markdown on level 1-3 headings while keeping structure intact."""
    lines = md.splitlines()
    raw_chunks: list[tuple[str, list[str]]] = []
    cur_heading = ""
    cur_lines: list[str] = []

    for line in lines:
        if HEADING_RE.match(line):
            if cur_heading or any(ln.strip() for ln in cur_lines):
                raw_chunks.append((cur_heading, cur_lines))
            cur_heading = line
            cur_lines = []
        else:
            cur_lines.append(line)

    if cur_heading or any(ln.strip() for ln in cur_lines):
        raw_chunks.append((cur_heading, cur_lines))

    sections: list[Section] = []
    for idx, (heading, body_lines) in enumerate(raw_chunks):
        raw_body = "\n".join(body_lines).strip()
        has_hr = bool(re.search(r"(?:^|\n)---\s*$", raw_body))
        body = re.sub(r"\n?---\s*$", "", raw_body).strip()
        tokens = [f"[[PRESERVED_{m}]]" for m in TOKEN_RE.findall(body)]
        orig_words = count_prose_words(body)
        if heading:
            m = HEADING_RE.match(heading)
            title = m.group(2).strip() if m else heading.strip()
        else:
            title = "Preamble"

        sections.append(
            Section(
                id=f"sec_{idx}",
                heading=heading,
                title=title,
                body=body,
                has_hr=has_hr,
                tokens=tokens,
                orig_words=orig_words,
                rewrite=orig_words > 0,
            )
        )
    return sections


def _extract_bodies_by_expected_headings(
    reworked_raw: str, sections: list[Section]
) -> dict[str, str]:
    """Map rewritten reworked.md content back to original Section IDs in order."""
    sanitized, blocks = extract_preserved_blocks(reworked_raw)
    lines = sanitized.splitlines()

    expected_headings = [s.heading for s in sections]
    cursor = 0
    # If section 0 had no heading (preamble), capture lines before sections[1].heading
    collected: dict[str, list[str]] = {s.id: [] for s in sections}

    if sections and not sections[0].heading:
        active_id = sections[0].id
        cursor = 1
    else:
        active_id = None

    for line in lines:
        if cursor < len(expected_headings) and line.strip() == expected_headings[cursor].strip():
            active_id = sections[cursor].id
            cursor += 1
        elif active_id is not None:
            collected[active_id].append(line)

    out: dict[str, str] = {}
    for s in sections:
        body = "\n".join(collected[s.id]).strip()
        body = re.sub(r"\n?---\s*$", "", body).strip()
        body = TOKEN_RE.sub(
            lambda m: blocks.get(m.group(0), m.group(0)), body
        )
        out[s.id] = body
    return out


def run_agy(prompt: str, schema_path: Path | None = None, timeout: int = 300) -> str:
    """Run `agy -p` and return plain stdout or serialized structured_output JSON."""
    cmd = ["agy", "-p", prompt]
    if schema_path:
        cmd.extend(["--output-format", "json", "--json-schema", str(schema_path)])
    res = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
    if res.returncode != 0:
        raise RuntimeError(
            f"`agy -p` exited with {res.returncode}: {res.stderr.strip() or res.stdout.strip()}"
        )
    if schema_path:
        try:
            payload = json.loads(res.stdout)
        except json.JSONDecodeError as exc:
            raise RuntimeError(
                f"Invalid JSON from `agy -p`: {res.stdout[:300]}"
            ) from exc
        if "structured_output" not in payload:
            raise RuntimeError(
                f"Missing 'structured_output' in `agy -p` response: {list(payload.keys())}"
            )
        return json.dumps(payload["structured_output"])
    return res.stdout.strip()


def audit_reworked_file(
    reworked_path: Path,
    sections: list[Section],
    plan: dict[str, dict[str, object]],
    audit_schema_path: Path,
    max_workers: int = 8,
) -> tuple[int, int]:
    """Verify reworked.md against keep_claims and flag partial or dropped facts."""
    reworked_raw = reworked_path.read_text(encoding="utf-8")
    reworked_by_id = _extract_bodies_by_expected_headings(reworked_raw, sections)

    targets = [
        (s, plan.get(s.id, {}).get("keep_claims", []))
        for s in sections
        if s.rewrite and plan.get(s.id, {}).get("keep_claims")
    ]

    def audit_one(item: tuple[Section, list[str]]) -> tuple[Section, list[dict]]:
        sec, claims = item
        body = reworked_by_id.get(sec.id, "")
        audit_json = run_agy(
            f"Audit whether each required claim is preserved in the rewritten section "
            f"(including any tables or code blocks).\n"
            f"- 'retained': fact and key specifics are present.\n"
            f"- 'partial': core idea is present, but a concrete detail/number/condition was lost.\n"
            f"- 'dropped': claim is missing or contradicted.\n\n"
            f"SECTION: {sec.title}\n"
            f"REQUIRED CLAIMS:\n{json.dumps(claims)}\n\n"
            f"REWRITTEN SECTION:\n{body}",
            schema_path=audit_schema_path,
        )
        return sec, json.loads(audit_json)["results"]

    dropped_count = 0
    partial_count = 0

    print("\n--- Claim Coverage Audit ---")
    with ThreadPoolExecutor(max_workers=max_workers) as pool:
        results = list(pool.map(audit_one, targets))

    for sec, items in results:
        for item in items:
            status = item["status"]
            if status == "dropped":
                dropped_count += 1
                print(f"[DROPPED] {sec.title}: {item['claim']} -- {item['reason']}")
            elif status == "partial":
                partial_count += 1
                print(f"[PARTIAL] {sec.title}: {item['claim']} -- {item['reason']}")

    if dropped_count == 0 and partial_count == 0:
        print("OK: All keep_claims verified in reworked.md.")
    else:
        print(
            f"Audit summary: {dropped_count} dropped, {partial_count} partial.",
            file=sys.stderr,
        )

    return dropped_count, partial_count


def _build_plan_lookup(
    plan_sections: list[dict],
    rewrite_sections: list[Section],
    extracted_claims: dict[str, list[str]],
) -> dict[str, dict[str, object]]:
    """Map Stage 2 plan back to Section IDs, falling back safely if any ID is omitted."""
    by_id = {s["id"]: s for s in plan_sections if "id" in s}
    by_title = {s["title"]: s for s in plan_sections if "title" in s}

    resolved: dict[str, dict[str, object]] = {}
    for sec in rewrite_sections:
        entry = by_id.get(sec.id) or by_title.get(sec.title)
        if entry is None:
            print(
                f"Warning: Stage 2 plan omitted '{sec.title}' ({sec.id}); keeping extracted claims.",
                file=sys.stderr,
            )
            entry = {
                "id": sec.id,
                "title": sec.title,
                "keep_claims": extracted_claims.get(sec.id, []),
                "drop_duplicates": [],
            }
        resolved[sec.id] = entry
    return resolved


def main(
    input_file: str,
    ratio: float = 0.55,
    output_file: str = "reworked.md",
    max_workers: int = 8,
) -> int:
    source_path = Path(input_file)
    if not source_path.is_file():
        print(f"Error: input file not found: {input_file}", file=sys.stderr)
        return 2
    if ratio <= 0:
        print(f"Error: ratio must be > 0, got {ratio}", file=sys.stderr)
        return 2

    source = source_path.read_text(encoding="utf-8")
    sanitized_md, preserved_blocks = extract_preserved_blocks(source)
    sections = split_sections(sanitized_md)
    rewrite_sections = [s for s in sections if s.rewrite]

    with tempfile.TemporaryDirectory() as tmpdir:
        tmp = Path(tmpdir)
        claims_schema_file = tmp / "claims_schema.json"
        plan_schema_file = tmp / "plan_schema.json"
        audit_schema_file = tmp / "audit_schema.json"
        claims_schema_file.write_text(json.dumps(CLAIMS_SCHEMA), encoding="utf-8")
        plan_schema_file.write_text(json.dumps(PLAN_SCHEMA), encoding="utf-8")
        audit_schema_file.write_text(json.dumps(AUDIT_SCHEMA), encoding="utf-8")

        # Stage 1: Extract atomic claims per section in parallel
        def extract_one(sec: Section) -> tuple[Section, list[str]]:
            claims_json = run_agy(
                f"List the distinct factual claims, steps, or arguments in this section "
                f"as terse bullets (max 15 words each). Treat [[PRESERVED_N]] tokens as "
                f"opaque code/table attachments; do not summarize their syntax.\n\n"
                f"SECTION ID: {sec.id}\nSECTION: {sec.title}\n{sec.body}",
                schema_path=claims_schema_file,
            )
            return sec, json.loads(claims_json)["claims"]

        with ThreadPoolExecutor(max_workers=max_workers) as pool:
            extracted_pairs = list(pool.map(extract_one, rewrite_sections))

        extracted_claims = {sec.id: claims for sec, claims in extracted_pairs}
        extracted_outline = [
            f"### [{sec.id}] {sec.title}\n"
            + "\n".join(f"- {c}" for c in claims)
            for sec, claims in extracted_pairs
        ]

        # Stage 2: Global deduplication & ownership assignment
        plan_json = run_agy(
            "Deduplicate these section outlines. Preserve each section's exact `id` and `title`. "
            "Assign each unique claim to the single most relevant section under `keep_claims`. "
            "Put any repeated point from another section into `drop_duplicates` so it gets deleted there.\n\n"
            + "\n\n".join(extracted_outline),
            schema_path=plan_schema_file,
        )
        plan = _build_plan_lookup(
            json.loads(plan_json)["sections"], rewrite_sections, extracted_claims
        )

        # Stage 3: Isolated, prose-budgeted rewrites + placeholder restoration in parallel
        def rewrite_one(sec: Section) -> tuple[Section, str, int]:
            target_words = compute_target_words(sec.orig_words, ratio)
            spec = plan[sec.id]
            rewritten = run_agy(
                f"Rewrite section '{sec.title}' in at most {target_words} words.\n\n"
                f"KEEP THESE CLAIMS:\n{json.dumps(spec['keep_claims'])}\n\n"
                f"EXCLUDE (COVERED ELSEWHERE):\n{json.dumps(spec['drop_duplicates'])}\n\n"
                f"STYLE RULES:\n{REWRITE_RULES}\n\n"
                f"ORIGINAL TEXT:\n{sec.body}"
            )
            new_prose_words = count_prose_words(rewritten)
            restored = restore_preserved_blocks(
                rewritten, sec.tokens, preserved_blocks, sec.title
            )
            return sec, restored, new_prose_words

        with ThreadPoolExecutor(max_workers=max_workers) as pool:
            rewritten_results = {
                sec.id: (restored, new_words)
                for sec, restored, new_words in pool.map(rewrite_one, rewrite_sections)
            }

        output_blocks: list[str] = []
        for sec in sections:
            if sec.rewrite:
                restored, new_prose_words = rewritten_results[sec.id]
                print(
                    f"{sec.title}: {sec.orig_words} -> {new_prose_words} prose words "
                    f"({len(sec.tokens)} preserved blocks)"
                )
                block = f"{sec.heading}\n\n{restored}" if sec.heading else restored
            else:
                block = sec.heading
            if sec.has_hr:
                block = f"{block}\n\n---" if block else "---"
            output_blocks.append(block)

        output_path = Path(output_file)
        output_path.write_text("\n\n".join(output_blocks) + "\n", encoding="utf-8")

        # Stage 4: Post-rewrite claim coverage audit on reworked.md
        dropped, _ = audit_reworked_file(
            output_path, sections, plan, audit_schema_file, max_workers=max_workers
        )
        return 1 if dropped > 0 else 0


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Deduplicate and tighten Markdown prose while preserving code blocks and tables."
    )
    parser.add_argument("input_file", help="Path to the source Markdown document.")
    parser.add_argument(
        "ratio",
        nargs="?",
        type=float,
        default=0.55,
        help="Target prose word-count multiplier (default: 0.55).",
    )
    parser.add_argument(
        "-o",
        "--output",
        default="reworked.md",
        help="Output Markdown path (default: reworked.md).",
    )
    parser.add_argument(
        "--max-workers",
        type=int,
        default=8,
        help="Maximum concurrent `agy -p` calls (default: 8).",
    )
    return parser.parse_args(argv)


if __name__ == "__main__":
    ns = parse_args()
    sys.exit(main(ns.input_file, ns.ratio, ns.output, ns.max_workers))
