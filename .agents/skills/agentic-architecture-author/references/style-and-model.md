# Style, Model & Canonical-Home Reference (English)

## 1. Canonical Principle Handles (`P1`–`P6`)
Always cite principles in prose using these exact backticked handles:
- `P1 – Living Architecture` *(includes debt visibility)*
- `P2 – Quality Attributes First`
- `P3 – Just-in-Time Decisions` *(two-way doors fast; irreversible one-way doors just in time with AI sparring + ADRs)*
- `P4 – Power of Small` *(small bounded contexts, tasks, and diffs)*
- `P5 – Full Agentic Lifecycle`
- `P6 – Teams Mirror Domains`

## 2. Canonical Eight Pillar Titles (§1.4 & Manifesto 1:1)
1. `Evolve architecture alongside code`
2. `Support teams and agents with right-sized planning`
3. `Provide an adaptable agentic baseline`
4. `Enforce boundaries with automated guardrails`
5. `Run AI sparring on irreversible decisions`
6. `Use AI to keep documentation and debt current`
7. `Anchor autonomy in inner agent reviews and feedback loops`
8. `Design well-fenced boundaries for teams and agents`

## 3. One Canonical Home per Concept

| Concept | Canonical Home | Rule Elsewhere |
|---|---|---|
| Executive summary | **In a Nutshell** (top) | Ch. 10 covers only synthesis, diagram, and human agency |
| Dual scope + 6 traditional elements | **§1.2** | Refer back rather than re-listing |
| Concept definition, enabling practices, 3 layers, baseline | **§1.4** | §2.3 focuses only on encoding scenario thresholds |
| Federated architect role, guidance vs. guardrails, earned autonomy | **§1.5** | §2.1 covers day-to-day practice; Ch. 4/9 point back |
| Progressive disclosure & reviewed AI doc updates | **§2.1** | §4.2 links context poisoning back to §2.1 |
| Two-way vs. one-way doors & ADR criteria | **§2.2** | Cite `P3` and §2.2 |
| Quality attribute scenarios, Evolvability, FinOps | **§2.3** | Cite `quality attribute scenarios (§2.3)` |
| Bounded-context justification, WIP discipline, brownfield fencing | **§2.4** | Later chapters state only specific consequences |
| 5 debt dimensions (incl. comprehension debt) | **§2.5** | §7.3 links postmortems back to §2.5 |
| Pipeline stages, internal agent review loops, health metrics | **§2.6** | §5.4 covers throughput/merge queues; §6.2 covers loop latency |
| Single-writer ownership & *"favor immutability"* | **§3.3** | §9.1 applies to runtime agents |
| Agentic threats, Zero Trust sandboxes, delivery provenance | **§§4.2–4.3** | §9.2 covers only multi-tenant runtime amplifiers & on-behalf-of tokens |
| 7 overload mechanisms & cross-chapter matrix | **§§5.2–5.3** | Ch. 6 = latency angle; Ch. 7 = blast-radius angle + sagas |
| Runtime-agent control catalogue & dual governance | **Ch. 9** | Ch. 3–8 keep single-sentence pointers only |

## 4. Technical Accuracy Guardrails
- **Queueing (§6.1):** Describe saturation behavior as rising *"sharply and non-linearly"*, never *"exponentially"*.
- **CAP / PACELC (§3.2, §6.1):** Consistency vs. availability during partitions (CAP); consistency vs. latency during normal operation (PACELC).
- **Threat Frameworks (§4.2, §9.2):** Cite concrete standards (*NIST SP 800-30*, *NIST SP 800-154*, *OWASP Top 10 for LLM Applications*, *OWASP Agentic AI threat taxonomy*).
- **Latency (§9.3):** Separate per-inference **TTFT** (prompt/tool-schema/retrieval size) from **end-to-end trajectory latency** (agent handoffs and reasoning turns).
