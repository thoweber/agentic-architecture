#!/usr/bin/env python3
"""Deterministic guardrail verification for agentic-architecture-guide.de.md and agentic-architecture-manifesto.de.md."""

from __future__ import annotations

import re
import sys
from collections import Counter
from pathlib import Path

CANONICAL_DE_HANDLES = (
    "Lebendige Architektur",
    "Qualitätsattribute zuerst",
    "Just-in-Time-Entscheidungen",
    "Power of Small",
    "Vollständiger agentischer Lebenszyklus",
    "Teams spiegeln Domänen",
)

UNTRANSLATED_MARKERS = (
    "In a Nutshell",
    "Chapter ",
    "Appendix ",
    "Our Eight Pillars",
    "How We Operate",
    "The Continuous Loop",
    "architectural runway",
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
    guide_path = root / "agentic-architecture-guide.de.md"
    manifesto_path = root / "agentic-architecture-manifesto.de.md"

    de_text = guide_path.read_text(encoding="utf-8")
    de_lines = de_text.splitlines()
    m_text = manifesto_path.read_text(encoding="utf-8")
    m_lines = m_text.splitlines()

    errors: list[str] = []

    # 1. No untranslated section headings or legacy English terms
    for label, text in [("agentic-architecture-guide.de.md", de_text), ("manifesto.de.md", m_text)]:
        for marker in UNTRANSLATED_MARKERS:
            if marker in text:
                errors.append(f"[{label}] Untranslated or legacy marker found: '{marker}'")

    # 2. Exact 1:1 German pillar parity between agentic-architecture-guide.de.md §1.4 and manifesto
    pillar_section = de_text.split("#### **Die acht konzeptionellen Pfeiler (Was)**")[1]
    g_pillars = re.findall(r"^> \d+\.\s+\*\*([^*]+):\*\*", pillar_section, re.M)[:8]
    m_pillars = re.findall(r"^\* \*\*([^*]+):\*\*", m_text.split("### **Wie wir arbeiten**")[0], re.M)
    if len(g_pillars) != 8 or g_pillars != m_pillars:
        errors.append(f"German pillar parity mismatch: guide={g_pillars} vs manifesto={m_pillars}")

    # 3. Canonical German P1..P6 handles outside code/mermaid
    handle_re = re.compile(r"^P[1-6] – (?:" + "|".join(re.escape(h) for h in CANONICAL_DE_HANDLES) + r")")
    in_code = False
    for i, line in enumerate(de_lines, 1):
        if line.strip().startswith("```"):
            in_code = not in_code
            continue
        if in_code:
            continue
        for match in re.finditer(r"\bP[1-6]\b", line):
            tail = line[match.start() : match.start() + 50]
            if not handle_re.match(tail):
                errors.append(f"[agentic-architecture-guide.de.md] Non-canonical German principle handle at line {i}: '{tail.strip()}'")

    # 5. Valid §X.Y cross-references
    existing_sections = {m.group(1) for l in de_lines if (m := re.match(r"^###\s+\*\*(\d+\.\d+)\s+", l))}
    for match in re.finditer(r"§§?\s*(\d+\.\d+)(?:[–-](\d+\.\d+))?", de_text):
        for grp in (match.group(1), match.group(2)):
            if grp and grp not in existing_sections:
                errors.append(f"[agentic-architecture-guide.de.md] Broken section cross-reference: §{grp}")

    # 6. Alphabetical order of Appendix A Glossary
    gloss_block = de_text.split("# **Anhang A:")[1].split("# **Anhang B:")[0]
    gloss_terms = re.findall(r"^> \* \*\*([^*]+):\*\*", gloss_block, re.M)
    if gloss_terms != sorted(gloss_terms, key=lambda s: s.lower()):
        errors.append(f"[agentic-architecture-guide.de.md] Appendix A glossary is not sorted alphabetically: {gloss_terms}")

    # 7. Repeated inline bolds & tables/Mermaid
    errors.extend(check_repeated_bolds(de_lines, "agentic-architecture-guide.de.md"))
    errors.extend(check_repeated_bolds(m_lines, "manifesto.de.md"))
    errors.extend(check_tables_and_mermaid(de_text, de_lines, "agentic-architecture-guide.de.md"))

    # 7. Sentence-level overlap inside German manifesto
    sents = []
    for i, line in enumerate(m_lines, 1):
        if line.startswith("#") or not line.strip():
            continue
        for sent in re.split(r"(?<=[.!?])\s+", line.strip()):
            toks = set(w.lower() for w in re.findall(r"[a-zäöüß]{4,}", sent))
            if len(toks) >= 5:
                sents.append((i, toks))
    for a in range(len(sents)):
        for b in range(a + 1, len(sents)):
            l1, t1 = sents[a]
            l2, t2 = sents[b]
            j = len(t1 & t2) / len(t1 | t2)
            if j >= 0.35:
                errors.append(f"[manifesto.de.md] High internal sentence overlap (J={j:.2f}) between lines {l1} and {l2}")

    if errors:
        print("TRANSLATION GUARDRAIL FAILED:")
        for err in errors:
            print(" -", err)
        return 1

    print(
        "OK: verify_translation.py passed "
        f"({len(de_lines)} DE guide lines, {len(m_lines)} DE manifesto lines, "
        f"{len(existing_sections)} sections, {len(gloss_terms)} sorted glossary terms, 8/8 DE pillars synced, 0 errors)."
    )
    return 0


if __name__ == "__main__":
    sys.exit(main())
