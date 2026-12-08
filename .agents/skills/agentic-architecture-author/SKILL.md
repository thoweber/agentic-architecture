---
name: agentic-architecture-author
description: >-
  Use this skill when authoring, editing, expanding, or reviewing the English prose
  of the Agentic Architecture guide (agentic-architecture-guide.md) or manifesto (agentic-architecture-manifesto.md).
  Enforces conceptual consistency, canonical homes to prevent repetition, principle/pillar alignment,
  and deterministic verification checks.
---

# Agentic Architecture Authoring Skill

Follow this workflow whenever modifying [agentic-architecture-guide.md](../../../agentic-architecture-guide.md) or [agentic-architecture-manifesto.md](../../../agentic-architecture-manifesto.md).

## 1. Load Reference Invariants
Before drafting, read [style-and-model.md](./references/style-and-model.md) to verify the canonical principle handles (`P1`–`P6`), eight pillar titles, canonical concept homes, and technical accuracy standards.

## 2. Check Scope & Conceptual Alignment
1. **Separate the two scopes:** Put *agentic delivery* (coding, testing, and review agents) in Chapters 1–8 and *agentic systems* (runtime agents inside the product) in Chapter 9. Never re-introduce scattered runtime-agent controls into Chapters 3–8; cross-reference Chapter 9 cleanly in one sentence.
2. **Respect the three-layer model:** Principles (*Why*, beliefs/tradeoffs) → Pillars (*What*, observable practices) → Focus Areas (*Where*, Chapters 3–9). Never refer to Focus Areas as "pillars."
3. **Preserve core operating stances:**
   - *"The architect"* is an explicitly assigned, federated role – never a singular job title or mandatory approval queue.
   - Use **adaptable agentic baseline** (never *architectural runway* outside the §1.4 footnote).
   - Distinguish **probabilistic guidance** (*read & interpreted*) from **deterministic guardrails** (*executed & block*), dual-role contracts, and guidance-to-guardrail promotion.
   - Frame review depth around **high-signal human review and earned autonomy** (*reversibility × blast radius × verification maturity*) preceded by **internal agent-to-agent review loops**.
   - Keep main chapters tool- and layout-agnostic; concrete folder examples belong solely in Appendix B.

## 3. Enforce Anti-Repetition & Formatting Discipline
1. **One canonical home per concept:** Check the canonical-home table in [style-and-model.md](./references/style-and-model.md). Do not re-explain a concept outside its canonical home – use a concise `§X.Y` back-reference or explain only the chapter-specific *application*.
2. **Canonical handles only:** Cite principles by exact full handle (e.g., `` `P3 – Just-in-Time Decisions` ``), never by original Continuous Architecture wording or bare `P3` in prose.
3. **First-use-only bolding:** Bold a key inline term only where it is first defined; use plain text or italics on all subsequent uses.
4. **No repeated formulaic phrasing:** Do not re-explain *"stimulus, response, measurement"* after §2.3 (cite `quality attribute scenarios (§2.3)`), vary transition openers across chapters, and keep Appendix A Glossary entries concise rather than duplicating Chapter 1–2 paragraphs.

## 4. Synchronize Related Artifacts
- **Manifesto sync:** If your changes alter the scope, quality attributes, eight pillar titles, or core operating dynamics, update [agentic-architecture-manifesto.md](../../../agentic-architecture-manifesto.md) so it maintains 1:1 pillar-title and conceptual parity with §1.4.
- **Localization cue:** Note any updated sections so the German editions (`agentic-architecture-guide.de.md`, `agentic-architecture-manifesto.de.md`) can be updated using the `agentic-architecture-de-translator` skill.

## 5. Validate Deterministically
Run the verification script from the repository root and resolve every reported issue before finishing:

```bash
python3 .agents/skills/agentic-architecture-author/scripts/verify_prose.py
```
