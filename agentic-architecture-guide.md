# AGENTIC ARCHITECTURE

_Thomas Weber_

---

## **In a Nutshell**

**Agentic Architecture** extends Continuous Architecture for the era of AI-assisted software engineering. It distinguishes two complementary scopes: *agentic delivery* – how human teams and autonomous coding agents design, verify, and evolve software together – and *agentic systems*, where autonomous runtime agents execute inside the product itself.

The framework organizes architectural practice across three layers: *six principles* (*why* choices are made), *eight conceptual pillars* (*what* practices teams execute), and *four focus areas* (*where* those practices apply: domain data and semantics, cross-cutting quality attributes, emerging technology adoption, and runtime agentic systems). Rather than acting as a centralized approval queue, the architect operates as an explicitly assigned, federated role – safeguarding system-wide *conceptual integrity* as a *servant leader* and *architect-as-a-service* while empowering delivery teams through an *adaptable agentic baseline*.

Day-to-day execution balances *probabilistic guidance* (living architecture views, decision records, glossaries, and plans that are read and interpreted) with *deterministic guardrails* (automated architecture tests, contract checks, and build-pipeline *fitness functions* that execute and block violations). Before a human reviewer is ever notified, deterministic checks and internal agent review loops resolve routine defects and structural drift – allowing human review depth and *earned autonomy* to scale with decision reversibility, blast radius, and verification maturity. Automating documentation upkeep and boundary verification keeps engineers focused on systemic design, continuously shaping a coherent *realized architecture* in production.

---

# **Chapter 1: Preserving Coherence When Code Becomes Cheap**

### **1.1 The Bottleneck Shift: From Writing Syntax to System Coherence**

Building on Continuous Architecture, agile delivery, and DevOps, autonomous coding agents compress weeks into minutes, shifting the bottleneck from syntax to system coherence and human understanding.

Stakeholders still expect continuous value on always-connected systems, and neglecting quality attributes still breaks software. Rapid, voluminous, probabilistic code multiplies structural drift faster than tacit habits or manual inspection can contain.

Sound architecture serves humans, not machines: clear boundaries and accurate context absorb routine verification, sparing engineers oversized diffs, brittle abstractions, and context switching so they focus on problem framing, domain modeling, and tradeoffs.

### **1.2 Dual Scopes, Core Capabilities, and Realized Architecture**

Architecture still delivers early, continuous business value satisfying critical quality attributes: **evolvability (modifiability)**, security, scalability, performance, and resilience.

Separate two blurred "agentic" meanings: **agentic delivery** (Chapters 1–8 focus), where autonomous coding, testing, and review agents plan, generate, verify, and maintain lifecycle software; and **agentic systems** (Chapter 9 consolidates patterns), production products embedding foundation models and autonomous runtime agents running live-state reasoning and tool-calling loops.

Both share architecture as a core engineering discipline and skill with six foundational capabilities: **design** shapes technical structures and sociotechnical human-agent workflows; **technical leadership** sets direction, elevating engineering judgment across influence spheres; **stakeholder focus** turns ambiguous business goals into constraints, surfaces risks early, aligning stakeholders; **system-wide thinking** reasons across boundaries and flows, not isolated modules; **lifecycle involvement** spans discovery, build, test, deployment, operation, and decommissioning; and **balancing tradeoffs** compromises cost, speed, and quality attributes amid competing forces without one right answer.

The agentic age evolves this medium beyond six balanced, interrelated traditional elements: continuous agent code changes quickly invalidate static upfront artifacts, requiring living, version-controlled equivalents continuously shaping production's **realized architecture**:

| Traditional Architectural Element | Realization in Agentic Architecture |
|---|---|
| **System context** | Concise system context view within the living textual architecture |
| **Architecturally significant functional requirements** | Just-in-time plans paired with Architectural Decision Records (ADRs) for irreversible choices |
| **Driving quality attributes** | Measurable quality attribute scenarios encoded into automated fitness functions |
| **Design decisions** | Concise ADRs stored alongside code – AI-drafted, human-owned |
| **Blueprints** | Living textual architecture descriptions and structural views updated in lockstep with code |
| **Executable code** | The realized architecture in production, continuously verified by deterministic guardrails |

### **1.3 Failure Modes at Agentic Velocity: Drift, Review Fatigue, and Friction**

Agentic coding amplifies without inventing failure modes, adding structural risks: agents rapidly pick dependencies, couple modules, and alter data flows; unbounded transient prompt sessions make implicit, consequential architectural decisions that stay unreviewed, undocumented, and invisible to the wider organization.

Agents excel at local optimization; under vague domain boundaries, they satisfy local prompts by duplicating logic, bypassing clean interfaces, or overengineering abstractions, rapidly eroding system-wide **conceptual integrity**. Stale architectural documents degrade human onboarding and agent reasoning via contradictory context assumptions.

Line-by-line inspection and review boards cannot keep pace with parallel generated changes; manually inspecting every raw diff stalls software delivery, while fatigued large-diff rubber-stamping leaks subtle defects and security exposures into production.

Organizational friction persists whenever governance operates at a distance from delivery: business-detached technology fixation and low-signal approval ceremonies add delay without improving review quality or reducing real risk, driving teams and agents around architecture.

### **1.4 The Framework: Living Context, Baselines, and Three Layers**

Agentic Architecture is a conceptual framework decoupled from foundation models, agent harnesses, or verification libraries. Bridging "vibe coding" and rigid waterfalls (like Continuous Architecture bridged emergent design and multi-year blueprints), it fits Scrum, Kanban, SAFe, or no method – establishing version control, CI verification, and frequent small releases first.

**Living context** sits in version control: concise architecture descriptions, domain glossaries, contracts, active ADRs, and a **technical debt registry**, AI-synchronized inside code change sets as shared truth for humans and agents.

Architects provide an **adaptable agentic baseline** as a service: a repository starter kit (agent instructions, conventions, templates, scaffolding, guardrail configs, quality defaults)[^baseline-note] that teams own and tailor in **bounded contexts**, feeding improvements back.

[^baseline-note]: Unlike SAFe's *architectural runway* or platform engineering's *golden paths*, it lives inside each repository as team-tailored agent context and executable guardrail presets.

Three layers link intent to execution: **Principles** (*why*), **Pillars** (*what*), and **Focus Areas** (*where*).

#### **Six Principles (Why)**

