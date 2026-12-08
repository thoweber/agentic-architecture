#!/usr/bin/env python3
"""Deterministic guardrail verification for agentic-architecture-guide.md and agentic-architecture-manifesto.md."""

from __future__ import annotations

import re
import sys
from collections import Counter
from pathlib import Path

CANONICAL_HANDLES = (
    "Living Architecture",
    "Quality Attributes First",
    "Just-in-Time Decisions",
    "Power of Small",
    "Full Agentic Lifecycle",
    "Teams Mirror Domains",
)

FORBIDDEN_LEGACY = (
    "ARCHUTECTURE",
    "Seven Conceptual Pillars",
    "three reinforcing architectural pillars",
    "degrade exponentially",
    "Encourage automated",
    "rulesets",
    "delaying irreversible commitments",
    "semantic fitness function",
    "Our Seven Pillars",
    "pre-PR",
)


def check_repeated_bolds(lines: list[str], label: str) -> list[str]:
    bolds: list[tuple[str, int]] = []
    for i, line in enumerate(lines, 1):
        if line.startswith("#") or line.startswith("|") or re.match(r"^>\s*\|", line):
            continue
        cleaned = re.sub(r"^(?:>\s*(?:\*|\d+\.)|\*)\s*\*\*[^*]+\*\*", "", line)
        for match in re.findall(r"\*\*([^*]+)\*\*", cleaned):
            bolds.append((match.lower(), i))
    counts = Counter(term for term, _ in bolds)
    errors = []
    for term, count in counts.items():
        if count > 1:
            locs = [ln for t, ln in bolds if t == term]
            errors.append(f"[{label}] Repeated inline bold '{term}' ({count}x) at lines {locs}")
    return errors


def check_tables_and_mermaid(text: str, lines: list[str], label: str) -> list[str]:
    errors = []
    in_table = False
    expected_cols = 0
    for i, line in enumerate(lines, 1):
        stripped = re.sub(r"^>\s*", "", line).strip()
        if stripped.startswith("|") and stripped.endswith("|"):
            cols = len(stripped.split("|")) - 2
            if not in_table:
                in_table = True
                expected_cols = cols
            elif cols != expected_cols:
                errors.append(f"[{label}] Table column mismatch at line {i}: expected {expected_cols}, got {cols}")
        else:
            in_table = False

    for idx, block in enumerate(re.findall(r"```mermaid\n(.*?)```", text, re.S), 1):
        bad_nodes = re.findall(r"\b[A-Za-z0-9_]+\[[^\"\]]*[()][^\"\]]*\]", block)
        if bad_nodes:
            errors.append(f"[{label}] Mermaid block #{idx} has unquoted parens in node labels: {bad_nodes}")
    return errors


def main() -> int:
    root = Path(__file__).resolve().parents[4]
    guide_path = root / "agentic-architecture-guide.md"
    manifesto_path = root / "agentic-architecture-manifesto.md"

    guide_text = guide_path.read_text(encoding="utf-8")
    guide_lines = guide_text.splitlines()
    manifesto_text = manifesto_path.read_text(encoding="utf-8")
    manifesto_lines = manifesto_text.splitlines()

    errors: list[str] = []

    # 1. Legacy/forbidden strings
    for label, text in [("agentic-architecture-guide.md", guide_text), ("manifesto.md", manifesto_text)]:
        for term in FORBIDDEN_LEGACY:
            if term.lower() in text.lower():
                errors.append(f"[{label}] Forbidden legacy string found: '{term}'")

    # 2. Architectural runway allowed only in §1.4 footnote
    for i, line in enumerate(guide_lines, 1):
        if "architectural runway" in line.lower() and not line.startswith("[^baseline-note]:"):
            errors.append(f"[agentic-architecture-guide.md] 'architectural runway' outside §1.4 footnote at line {i}")
    if "architectural runway" in manifesto_text.lower():
        errors.append("[manifesto.md] 'architectural runway' must not appear in manifesto")

    # 3. Exact 1:1 pillar parity between guide §1.4 and manifesto
    pillar_section = guide_text.split("#### **Eight Conceptual Pillars (What)**")[1]
    g_pillars = re.findall(r"^(?:>\s*)?\d+\.\s+\*\*([^*]+):\*\*", pillar_section, re.M)[:8]
    m_pillars = re.findall(r"^\* \*\*([^*]+):\*\*", manifesto_text.split("### **How We Operate**")[0], re.M)
    if len(g_pillars) != 8 or g_pillars != m_pillars:
        errors.append(f"Pillar parity mismatch: guide={g_pillars} vs manifesto={m_pillars}")

    # 4. Canonical P1..P6 handles outside code/mermaid
    handle_re = re.compile(r"^P[1-6] – (?:" + "|".join(re.escape(h) for h in CANONICAL_HANDLES) + r")")
    in_code = False
    for i, line in enumerate(guide_lines, 1):
        if line.strip().startswith("```"):
            in_code = not in_code
            continue
        if in_code:
            continue
        for match in re.finditer(r"\bP[1-6]\b", line):
            tail = line[match.start() : match.start() + 45]
            if not handle_re.match(tail):
                errors.append(f"[agentic-architecture-guide.md] Non-canonical principle handle at line {i}: '{tail.strip()}'")

    # 5. Valid §X.Y section cross-references
    existing_sections = {m.group(1) for l in guide_lines if (m := re.match(r"^###\s+\*\*(\d+\.\d+)\s+", l))}
    for match in re.finditer(r"§§?\s*(\d+\.\d+)(?:[–-](\d+\.\d+))?", guide_text):
        for grp in (match.group(1), match.group(2)):
            if grp and grp not in existing_sections:
                errors.append(f"[agentic-architecture-guide.md] Broken section cross-reference: §{grp}")

    # 6. Repeated inline bolds & tables/Mermaid
    errors.extend(check_repeated_bolds(guide_lines, "agentic-architecture-guide.md"))
    errors.extend(check_repeated_bolds(manifesto_lines, "manifesto.md"))
    errors.extend(check_tables_and_mermaid(guide_text, guide_lines, "agentic-architecture-guide.md"))

    # 7. Sentence-level overlap warning inside manifesto
    sents = []
    for i, line in enumerate(manifesto_lines, 1):
        if line.startswith("#") or not line.strip():
            continue
        for sent in re.split(r"(?<=[.!?])\s+", line.strip()):
            toks = set(w.lower() for w in re.findall(r"[a-z]{4,}", sent))
            if len(toks) >= 5:
                sents.append((i, toks))
    for a in range(len(sents)):
        for b in range(a + 1, len(sents)):
            l1, t1 = sents[a]
            l2, t2 = sents[b]
            j = len(t1 & t2) / len(t1 | t2)
            if j >= 0.35:
                errors.append(f"[manifesto.md] High internal sentence overlap (J={j:.2f}) between lines {l1} and {l2}")

    if errors:
        print("AUTHOR GUARDRAIL FAILED:")
        for err in errors:
            print(" -", err)
        return 1

    print(
        "OK: verify_prose.py passed "
        f"({len(guide_lines)} guide lines, {len(manifesto_lines)} manifesto lines, "
        f"{len(existing_sections)} sections, 8/8 pillars synced, 0 errors)."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
