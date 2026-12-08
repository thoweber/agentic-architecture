# AGENTS.md – Agentic Architecture

This repository holds the conceptual framework and bilingual editions of **Agentic Architecture** – an evolution of *Continuous Architecture* for AI-assisted software engineering.

---

## 1. The Agentic Architecture Concept

Agentic Architecture separates two distinct scopes:
- **Agentic delivery (Chapters 1–8):** How human teams and autonomous coding, testing, and review agents plan, build, verify, and evolve software together.
- **Agentic systems (Chapter 9):** How production products embed foundation models and autonomous runtime agents safely inside deterministic domain boundaries.

### Three-Layer Model

1. **Six Principles (*Why*):**
   - `P1 – Living Architecture`: Shared context evolves continuously alongside code, and structural debt stays visible.
   - `P2 – Quality Attributes First`: Judgment centers on measurable quality attributes – evolvability, security, scalability, performance, resilience, and FinOps cost – rather than syntax.
   - `P3 – Just-in-Time Decisions`: Decide reversible *two-way doors* fast; treat irreversible *one-way doors* just in time with AI decision sparring and human-owned ADRs.
   - `P4 – Power of Small`: Small bounded contexts, tasks, and diffs limit blast radius, focus agent context, and preserve human comprehension.
   - `P5 – Full Agentic Lifecycle`: Architectural accountability spans plan, generate, verify, deploy, operate, and production telemetry feedback.
   - `P6 – Teams Mirror Domains`: Delivery teams and agent execution scopes align with bounded contexts.

2. **Eight Conceptual Pillars (*What*):**
   1. *Evolve architecture alongside code*
   2. *Support teams and agents with right-sized planning*
   3. *Provide an adaptable agentic baseline*
   4. *Enforce boundaries with automated guardrails*
   5. *Run AI sparring on irreversible decisions*
   6. *Use AI to keep documentation and debt current*
   7. *Anchor autonomy in inner agent reviews and feedback loops*
   8. *Design well-fenced boundaries for teams and agents*

3. **Four Focus Areas (*Where*):** Domain Data & Semantics (Ch. 3), Cross-Cutting Quality Attributes (Ch. 4–7), Architecture-Led Technology Adoption (Ch. 8), and Architecting Agentic Systems (Ch. 9).

### Operating Dynamics & Governance

- **Federated Stewardship & Architect-as-a-Service:** "The architect" is an explicitly assigned role (not necessarily a job title) scaling by federation – stewarding conceptual integrity, cross-domain contracts, and the **adaptable agentic baseline** rather than acting as a centralized approval queue.
- **Probabilistic Guidance vs. Deterministic Guardrails:** Guidance (*read and interpreted* – living architecture, ADRs, baselines, plans, glossaries) steers *how* work is approached; guardrails (*executed and blocking* – fitness functions, dependency/contract tests, schema and security scans) enforce *what* may ship. Dual-role contracts bridge both, and stable guidance is continuously promoted into guardrails.
- **High-Signal Human Review & Earned Autonomy:** Deterministic checks and internal agent-to-agent review loops resolve routine drift before a human is notified. Remaining human review depth – and earned autonomy – scales with **reversibility**, **blast radius**, and **verification maturity**.

---

## 2. Repository Map

| File | Role |
|---|---|
| `agentic-architecture-guide.md` | Canonical English guide (Executive Summary, Chapters 1–10, Glossary, Illustrative Blueprint). |
| `agentic-architecture-manifesto.md` | One-page English manifesto; must stay in 1:1 pillar-title and terminology parity with `agentic-architecture-guide.md` §1.4. |
| `agentic-architecture-guide.de.md` | German edition of the guide; synchronized to `agentic-architecture-guide.md`. |
| `agentic-architecture-manifesto.de.md` | German manifesto; must stay in 1:1 pillar-title parity with `agentic-architecture-guide.de.md` §1.4. |

---

## 3. Repository Invariants & Workflows

- **Progressive disclosure & tool neutrality:** Keep main chapters tool- and layout-agnostic; concrete folder examples belong solely in Appendix B.
- **One canonical home per concept:** Avoid duplicating full explanations across chapters – link back via `§X.Y` instead, and bold key terms only on their first defining use.
- **Principle & pillar consistency:** Always cite principles by exact handle (e.g., `P3 – Just-in-Time Decisions`) and keep the 8 pillar titles identical between guide and manifesto.
- **Cross-file synchronization:** Updating English concepts requires checking `agentic-architecture-manifesto.md` and syncing the German editions (`agentic-architecture-guide.de.md`, `agentic-architecture-manifesto.de.md`).
- **Skills to activate:**
  - When authoring, editing, or reviewing English prose (`agentic-architecture-guide.md`, `agentic-architecture-manifesto.md`), load **`.agents/skills/agentic-architecture-author/SKILL.md`**.
  - When translating or updating German editions (`agentic-architecture-guide.de.md`, `agentic-architecture-manifesto.de.md`), load **`.agents/skills/agentic-architecture-de-translator/SKILL.md`**.