Adapted from Continuous Architecture:

1. **P1 – Living Architecture:** Context evolves continuously with code to stay accurate, keeping structural debt visible.
2. **P2 – Quality Attributes First:** As agents accelerate syntax, judgment centers on quality attributes and explicit boundaries.
3. **P3 – Just-in-Time Decisions:** Decide reversible choices fast; make irreversible ones just in time with AI sparring.
4. **P4 – Power of Small:** Small bounded contexts, tasks, and changes limit blast radius, focus context, and preserve comprehension.
5. **P5 – Full Agentic Lifecycle:** Accountability spans planning, generating, verifying, deploying, operating, and production telemetry feedback.
6. **P6 – Teams Mirror Domains:** Teams and agent workflows mirror domain boundaries, avoiding coordination bottlenecks.

#### **Eight Conceptual Pillars (What)**

Eight tool-agnostic practices drive daily engineering:

1. **Evolve architecture alongside code:** Update repository architecture descriptions and ADRs in code changes.
2. **Support teams and agents with right-sized planning:** Align on boundaries, contracts, and quality constraints just in time without heavy ceremony.
3. **Provide an adaptable agentic baseline:** Maintain a team-owned baseline per bounded context for conventions and guardrails.
4. **Enforce boundaries with automated guardrails:** Run dependency rules, contracts, and **fitness functions** per change so agents self-correct; start small, promoting stable guidance.
5. **Run AI sparring on irreversible decisions:** Before one-way doors, challenge assumptions, coupling, and tradeoffs with AI; record human-owned ADRs.
6. **Use AI to keep documentation and debt current:** Offload routine architecture, ADR, and debt updates to AI via code review.
7. **Anchor autonomy in inner agent reviews and feedback loops:** Run deterministic checks and agent-to-agent reviews before humans, closing loops with telemetry.
8. **Design well-fenced boundaries for teams and agents:** Partition software and ownership by bounded contexts and contracts, bounding human and parallel-agent context.

#### **Mapping Principles to Pillars and Activities**

| Principle (*Why*) | Supporting Pillar(s) (*What*) | Essential Activity in Chapter 2 |
|---|---|---|
| **P1 – Living Architecture** | ① Evolve architecture alongside code<br>⑥ Use AI to keep documentation and debt current | §2.1 Living Artifacts<br>§2.5 Technical & Comprehension Debt |
| **P2 – Quality Attributes First** | ③ Provide an adaptable agentic baseline<br>④ Enforce boundaries with automated guardrails | §2.3 Quality Attributes & Baselines |
| **P3 – Just-in-Time Decisions** | ② Support teams and agents with right-sized planning<br>⑤ Run AI sparring on irreversible decisions | §2.2 Driving Decisions with AI |
| **P4 – Power of Small** | ⑧ Design well-fenced boundaries for teams and agents | §2.4 Socio-Technical Boundaries & Brownfield Fencing |
| **P5 – Full Agentic Lifecycle** | ④ Enforce boundaries with automated guardrails<br>⑦ Anchor autonomy in inner agent reviews and feedback loops | §2.6 Feedback Loops, Inner Reviews & Guardrails |
| **P6 – Teams Mirror Domains** | ⑧ Design well-fenced boundaries for teams and agents | §2.4 Socio-Technical Boundaries & Brownfield Fencing |

#### **Four Focus Areas (Where)**

* **Domain-owned data and shared semantics** (Ch. 3)
* **Cross-cutting quality attributes** – evolvability, security, scalability, performance, resilience (Ch. 4–7; evolvability across seams)
* **Architecture-led technology adoption** (Ch. 8)
* **Architecting agentic systems** – governing autonomous runtime agents (Ch. 9)

### **1.5 Federated Stewardship, Guardrails, and Earned Autonomy**

