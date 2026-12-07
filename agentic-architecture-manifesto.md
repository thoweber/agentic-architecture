# **The Agentic Architecture Manifesto**

**Agentic Architecture** extends *Continuous Architecture* into AI-assisted software engineering. It governs **agentic delivery**—how human teams and autonomous coding agents design, verify, and evolve systems together—while extending the same boundary discipline to **agentic systems** that run autonomous agents in production. Its purpose remains enduring: delivering early, continuous business value while satisfying critical quality attributes across **evolvability**, security, scalability, performance, resilience, and cost efficiency. Avoiding both ivory-tower gatekeeping and unguided "vibe coding," it pairs federated stewardship with day-to-day team autonomy so engineers focus on domain modeling, problem framing, and high-leverage tradeoffs rather than routine toil.

### **Our Eight Pillars**

* **Evolve architecture alongside code:** Keep a lean textual architecture description and Architectural Decision Records (ADRs) in version control and update them in the same change as the code so shared context matches the **realized architecture** in production.
* **Support teams and agents with right-sized planning:** Align just in time on affected boundaries, contracts, and quality constraints before generating non-trivial changes—preventing rework without up-front waterfall ceremony.
* **Provide an adaptable agentic baseline:** Supply a lean, repository-resident starter kit of agent instructions, conventions, templates, and guardrail presets as a service that domain teams tailor, own, and evolve.
* **Enforce boundaries with automated guardrails:** Express dependency rules, contracts, and **fitness functions** as deterministic checks that block violations immediately and let agents self-correct—starting small and promoting stable guidance into guardrails.
* **Run AI sparring on irreversible decisions:** Move fast on reversible two-way doors, and use AI to challenge assumptions and stress-test tradeoffs right before committing to high-cost **one-way doors**, recording outcomes in human-owned ADRs.
* **Use AI to keep documentation and debt current:** Offload routine updates of architecture views, ADRs, and the **technical debt registry** to AI—verified through the same review pipeline as code—while actively guarding against **comprehension debt**.
* **Anchor autonomy in inner agent reviews and feedback loops:** Run deterministic checks and internal agent-to-agent review loops before notifying human reviewers, scaling human review depth with risk and closing the loop with production telemetry.
* **Design well-fenced boundaries for teams and agents:** Align software modules, domain-owned contracts, and team topologies around small **bounded contexts** so parallel agents and human engineers operate within clear context and blast-radius limits.

### **How We Operate**

* **Federated Stewardship & Architect-as-a-Service:** "The architect" is an explicitly assigned role—not necessarily a job title—that scales by federation. Accountable for the architectural process and system-wide **conceptual integrity**, the architect acts as a **servant leader** and **architect-as-a-service**—curating the shared baseline, stewarding cross-domain contracts, coaching, and facilitating cross-cutting tradeoffs rather than running a mandatory approval queue.
* **Probabilistic Guidance, Deterministic Guardrails:** **Probabilistic guidance** (living architecture views, ADRs, domain glossaries, and plans) is *read and interpreted* to steer *how* work is approached; **deterministic guardrails** (architecture tests, contract checks, and pipeline gates) *execute and block* to decide *what* may ship—with dual-role contracts bridging both and stable guidance continuously promoted into guardrails.
* **High-Signal Human Review, Earned Autonomy:** Human attention is our scarcest resource. Automated guardrails and internal reviewer agents resolve routine defects and drift first; remaining human review depth—and **earned autonomy**—scales with decision reversibility, **blast radius**, and codebase **verification maturity**, removing ceremony that adds no signal.
* **Human-Centered Leverage & Comprehension:** Machines absorb boilerplate, documentation upkeep, and routine structural verification, while small bounded contexts, deliberate work-in-progress discipline, and active decision sparring keep human engineers firmly in command of system understanding and accountability.

### **The Continuous Loop**

> 1. **Align Just in Time:** Frame boundaries, contracts, and quality scenarios using progressive-disclosure living context and right-sized planning—running AI sparring and recording human-owned ADRs on one-way doors before locking in commitments.
> 2. **Generate, Enforce & Self-Correct:** Evolve code, contracts, and living context together while deterministic guardrails and internal agent review loops catch drift in seconds—continuously promoting proven conventions into automated checks.
> 3. **Review High-Signal Tradeoffs & Learn from Production:** Focus human judgment where reversibility is low or blast radius is high, track architectural and comprehension debt transparently, and feed runtime telemetry back into the next iteration.
