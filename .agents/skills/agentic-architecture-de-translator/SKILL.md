---
name: agentic-architecture-de-translator
description: >-
  Use this skill when translating, updating, or reviewing the German editions of the
  Agentic Architecture guide (agentic-architecture-guide.de.md) and manifesto (agentic-architecture-manifesto.de.md)
  from their English sources. Enforces the canonical EN-DE glossary, natural German architecture
  register, pillar parity, Appendix A alphabetical sorting, and deterministic verification.
---

# Agentic Architecture German Translation Skill

Follow this workflow whenever creating or updating [agentic-architecture-guide.de.md](../../../agentic-architecture-guide.de.md) or [agentic-architecture-manifesto.de.md](../../../agentic-architecture-manifesto.de.md) from [agentic-architecture-guide.md](../../../agentic-architecture-guide.md) and [agentic-architecture-manifesto.md](../../../agentic-architecture-manifesto.md).

## 1. Load the Canonical EN→DE Glossary
Before translating, read [glossary-en-de.md](./references/glossary-en-de.md) so brand names, English technical loanwords, German principle handles (`P1`–`P6`), and the eight German pillar titles remain consistent across both files.

## 2. Preserve Register, Voice & Idiomatic German
1. **Tone:** Match the authoritative, pragmatic register of German software-architecture literature (*Continuous Architecture*, *arc42*, *DDD*). Never produce word-for-word English calques or passive bureaucratic filler (*„es wird empfohlen, dass…“*).
2. **`KI` vs. `AI`:** Use **KI** in German running prose (*„KI-gestützt“*, *„KI als Sparringspartner“*), while keeping English **AI** in fixed product or taxonomy names (*OWASP Agentic AI threat taxonomy*, *EU AI Act*).
3. **Avoid term collisions:** Keep the canonical distinction between *probabilistische Leitlinien* (guidance – read and interpreted) and *deterministische Guardrails* (guardrails – executed and blocking). Never use *Leitplanken* for guidance.
4. **Inclusive, natural phrasing:** Use crisp active forms and natural German noun phrases (*Ingenieurinnen und Ingenieure*, *Architektin / Architekt* introduced clearly at the role definition in §1.5).

## 3. Enforce Structural & Localization Rules
1. **1:1 German Pillar Parity:** Keep the eight pillar titles in `agentic-architecture-guide.de.md` (§1.4) and `agentic-architecture-manifesto.de.md` character-for-character identical.
2. **Canonical German `P1`–`P6` Handles:** Use the exact German handles from [glossary-en-de.md](./references/glossary-en-de.md) everywhere in prose (e.g., `` `P3 – Just-in-Time-Entscheidungen` ``).
3. **First-Use-Only Bolding:** Bold key inline terms only on their first defining occurrence in `agentic-architecture-guide.de.md`.
4. **Appendix A (Glossary):** Translate all entries and re-sort them alphabetically by their **German** headword.
5. **Appendix B (Repository Blueprint):** Keep technical file and folder names (`ARCHITECTURE.md`, `AGENTS.md`, `domains/ordering/`, `tests/architecture/`) in English; translate all `#` explanatory comments into concise German.
6. **Mermaid & Cross-References:** Translate all Mermaid node and subgraph labels cleanly while preserving quoted `["..."]` labels whenever parentheses or hyphens appear, and keep every `§X.Y` cross-reference synchronized with the German section headings.

## 4. Validate Deterministically
Run the translation verification script from the repository root and fix any reported error before finishing:

```bash
python3 .agents/skills/agentic-architecture-de-translator/scripts/verify_translation.py
```