Separating system-wide stewardship from domain execution avoids centralized bottlenecks, uncoordinated fragmentation. "The architect" – role, not job title – means a senior engineer alongside delivery (single teams), or dedicated architects, small architecture team, or community of practice (larger organizations). Organizations explicitly assign conceptual-integrity accountability – never assumed; everyone else practices architecture within domain boundaries. Growth federates it: domain/team-level architects own bounded contexts; a lean cross-cutting role stewards shared agentic baselines, cross-domain contracts, system-wide quality attributes. Across scales, architects own the architectural process, define concise overarching guidelines, operating as **servant leaders**/**architect-as-a-service** – not a mandatory approval queue.

Three operating dynamics govern daily human/autonomous-agent collaboration:

* Humans/agents read/interpret **probabilistic guidance** (living architecture, ADRs, agent instructions/conventions, just-in-time plans, **ubiquitous language** glossaries), shaping work – yet may ignore/misread it. **Deterministic guardrails** (fitness functions, architecture/dependency/contract tests, schema validation, security/license scans, quality gates) execute, block, consistently deciding what ships. Many dual-role artifacts – interface contracts, versioned schemas, typed domain models (e.g., OpenAPI contracts guiding code/driving contract tests) – do both; mature teams promote stable guidance into guardrails whenever checkable/impactful.
* Human attention is agentic delivery's scarcest resource. Guardrails/internal agent review loops (§2.6) refine changes to human-judgment questions, concisely summarizing intent, affected decisions, risk, open questions. Review depth depends on reversibility (`P3 – Just-in-Time Decisions`), blast radius, verification maturity: low-risk changes in well-tested domains may merge on green checks; **one-way doors** (access policy, public contracts, migrations, irreversible actions) warrant deliberate, possibly multi-person review. Promoting guidance to deterministic guardrails directly raises verification maturity, expanding **earned autonomy** – evidence-earned, never default, reconsidered with maturity/incidents – cutting no-signal ceremony.

>
>   | Review Factor | Low → Light or No Human Review | High → Deep Human Review |
>   |---|---|---|
>   | Reversibility (`P3 – Just-in-Time Decisions`) | **Two-way door** (easy to revert or refactor) | One-way door (costly or irreversible commitment) |
>   | Blast radius | Contained inside a single bounded context | Cross-domain, external contract, or security-sensitive |
>   | Verification maturity | Strong fitness functions, contract checks, and tests | Thin, legacy, or untrusted automated coverage |

* Architects design boundaries, never micromanaging implementation; crisp bounded contexts, explicit contracts, measurable thresholds give teams/agents wide internal latitude, preventing unintended coupling.

---

# **Chapter 2: Daily Practice: Living Context, Decisions, and Feedback Loops**

### **2.1 Architect-as-a-Service and Progressive-Disclosure Living Context**

To prevent context decay and ivory-tower friction (§1.3), architects enable teams and synchronize context with realized architecture (`P1 – Living Architecture`). Architect-as-a-service (§1.5) evolves the adaptable agentic baseline from feedback, stewards cross-domain contracts and invariants, facilitates one-way-door tradeoffs, and coaches engineers.

Living context replaces up-front blueprints with tool-agnostic repository artifacts (Appendix B): system context and structural views, ADR log, domain glossary, and baseline agent instructions. Two disciplines scale them:

* **Progressive disclosure via hierarchical context:** Loading everything degrades reasoning, inflates latency, and wastes tokens despite large windows. Root maps bounded contexts, invariants, and pointers; domains hold ubiquitous language, owned contracts, and rules; indexes load ADRs and debt on demand.
* **Reviewing AI-maintained docs like code:** Offload view and ADR updates to AI with code edits. Because errors cause context poisoning (§4.2), doc diffs pass the same automated checks and review funnel (§2.6) as code.

### **2.2 Two-Way Doors, AI Sparring, and Human-Owned ADRs**

Counter "vibe architecting" (§1.3) by treating explicit quality-attribute tradeoffs as the primary unit under `P3 – Just-in-Time Decisions`:

* **Two-way vs. one-way doors:** Since agents make local code cheap, decide reversible choices (internal classes, helpers, bounded-context refactors) fast. Irreversible doors (domain data models, public API/event contracts, persistence, security/trust boundaries) trigger just-in-time planning, AI sparring, and an ADR.
* **AI sparring and accountability:** Spar with AI to explore options, expose coupling, challenge assumptions, and stress-test quality attributes. ADRs record context, constraints, options, tradeoffs, quality impacts, human owner, and timestamp. AI drafts and cross-links ADRs from plans or diffs; human sign-off preserves accountability.
* **Continuous flow:** Manage decisions alongside delivery instead of batching for review boards; AI flags changes conflicting with active ADRs.

### **2.3 Measurable Quality Scenarios, FinOps, and Adaptable Baselines**

Teams counter vague requirements inviting agent shortcuts (§1.3) with concrete constraints (`P2 – Quality Attributes First`). Beyond security, scalability, performance, and resilience (Chapters 4–7), Agentic Architecture elevates **cost / resource efficiency (FinOps)** and evolvability – linking fitness functions, Chapter 3 contract evolution, and Chapter 8 swappable adapters.

* **Measurable scenarios:** Define testable **quality attribute scenarios** – **stimulus** (event), **response** (behavior), **measurement** (quantifiable threshold, including FinOps CI/token or unit cost ceilings) – prioritizing scenarios via utility trees.
* **Tradeoff-aware tactics:** Satisfy scenarios using **architectural tactics** (mechanisms controlling responses) while weighing cross-attribute tradeoffs like encryption or synchronous validation against latency and cost.
* **Baseline encoding:** Encode scenarios and tactics into the adaptable agentic baseline (§1.4) so agents automatically apply timeouts, security defaults, and resource budgets, while bounded contexts own domain contracts (§2.4).

### **2.4 Bounded Contexts, Contract-First Branching, and Brownfield Fencing**

Align software boundaries, teams, and agent scopes (`P4 – Power of Small`, `P6 – Teams Mirror Domains`) to counter coupling and context overload (§1.3). Small bounded contexts – owning code, data, contracts, and local context – double as team and agent boundaries, limiting error blast radius, sharpening agent reasoning, and fitting human memory.

Pair `P4 – Power of Small` with merge queues (§5.4):

* **Contract-first branching:** Commit shared interface or schema changes before spawning parallel producer and consumer agents, preventing incompatible assumptions.
* **WIP discipline:** Speed shifts bottlenecks to integration and comprehension; small tasks, diffs, and work-in-progress keep output verifiable.

#### **Brownfield Adoption: "Fence Before Unleashing"**

Legacy monoliths hide undocumented coupling that agents imitate; modernize in three steps:

1. **AI as archaeologist (extract before changing):** Map dependencies with AI, record tacit invariants in an architecture description, and generate characterization tests locking legacy behavior before refactoring.
2. **Ratchet guardrails ("stop the bleeding"):** Add deterministic architecture and dependency tests allowlisting legacy violations, reducing coupling while blocking *new* ones.
3. **Fence before unleashing:** Wrap seams behind a domain contract and adaptable agentic baseline (Strangler Fig) before raising autonomy; low verification maturity demands tight human oversight (§1.5).

### **2.5 Technical and Comprehension Debt: Avoiding the Singularity**

Keep liabilities visible (`P1 – Living Architecture`) against shortcuts/context drift (§1.3); technical debt – gap between realized and frictionless future-change architecture – accumulates across five distinct agentic-delivery dimensions: **Code:** localized duplication, convoluted logic, suboptimal constructs within one component; **Architectural:** cross-component coupling, eroded contexts, bypassed abstractions – hardest to remediate once entrenched; **Production infrastructure:** fragile pipelines, manual releases, observability gaps slowing verification/recovery; **Context/prompt:** stale views, contradictory ADRs, bloated instructions degrading model reasoning; **Comprehension:** code, tests, AI docs stay green while humans lose mental models – blinding organizations in novel outages or high-stakes architectural pivots.

Unchecked rapid generation accelerates **technical debt singularity** drift – navigating brittle abstractions and lost understanding consumes all engineering capacity. Prevent comprehension debt via `P4 – Power of Small`, WIP discipline (§2.4), ADR sparring (§2.2), seam reviews (§1.5), architecture/postmortem walkthroughs (§7.3). A shared debt registry links all five to quality attributes, risk/remediation; AI scans diffs, dependency graphs/doc drift, scheduling repayment alongside feature delivery.

### **2.6 Multi-Stage Guardrails, Inner Agent Reviews, and Telemetry Loops**

Continuously validate architectural decisions against realized architecture (`P5 – Full Agentic Lifecycle`) to counter §1.3 bottlenecks: **collect** pipeline and production measurements, **assess** outcomes against quality attribute scenarios (§2.3), **schedule** incremental refinements, and **implement** adjustments.

Three pipeline mechanisms (§1.5):

* **Multi-stage deterministic guardrails:** Run linting, types, dependency/layer fitness, and schema checks locally or pre-commit so coding agents self-correct in seconds; run contract, security/license, and integration suites in CI pre-merge.
* **Internal agent-to-agent reviews:** Independent reviewer agents check living context, ADRs, and rubrics for adapter leaks, ADR spirit, or ubiquitous-language drift, returning findings to coding agents; humans review only once checks pass or tradeoffs escalate (§1.5).
* **Production telemetry:** Feed latency, throughput, error budgets, resource, and cost metrics into architectural decisions.

```mermaid
flowchart LR
  A["Coding Agent Change"] --> B["Deterministic Guardrails: build, tests, fitness functions, contracts, security scans"]
  B --> C["Internal Reviewer Agents: ADR compliance, ubiquitous language, architectural drift"]
  C --> D["Risk-Proportional Human Review: judgment on high-signal tradeoffs & one-way doors"]
  B -. "blocks: agent self-corrects" .-> A
  C -. "findings: inner loop fix" .-> A
```

#### **Measuring Architectural Health Over Vanity Velocity**

Volume metrics (lines generated, weekly pull requests) reward bloat, fragmentation, and comprehension debt; track outcome indicators:

* **Change failure and rollback rate:** Verify accelerated delivery preserves production stability.
* **Inner-loop self-correction vs. escaped defects:** Measure guardrail and agent boundary/contract catches before human review or production.
* **Review lead time and diff size (`P4 – Power of Small`):** Keep changes small, comprehensible, verifiable.
* **Cross-boundary coupling trend:** Track dependency violations and ratcheted legacy debt (§2.4).
* **Living-context freshness:** Align active code, textual architecture views, and ADRs.

---

# **Chapter 3: Semantic Precision: Data Ownership, Meaning, and Contracts**

### **3.1 Shared Meaning, Ubiquitous Language, and Machine-Readable Context**

Applications turn over; enterprise data persists and compounds value. As coding agents regenerate internals (`P4 – Power of Small`), semantic precision proves decisive: clean code cannot rescue ambiguous data.

Raw data rises through the **DIKW hierarchy** into **information**, **knowledge**, and **wisdom**. Overloaded names and ambiguous fields mislead engineers and agents, causing silent cross-domain coupling.

**Domain-Driven Design (DDD)** aligns each bounded context (§2.4) around ubiquitous language. Versioned glossaries, typed schemas, and invariants form machine-readable context (`P1 – Living Architecture`), preserving business rules during changes.

### **3.2 Polyglot Persistence, Event Motion, and Consistency Tradeoffs**

Modern distributed systems rarely fit one storage/transport model; paradigms match access patterns, quality attribute scenarios (§2.3) across three dimensions: **persistence:** ACID relational engines, purpose-fit key–value, document, wide-column, graph, semantic/vector stores for query, scale, retrieval; **asynchronous motion:** event logs, pub/sub brokers, queues decouple producers/consumers, absorbing bursts; **synchronous/interactive motion:** request–response, bidirectional protocols (HTTP, gRPC, WebSockets) handle low-latency queries, interactive sessions.

Distributing state trades consistency against network-partition availability (**CAP theorem**) and normal-operation latency (**PACELC**). For strict auditability or specialized read views, **Event Sourcing** logs immutable domain events without overwriting rows, pairing **CQRS** to separate write validation from tailored read projections. Per `P3 – Just-in-Time Decisions`, defer dedicated analytical-lake or secondary-index one-way commitments until measurable workload scenarios justify operational cost.

### **3.3 Single-Writer Ownership, Immutability, and Contract Evolution**

Sharing tables or mutating cross-boundary state breaks systems despite clear semantics and storage; evolvability (§2.3) demands ownership, immutability, and contract evolution.

One owner enforces each core business entity's invariants and lifecycle; services and agents mutate it via its domain interface, never directly. Model domain events, value objects, and cross-boundary copies immutably where practical, preferring append-only state transitions over in-place updates. Replicated CQRS projections, read replicas, or event-carried state stay read-only, eventually consistent, and owner-traceable; entity-reference consumers pass stable identifiers, not payloads. Immutability enables safe concurrent agent work, reversible changes (`P3 – Just-in-Time Decisions`), and auditable history, while patterns such as crypto-shredding reconcile immutability with regulatory erasure. Explicit **metadata** (schema, lineage, provenance, freshness, sensitivity) automates owned-data governance.

Agents inspecting local replicas or shared clusters may write foreign tables directly; architecture/dependency tests (§1.5) block non-owned table, schema, or event-topic writes.

Storage schemas, API specs, and event payloads are code-versioned dual-role artifacts (§1.5). **Postel's law** (conservative producers, tolerant consumers) preserves backward compatibility; **Expand and Contract** adds fields, migrates consumers incrementally, and removes verified legacy structures – enforced deterministically per change by CI consumer-driven contract tests.

Chapter 9 (§9.1) extends ownership, metadata, and immutable event-log disciplines to production runtime agents.

---

# **Chapter 4: Securing the Agentic Lifecycle: Threat Surfaces and Zero Trust**

### **4.1 Shift-Left Security, ASVS Baselines, and Supply-Chain Provenance**

Ubiquitous connectivity, strict privacy laws, and expanding regulatory mandates make security foundational: balance the **CIA triad** – **confidentiality** (authorized access), **integrity** (valid state), and **availability** (resilience) – against usability, latency, scalability, and cost.

Rapid generation breaks late audits. `P2 – Quality Attributes First`, `P5 – Full Agentic Lifecycle`, and `P3 – Just-in-Time Decisions` shift security left because trust boundaries, identity, and cryptography are one-way doors:

* **Measurable scenarios:** Express CIA targets as testable quality attribute scenarios (§2.3).
* **Access matrices and trust boundaries:** Specify roles, services, and pipelines reading, mutating, or triggering sensitive operations across bounded contexts.
* **Baseline hygiene:** Embed the **OWASP Application Security Verification Standard (ASVS)** into the adaptable agentic baseline (§1.4) so agents enforce secure defaults.
* **Provenance and compliance:** Pair human ADRs (§2.2) and commit/pull-request provenance metadata (agent participation plus human sign-off) with deterministic Software Bill of Materials (SBOM) and open-source license scanners in CI guardrails for supply-chain integrity, IP safety, and audit readiness.

### **4.2 Continuous Threat Modeling: Code, Context, and Pipeline Surfaces**

Teams run four continuous phases (**understand, analyze, mitigate, validate**) as boundaries evolve, prioritizing by **likelihood** and **potential impact**.

Pairing bottom-up **STRIDE** (*Spoofing, Tampering, Repudiation, Information disclosure, Denial of service, Elevation of privilege*) on interfaces and data flows with top-down **attack trees** prevents blind spots, plus **PASTA**, **VAST**, **OCTAVE**, **CAPEC**, **NIST SP 800-30/154**, **OWASP Top 10 for LLM Applications**, and **OWASP Agentic AI threat taxonomy**.

Agentic delivery covers interfaces and the pipeline:

* **Prompt injection:** Untrusted issues, PRs, or third-party code trick agents into altering builds or exfiltrating data.
* **Context poisoning:** Unreviewed architecture or baseline edits bias generation toward insecure patterns (§2.1).
* **Supply-chain attacks:** Rapid selection introduces compromised libraries or hallucinated packages ("slopsquatting").
* **Over-privileged credentials:** Agents or CI runners hold broad developer or cloud-admin tokens.

Runtime agents with untrusted inputs and external tools extend this model (§9.2).

### **4.3 Zero-Trust Sandboxes, Least Privilege, and Real Security Over Theater**

Perimeter **zones of trust** fail in distributed clouds and agent-assisted workflows alike. **Zero Trust** assumes hostile networks, verifying and constraining services, engineers, and agents per interaction.

Pair SSO/MFA with fine-grained **RBAC/ABAC**; coding and CI agents use ephemeral, task-scoped, least-privilege tokens, never developer workstation credentials. Isolate coding agents and verification tasks in sandboxes with restricted network egress, injecting centralized secrets at execution boundaries, keeping credentials from context, logs, and code. Protect sensitive data in transit and at rest with strong cryptography; signatures and tamper-resistant audit logs link state changes and deployments to accountable principals. Counter DoS, ransomware, and runaway loops with rate limits, quotas, scaling, and immutable backups.

Sustaining operational security (`P5 – Full Agentic Lifecycle`) combines continuous telemetry, breach-readiness drills, and risk-proportional human oversight. Critical high-blast-radius one-way doors (IAM, schemas, crypto, finance) require **four-eyes** review (§1.5), countering automation errors and **social engineering**.

Architects dismantle **security theater** (spreadsheets, detached sign-off queues) adding ceremony without reducing risk. Guardrails (static analysis, secret scanning, SBOM/dependency vetting) and §2.6 loops focus reviewers on architectural threats; §9.2 extends Zero-Trust containment to runtime agents serving end users.

---

# **Chapter 5: Scaling Under Load: Stateful Systems and Parallel Agent Pipelines**

### **5.1 Supply, Demand, and the Limits of Cloud Elasticity**

Scalability adjusts capacity and cost proportionally as workloads grow or shrink, trading off against latency, availability, consistency, and FinOps efficiency (§2.3). Always-connected systems face sudden, unbuffered spikes, requiring upfront scalability. Architects balance **demand drivers** (users, sessions, transactions, events) against **supply resources** (compute, memory, storage, concurrency, operations), pairing **vertical scaling** (bounded node upgrades) with stateless **horizontal scaling**; cloud elasticity cannot rescue unscalable designs.

### **5.2 Scaling Beyond Compute: Data Contention, Caching, and Decoupling**

Stateful persistence layers scale harder horizontally than stateless compute; address data contention before distributed complexity.

Separating writes/reads via replicas/CQRS projections (§3.2) relieves database contention, deferring irreversible **partitioning/sharding** (`P3 – Just-in-Time Decisions`) until exhausting simpler distribution options.

Multi-layer caching – database object (hot query results), application object (expensive intermediate computations), proxy/edge (static/cacheable HTTP/API responses) – serves repeated reads from fast memory, cutting downstream compute/database load.

Externalizing session/workflow state into distributed caches/datastores keeps compute nodes **stateless**, letting load balancers distribute requests evenly without sticky-session hotspots.

Decouple asynchronously (**smart endpoints/dumb pipes**), replacing blocking call chains with durable queues/event streams. Decomposing volatile domains into small services/serverless functions (`P4 – Power of Small`) scales hot paths independently, weighing cold-start/operational tradeoffs.

### **5.3 Saturation Telemetry and Seven Overload-Containment Mechanisms**

Capacity alone cannot stop cascading failures when dependencies slow. Under `P5 – Full Agentic Lifecycle`, teams pair saturation telemetry (throughput, queue depth, tail latency, connection utilization) with seven mechanisms:

1. **Autoscaling and health checks:** Scale instances dynamically; route only to healthy nodes.
2. **Throttling and load shedding:** Cap tenant rates; drop low-priority load to protect critical workflows.
3. **Bulkheads and fail-fast timeouts:** Isolate dependency pools and quotas; free stalled resources.
4. **Circuit breakers:** Trip on failure/timeout spikes; return fast fallbacks while dependencies recover.
5. **Backpressure:** Bound queues and slow producers, preventing unbounded memory growth.
6. **Retries with exponential backoff, jitter, and idempotency:** Space randomized retries on idempotent endpoints, preventing storms.
7. **Graceful degradation and feature toggles:** Disable non-essential features (recommendations, analytics) to protect core transactions.

| Architectural Mechanism | Scalability (Ch. 5) | Performance (Ch. 6) | Resilience (Ch. 7) |
|---|---|---|---|
| **Stateless horizontal scaling & autoscaling** | ● Primary | ○ Under load | ● Failover capacity |
| **Multi-layer caching** | ● Offloads data tier | ● Cuts latency | ○ Stale-cache fallback |
| **Asynchronous queues & decoupling** | ● Absorbs bursts | ○ Offloads hot path | ● Buffers outages |
| **Throttling, load shedding & backpressure** | ● Caps peak demand | ○ Prevents saturation | ● Stops overload cascades |
| **Bulkheads & fail-fast timeouts** | ○ Protects pools | ○ Bounds wait time | ● Isolates blast radius |
| **Circuit breakers & backoff/jitter retries** | ○ Stops retry storms | ○ Fast-fails stalled calls | ● Enables recovery |
| **Graceful degradation & feature toggles** | ● Sheds costly work | ○ Trims response work | ● Preserves core flows |

### **5.4 Scaling CI and Merge Queues for Parallel Coding Agents**

Agentic-delivery scalability governs engineering systems, preventing gridlock as parallel coding agents across domain-aligned teams (`P4 – Power of Small`, `P6 – Teams Mirror Domains`) integrate continuously; §2.4's bounded-context partitioning, contract-first branching, and WIP discipline eliminate verification-pipeline bottlenecks.

Parallel generated changes saturate sequential build servers; branches passing isolated tests can break shared invariants when combined (**semantic merge conflicts**). Teams scale test runners horizontally to expand CI capacity; **merge queues** verify combined target state via deterministic guardrails and contract suites before main-branch landing; §2.6 clears human review queues.

§§9.3–9.4 cover asynchronous runtime-agent and multi-provider production inference scaling.

---

# **Chapter 6: Performance Under Saturation and Fast Agentic Feedback Loops**

### **6.1 Saturation Curves, Continuous Testing, and Three Latency Levers**

Performance measures **response time (latency)**, **turnaround time**, and **throughput** within resource limits; latency stays flat below capacity, spiking non-linearly near saturation.

Timing trades off against modifiability, consistency, scalability, and FinOps cost. Anchor design in §2.3 scenarios over micro-optimization (`P3 – Just-in-Time Decisions`); evaluate synchronous chatter, serverless cold starts, cloud hops, and PACELC tradeoffs (§3.2).

Per `P5 – Full Agentic Lifecycle`, detect contention early via modeling, **continuous performance testing**, and distributed tracing; target three levers (§5.3):

* **Reduce work:** Queue non-essential steps, consolidate chatty calls, and optimize algorithms, serialization, and memory.
* **Eliminate waits:** Use non-blocking I/O, concurrent calls, and §5.2 caching to skip round-trips.
* **Align storage:** Match hot queries with indexes, materialized views, denormalization (§3.3), purpose-fit engines, full-text search, and batched writes.

### **6.2 Optimizing Generate–Verify Latency and Context Signal Density**

Agentic delivery depends on generate–verify latency and context signal density. Agents iterate fastest when deterministic guardrails (§2.6) return pass/fail in seconds; slow builds and monolithic tests stall self-correction, burning compute. Caching, incremental compilation, and affected-target selection speed local verification; full end-to-end suites run in parallel CI (§5.4). Bloated instructions and docs inflate latency, diluting attention; progressive disclosure (§2.1) compacts context, boosting speed and quality. §9.3 covers inference latency budgets, TTFT, streaming, and hybrid retrieval.

---

# **Chapter 7: Designing for Failure: Blast Radius, Sagas, and Rapid Recovery**

### **7.1 Expecting Failure: MTTR, RPO/RTO, and Five Recovery Stages**

Eliminating continuous hardware/network/software defects in complex distributed systems is uneconomical; resilience trades fault avoidance for anticipating, absorbing, recovering from disruptions, optimizing **MTTR** over **MTBF**. **Faults** (localized component defects/abnormal conditions) cause **failure** – observable user-service inability.

`P2 – Quality Attributes First` sets maximum tolerable business recovery commitments – **RPO** (data-loss window), **RTO** (service downtime); `P3 – Just-in-Time Decisions` selects disaster-recovery topology, committing expensive one-way doors – active–active multi-region replication – just-in-time when justified.

Quality attribute scenarios (§2.3) verify five sequential capabilities: **Recognize** (rapidly detect anomalies, silent degradation, stalled dependencies via health checks/watchdogs), **Isolate** (bound fault blast radii against impaired components exhausting shared resources), **Protect** (shield healthy upstream/downstream services from recovery overload cascades), **Mitigate** (sustain core user journeys via graceful degradation, cached fallbacks, compensating workflows), **Resolve** (restore nominal capacity, cleanly reconcile state once faults clear).

### **7.2 Blast-Radius Barriers, Distributed Sagas, and Immutable Backups**

Seven §5.3 blast-radius barriers (bulkheads, fail-fast timeouts, circuit breakers, backpressure, load shedding, jittered idempotent retries, graceful degradation) stop localized faults cascading across services.

Extending Chapter 3 against state corruption, **Distributed Sagas** replace lock-holding **two-phase commits** losing partition availability, sequencing local transactions whose **compensating transactions** semantically undo failures for eventual consistency.

Cross-zone replication, automated checksums, and immutable, corruption-aware backups prevent bit rot, operator mistakes, and tampering.

### **7.3 Chaos Engineering, Blameless Postmortems, and Canary Rollbacks**

Untested recovery paths fail in incidents; `P5 – Full Agentic Lifecycle` continuously validates resilience via shift-left fault-injection **chaos engineering** (latency, packet loss, dependency blackouts, instance terminations), confirming circuit breakers trip, fallbacks engage, MTTR targets hold.

Socio-technical readiness matters equally: RPO/RTO-aligned **disaster recovery (DR)** topologies, runbooks, escalation paths, and **blameless postmortems** turning surprises into deterministic guardrails (§1.5) while rebuilding shared team mental models against comprehension debt (§2.5).

Despite strong inner review loops (§2.6), `P4 – Power of Small` treats agent-generated, non-deterministic diffs as small, single-bounded-context hypotheses behind feature toggles and progressive canaries, automating instant rollback on telemetry regressions to isolate and revert escaping defects in minutes.

§9.4 covers resilience controls for runtime-agent reasoning loops, tool faults, and external state mutations.

---

# **Chapter 8: Navigating Emerging Tech and Absorbing AI Toolchain Churn**

### **8.1 Beyond Demo-Ware: Scenario-Driven Technology Adoption**

New AI, verifiable trust ledgers, edge autonomy, and post-quantum cryptography push teams toward endless theory or fragile prototypes. Effortless agentic MVPs and afternoon demos feign readiness – omitting quality attributes, boundaries, and operational controls until load forces costly rewrites. Architecture-led discovery:

* **`P2 – Quality Attributes First`:** Anchor experiments in quality attribute scenarios (§2.3): latency, throughput, auditability, security, cost.
* **`P3 – Just-in-Time Decisions`:** Defer lock-in via time-boxed spikes and readiness criteria before committing to immature dependencies.
* **`P4 – Power of Small`:** Encapsulate experiments behind narrow, domain-owned interfaces to replace volatile code cleanly.
* **`P5 – Full Agentic Lifecycle`:** Require automated verification, pipelines, and production telemetry in day-one exit criteria.

Architects translate hype into tradeoffs: consensus ledgers, specialized hardware, and novel protocols affect latency, throughput, regulatory compliance, and operational overhead; human-owned ADRs (§2.2) align stakeholders before capital lock-in.

### **8.2 Swappable Adapters and Portable Context**

Churn hits models, harnesses, retrieval engines, and protocols hardest; capabilities and pricing shift monthly. Tight coupling to one vendor harness or model API becomes an evolvability liability (§2.3). Two practices insulate delivery workflows and software products from AI ecosystem churn:

- Store context, baselines, contracts, and guardrails in versioned files and portable CI (§1.4, §2.1); avoid proprietary tool memory so swapping harnesses or models preserves memory and verification.
- Hide models and protocols behind domain-owned swappable adapters (`P4 – Power of Small`), backed by Chapter 3 data ownership, versioned schemas, and lineage/provenance metadata. Swap adapters for superior models; verify via contract tests without rewriting core logic.

---

# **Chapter 9: Architecting Agentic Systems: Bounding Probabilistic Runtimes**

Chapters 1–8 cover *agentic delivery*, while production products embed foundation models and **runtime agents**. They plan dynamically, retrieve enterprise context, and invoke external tools, introducing probabilistic behavior, marginal unit costs, and attack surfaces. Agentic Architecture bounds autonomy inside deterministic design.

### **9.1 The Seam Between Deterministic Domains and Probabilistic Agents**

Foundationally (`P4 – Power of Small`), separate probabilistic reasoning from deterministic bounded contexts (Chapter 3) holding core business rules, state invariants, and data ownership; outside, runtime agents orchestrate/adapt via authorized, strongly typed contracts, never bypassing APIs to query/mutate datastores.

Three Chapter 3 data disciplines ensure reliable, auditable agents. **Machine-readable semantics** (domain glossaries, typed tool schemas, explicit invariant descriptions) provide unambiguous concepts over overloaded fields. **Trustworthy retrieval metadata** (single-component ownership, lineage, provenance, freshness, sensitivity) ensures RAG/context pipelines feed agents authoritative, permission-filtered facts. **Immutable action logs** record autonomous transitions/tool calls in append-only/Event Sourcing (§3.2) for deterministic state reconstruction, replay debugging, and verifiable audit trails.

### **9.2 Runtime Threat Surfaces and On-Behalf-Of Zero-Trust Identity**

Live traffic brings §4.2 threats (prompt injection, context poisoning, supply-chain compromise, over-privileged credentials) into multi-tenant runtimes; OWASP LLM Top 10 and Agentic AI taxonomies highlight three amplifiers:

* **Cross-boundary injection and memory poisoning:** Untrusted emails, web pages, uploads, or APIs hijack goals or corrupt shared indexes and cross-tenant memory.
* **Dynamic tool/plugin exposure:** Discovery or third-party gateways return manipulated payloads or unintended side effects.
* **Confused-deputy escalation:** Chained calls exceed user authority.

Extending §4.3 Zero-Trust controls (sandboxes, restricted egress, out-of-context secrets), runtime identity enforces delegation:

* **On-behalf-of tokens:** Ephemeral RBAC/ABAC tokens – never static superusers – intersect user permissions and requested actions.
* **Dual-principal nonrepudiation:** Tamper-resistant audits log user and agent across tool calls and state changes.

### **9.3 Unit Economics (FinOps), Asynchronous Scaling, and Inference Latency**

Unlike microservices' near-zero marginal cost, runtime agents burn substantial compute and tokens per action. **Unit economics – balancing cost, accuracy, and latency** – joins CAP and PACELC (§3.2); reasoning loops erode margins even when functional and latency targets hold.

* **Asynchronous loops:** Planning and tool loops span hundreds of milliseconds to minutes, breaking synchronous HTTP under bursts. Decouple via durable async queues, stateless workers, externalized state (§5.2), multi-provider load balancing, and jittered exponential backoff (§5.3), preventing brownout retry storms.
* **TTFT vs. end-to-end latency:** Large prompts, bloated chunks, and verbose schemas inflate **time-to-first-token (TTFT)**; trim tools, bound context, and cache prefixes (**prompt caching**). Sequential **handoffs and multi-step turns** compound trajectory latency: set budgets, cut chatter, parallelize independent calls and sub-tasks, replace heavy lookups with **hybrid retrieval** (indexed/full-text and vector), cache equivalent answers (**semantic caching**), route classification/extraction to smaller models, reserving frontier models for hard reasoning. **Streaming** outputs and progress preserves multi-second responsiveness.

### **9.4 Runtime Control Catalogue, State Safety, and Dual-Dimension Governance**

§§9.2–9.3, resource caps, and output validation form a multi-attribute runtime control layer:

| Runtime Control Category | Concrete Architectural Mechanisms | Quality Attributes Served |
|---|---|---|
| **Budgets & hard limits** | Per-task token, cost, step/iteration, and wall-clock caps; per-tenant rate quotas | Scalability, Resilience, FinOps Cost |
| **Isolation & least privilege** | On-behalf-of token intersection, tool sandboxes with restricted egress, gateway secret injection (§9.2) | Security, Resilience |
| **Validation & deterministic fallbacks** | Strict output/argument schema checks, confidence thresholds, model fallbacks, deterministic rule-based paths, agentic circuit breakers | Resilience, Integrity |
| **Routing & multi-tier caching** | Small-vs.-frontier model routing, prompt and semantic caching, hybrid retrieval (§9.3) | Performance, Scalability, FinOps Cost |
| **Checkpoints & trajectory observability** | Risk-proportional human approval checkpoints, dual-principal audit logs, distributed trajectory tracing | Security, Auditability, Performance |

* **Idempotent writes, sagas, human checkpoints:** Make mutating endpoints idempotent inside compensating Distributed Sagas (§7.2) across APIs/contexts for rollback; require human approval before irreversible or high-blast-radius actions – payments, destructive data ops, permission changes (§1.5).
* **Dual-dimension governance (`P2 – Quality Attributes First`, `P5 – Full Agentic Lifecycle`):** Track scenarios (§2.3) and telemetry across **statistical/behavioral quality** (accuracy, precision, recall, hallucination, compliance, drift) and **runtime behavior** (`p50, p95, p99` prompt/inference/tool latency, throughput, failures, token cost/outcome). Run adversarial fault-injection (malformed tool responses, timeouts, truncated context, prompt injections) before release and continuously to verify guardrails and fallbacks.

---

# **Chapter 10: Conclusion**

### **10.1 New Economics, Enduring Foundations**

Software architecture still delivers continuous business value via tradeoffs across quality attributes, domain boundaries, design decisions, and structural debt, whether humans or agents code. Components never operate in isolation; every choice shapes production.

Changed code generation economics, faster structural drift, and probabilistic delivery and runtime actors drive parallel changes detached docs and reviews cannot govern. Store living context (§1.4, §2.1) with automated verification in version control so humans command design.

### **10.2 The Agentic Architecture Model at a Glance**

Agentic Architecture extends Continuous Architecture via continuous delivery, DevOps, and DevSecOps, connecting six principles, eight pillars, and four focus areas. Across all four focus areas, pairing §1.5 probabilistic guidance with deterministic guardrails, inner agent review loops, and §2.6 production feedback lets speed strengthen evolvability, not entropy.

```mermaid
flowchart TD
  subgraph P["Six Principles (Why)"]
    P1["P1 – Living Architecture"]
    P2["P2 – Quality Attributes First"]
    P3["P3 – Just-in-Time Decisions"]
    P4["P4 – Power of Small"]
    P5["P5 – Full Agentic Lifecycle"]
    P6["P6 – Teams Mirror Domains"]
  end

  subgraph L["Eight Conceptual Pillars (What)"]
    L1["1. Evolve architecture with code"]
    L2["2. Right-sized JIT planning"]
    L3["3. Adaptable agentic baseline"]
    L4["4. Automated deterministic guardrails"]
    L5["5. AI sparring on one-way doors"]
    L6["6. AI-maintained docs & debt registry"]
    L7["7. Inner agent reviews & feedback loops"]
    L8["8. Well-fenced team & agent boundaries"]
  end

  subgraph F["Four Focus Areas (Where)"]
    F1["Domain Data & Shared Semantics (Ch. 3)"]
    F2["Cross-Cutting Quality Attributes (Ch. 4–7)"]
    F3["Architecture-Led Tech Adoption (Ch. 8)"]
    F4["Architecting Agentic Systems (Ch. 9)"]
  end

  P1 --> L1 & L6
  P2 --> L3 & L4
  P3 --> L2 & L5
  P4 --> L8
  P5 --> L4 & L7
  P6 --> L8
  L --> F
```

### **10.3 Judgment, Comprehension, and Human Agency**

Automating syntax and documentation narrows the architecture-implementation gap, embedding daily judgment in product teams with federated stewardship (§1.5). Models, harnesses, and protocols evolve fast, yet humans, not probabilistic machines, frame problems, align competing stakeholders, preserve comprehension, and own tradeoffs. Living context, deterministic guardrails, and human agency turn agentic speed into durable advantage.

---

# **Appendix A: Glossary of Core Terms**

* **Adaptable agentic baseline:** Team-tailored repo kit – agent instructions, conventions, templates, guardrail presets – architects supply (§1.4).
* **Agentic delivery:** AI-assisted engineering where coding, testing, review agents help human teams build/evolve systems (§1.2).
* **Agentic systems:** Production software embedding foundation models and autonomous tool-calling runtime agents (§1.2, Chapter 9).
* **Architect-as-a-service:** Federated architects support teams via baselines, contracts, coaching, sparring – not approval queues (§1.5).
* **Comprehension debt:** Lost human understanding of systems despite green code, tests, docs (§2.5).
* **Conceptual integrity:** System-wide coherence of principles, domain boundaries, and interaction patterns (§1.3, §1.5).
* **Deterministic guardrails:** Executable checks (fitness functions, dependency, contract, schema, security/license scans) blocking non-compliant changes (§1.5).
* **Earned autonomy:** Scaling human review with reversibility, blast radius, verification maturity over uniform gates (§1.5).
* **Fitness function:** Automated test/metric verifying code preserves a boundary or quality threshold (§1.4, §2.6).
* **Living context:** Repo architecture, glossaries, contracts, ADRs, debt AI-updated with code in shared reviews (§1.4, §2.1).
* **One-way vs. two-way doors:** Irreversible commitments (just-in-time planning, AI sparring, human ADRs) vs. fast reversible choices (`P3 – Just-in-Time Decisions`, §2.2).
* **Probabilistic guidance:** Interpretable artifacts (living architecture, ADRs, instructions, glossaries, plans) steering *how* humans and agents work (§1.5).
* **Progressive disclosure (hierarchical context):** Layering context from root overview to bounded-context details and history so humans/agents load task-relevant context (§2.1).
* **Realized architecture:** Actual production structure and behavior, unlike detached up-front diagrams (§1.2).

---

# **Appendix B: Illustrative Repository Blueprint**

Agentic Architecture prescribes artifact roles, not mandatory filenames or tool-specific folder conventions (§2.1). This vendor-neutral version-control layout colocates hierarchical living context, adaptable agentic baseline, dual-role domain contracts, and deterministic guardrails.

```text
repo-root/
├── ARCHITECTURE.md                 # Concise root overview: system context, bounded-context map, global invariants
├── AGENTS.md                       # Root adaptable agentic baseline: global conventions, workflow & guardrail rules
├── docs/
│   ├── adr/
│   │   ├── index.md                # Lightweight ADR summary index (loaded first; full records read on demand)
│   │   └── 0014-order-events.md    # Concise human-owned ADR for a one-way-door decision
│   └── debt-registry.md            # Visible technical & comprehension debt items tied to QA impact
├── domains/
│   ├── ordering/                   # Bounded context owned by a single domain team (P4, P6)
│   │   ├── CONTEXT.md              # Domain-scoped ubiquitous language glossary, local invariants & agent baseline
│   │   ├── contracts/              # Dual-role artifacts: OpenAPI / AsyncAPI / schema definitions
│   │   └── src/                    # Domain implementation (single-writer ownership over ordering state)
│   └── billing/
│       ├── CONTEXT.md
│       ├── contracts/
│       └── src/
└── tests/
    ├── architecture/               # Deterministic guardrails: dependency, layer, and single-writer fitness functions
    └── contracts/                  # Consumer-driven contract verification run in CI and merge queues
```
