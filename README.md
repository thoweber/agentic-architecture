# Agentic Architecture

**Continuous Architecture for the Era of AI-Assisted Software Engineering**

**Agentic Architecture** is a tool-agnostic conceptual framework and mental model that extends [Continuous Architecture](https://continuous-architecture.org/) for AI-assisted software engineering. As autonomous coding agents compress implementation cycles from weeks into minutes, the primary engineering bottleneck shifts from writing syntax to preserving system-wide **conceptual integrity**, quality attributes, and shared human understanding. Agentic Architecture bridges unguided "vibe coding" and rigid, specification-heavy waterfalls—helping human teams and autonomous agents build and evolve software rapidly without sacrificing structural coherence.

![](/home/developer/projects/agentic-architecture/img/6_principles_agentic_architecture.png)

- **Docs, Prose & Visuals:** [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/) (`CC-BY-SA-4.0`)
- **Code, Scripts & Code Examples:** [Apache License 2.0](https://www.apache.org/licenses/LICENSE-2.0) (`Apache-2.0`)

---

## Start Here: The Manifesto & The Full Guide

Before diving into the detailed framework overview below, explore the two core entry points to **Agentic Architecture**:

- **[The Agentic Architecture Manifesto](./agentic-architecture-manifesto.md)** — Start here for a concise statement of the philosophy and core convictions behind Agentic Architecture.
- **[The Full Guide](./agentic-architecture-guide.md)** — Read the complete framework specification covering **Chapters 1–10**, **Appendix A** (Glossary of Core Terms), and **Appendix B** (Illustrative Repository Blueprint).

---

## 1. Two Complementary Scopes and Operating Dynamics

To keep architectural responsibilities clear, the framework separates two distinct meanings of "agentic" that often blur in practice: how AI agents assist in building software, and how AI agents operate inside production software.

| Scope | Focus | Primary Coverage |
|---|---|---|
| **Agentic Delivery** | Using autonomous coding, testing, and review agents across the software engineering lifecycle to plan, generate, verify, and maintain systems. | Chapters 1–8 |
| **Agentic Systems** | Designing production software products that embed foundation models and autonomous runtime agents executing reasoning and tool-calling loops on live state. | Chapter 9 |

Across both scopes, day-to-day execution pairs **probabilistic guidance**—living textual architecture views, Architectural Decision Records (ADRs), domain glossaries, agent instructions, and just-in-time plans that humans and agents read and interpret—with **deterministic guardrails**, such as automated architecture tests, contract checks, security and license scans, and CI **fitness functions** that execute and block violations. Before a human reviewer is notified, deterministic checks and internal agent-to-agent review loops resolve routine defects and structural drift. Human review depth and **earned autonomy** then scale proportionally with decision reversibility, blast radius, and automated verification maturity.

Rather than acting as a centralized approval queue, the architect operates as an explicitly assigned, federated **servant leader** and **architect-as-a-service**, empowering delivery teams through a repository-resident **adaptable agentic baseline** tailored within each bounded context. The framework is method-neutral—working with Scrum, Kanban, SAFe, or none of them—and assumes three enabling practices: keeping everything in version control, continuous integration with automated verification, and frequent, small releases.

---

## 2. The Three-Layer Framework: Principles, Pillars, and Focus Areas

Agentic Architecture connects strategic intent to daily engineering execution across three layers: **Principles** (*why* choices are made), **Pillars** (*what* practices teams execute), and **Focus Areas** (*where* those practices apply).

### The Six Principles (*Why*)

Adapting the six principles of Continuous Architecture establishes the core beliefs and tradeoffs governing AI-assisted software engineering:

1. **P1 – Living Architecture:** Shared understanding is only valuable while it matches the **realized architecture** in production—so architectural context must evolve continuously alongside code, and structural debt must stay visible.
2. **P2 – Quality Attributes First:** Because agents accelerate functional implementation dramatically, architectural judgment centers on cross-cutting quality attributes—evolvability, security, scalability, performance, resilience, and FinOps cost—and explicit boundaries rather than routine syntax.
3. **P3 – Just-in-Time Decisions:** Make reversible (*two-way door*) decisions fast and irreversible (*one-way door*) decisions just in time—using AI as a critical sparring partner right before commitment.
4. **P4 – Power of Small:** Small, loosely coupled bounded contexts—paired with small tasks and small diffs—contain blast radius, focus agent context, and preserve human comprehension.
5. **P5 – Full Agentic Lifecycle:** Architectural responsibility spans the entire lifecycle—how humans and agents plan, generate, verify, deploy, operate, and feed production telemetry back into design.
6. **P6 – Teams Mirror Domains:** Socio-technical delivery teams and their agent workflows align with domain boundaries so cohesive contexts evolve without cross-team coordination bottlenecks.

### The Eight Conceptual Pillars (*What*)

Eight tool-agnostic, observable practices translate the six principles into daily engineering routines:

1. **Evolve architecture alongside code:** Keep textual architecture descriptions and ADRs in version control and update them in the same change set as code.
2. **Support teams and agents with right-sized planning:** Align on affected boundaries, contracts, and quality constraints just in time before generating non-trivial changes, without heavy up-front ceremony.
3. **Provide an adaptable agentic baseline:** Establish and evolve a team-owned starter kit of agent instructions, conventions, templates, and guardrail defaults inside every bounded context.
4. **Enforce boundaries with automated guardrails:** Encode dependency rules, contracts, and fitness functions as deterministic checks that run on every change, catching violations immediately so agents can self-correct before human review.
5. **Run AI sparring on irreversible decisions:** Before every one-way-door decision, use AI to challenge assumptions, uncover hidden coupling, and evaluate tradeoffs, recording the outcome in a human-owned ADR.
6. **Use AI to keep documentation and debt current:** Offload routine updates of textual architecture views, ADRs, and the technical debt registry to AI, verified through the same review pipeline as code.
7. **Anchor autonomy in inner agent reviews and feedback loops:** Run deterministic checks and internal agent-to-agent review loops before notifying human reviewers, and close the loop with production telemetry.
8. **Design well-fenced boundaries for teams and agents:** Partition software and team ownership around crisp bounded contexts and explicit domain contracts so human engineers and parallel coding agents operate within clear cognitive and context boundaries.

### The Four Focus Areas (*Where*)

Chapters 3 through 9 apply these principles and pillars across four architectural focus areas:

- **Domain-owned data and shared semantics** (Chapter 3) — Ubiquitous language glossaries, machine-readable context, polyglot persistence, single-writer ownership, immutability, and safe schema evolution.
- **Cross-cutting quality attributes** (Chapters 4–7) — Shift-left security and Zero Trust, supply-chain and prompt-injection threat modeling, horizontal CI and merge-queue scaling, sub-minute delivery feedback loops, and blast-radius resilience.
- **Architecture-led technology adoption** (Chapter 8) — Scenario-based evaluation and isolating AI models and toolchains behind swappable domain adapters to absorb ecosystem churn.
- **Architecting agentic systems** (Chapter 9) — Separating deterministic domain cores from probabilistic runtime agents, on-behalf-of Zero-Trust identity, FinOps unit economics, inference latency engineering, and runtime control catalogues.

---

## 3. Repository Contents

This repository contains the manifesto, the complete framework guide, visual summaries, and licensing terms.

| Artifact | Description |
|---|---|
| [`agentic-architecture-manifesto.md`](./agentic-architecture-manifesto.md) | The Agentic Architecture Manifesto. |
| [`agentic-architecture-guide.md`](./agentic-architecture-guide.md) | Full framework specification covering **Chapters 1–10**, **Appendix A** (Glossary of Core Terms), and **Appendix B** (Illustrative Repository Blueprint). |
| **Infographics** | Four visual summaries: *The 6 Principles of Agentic Architecture*, *The 8 Conceptual Pillars of Agentic Architecture*, *The 4 Focus Areas of Agentic Architecture*, and *Agentic Architecture: AI-Assisted Software Engineering*. |
| [`LICENSE.md`](./LICENSE.md) | Full dual-licensing terms separating documentation/visuals from code and embedded examples. |

---

## 4. License and Attribution

**Agentic Architecture** is dual-licensed so that conceptual materials and any accompanying software or code examples are governed by the most appropriate open terms (see [`LICENSE.md`](./LICENSE.md) for the complete legal text):

- **Prose, Documentation & Visual Assets (`CC-BY-SA-4.0`):** Unless otherwise noted, all conceptual text, chapters, glossaries, diagrams, and infographics are licensed under the [Creative Commons Attribution-ShareAlike 4.0 International License](https://creativecommons.org/licenses/by-sa/4.0/). You are free to share and adapt the material for any purpose—including commercially—provided you give appropriate attribution, link to the license, and indicate if changes were made. If you distribute adaptations publicly, you must share them under `CC-BY-SA-4.0`. Internal adaptations used solely within your organization do not need to be published.
- **Source Code, Scripts & Code Examples (`Apache-2.0`):** All source code, executable templates, CI/CD guardrail scripts, configuration files, and **source code examples embedded within the documentation** are licensed under the [Apache License, Version 2.0](https://www.apache.org/licenses/LICENSE-2.0).

> **Note on Systems Built Using This Framework:** The `CC-BY-SA-4.0` license applies to the Agentic Architecture framework materials themselves. Software architectures, systems, and documentation you create *using* the framework remain your own property under whatever license you choose.

Copyright 2026 [Copyright Holder / Author Name]
