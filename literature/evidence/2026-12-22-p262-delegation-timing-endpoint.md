# P262 — Delegation effort versus elapsed time and stopping-rule boundary

Date: 2026-12-22 JST. Milestone ID: 1 (open). Starting revision: 7d949a686159b729f9362b12d1e35de7be41b620. Additional spending JPY 0. Literature screening, not execution.

## Search and identity

Queries: "human AI agent asynchronous task delegation review waiting time empirical study CHI 2026"; follow-up: '"Delegating or Doing" Dizon Sta Maria conference DOI'; also checked '"2608.19551" "completion time" "Kruskal"' (no results). Parallel exploratory search on offline browser storage was not advanced because the fixed H3 fixture does not need another gate. The selected work addresses a specific RQ1 unresolved question: whether fewer manual actions imply less quality-matched task time. Deduplicated against all 261 index entries by title, author strings, DOI and arXiv identifier; no matching work. Manuscript and proceedings are counted once, not separately. Not an exhaustive search.

Sources accessed 2026-12-22:
- [Author manuscript, arXiv:2608.19551](https://arxiv.org/abs/2608.19551), dated August 20, 2026 in arXiv metadata; accessible text includes sections 3–6. The manuscript has a placeholder ACM DOI.
- [Institutional publication record](https://dlsu-hxil.org/papers/delegatingordoing/) supplies ACM DOI 10.1145/3841580.3841625 and HAI 2026 Article 19, 1–9. [Conference](https://hai-conference.net/hai2026/) confirms November 16–19, 2026 and best-paper award. Publisher DOI, separate arXiv HTML/PDF requests were inaccessible; no publisher-byte equivalence or figure-image inspection claimed.
- No source data, code, fixed artifact or license verified; no reproduction attempted.

## Method extraction (manuscript sections 3–4)

A CMS provides GUI and MCP paths to a common REST backend; the assistant uses Gemini 3.1 Flash-Lite. Three between-person conditions: conventional UI only (23 analyzed), optional agent (25), and encouraged agent with manual UI still available (25). 78 initially allocated using sequential rotation, 73 completed; 16 CRUD scenarios in fixed order. All participants were undergraduates. No network-delay manipulation. The duration model uses log duration and mixed effects; click/navigation/scroll counts use negative-binomial models. Chat turns are a proxy, not a validated measure of reliance.

| Condition | Mean task duration (s) | Mean clicks | Mean page navigations |
|---|---:|---:|---:|
| Traditional | 48.20 | 9.99 | 2.14 |
| AI-first | 46.60 | 5.71 | 1.56 |
| Hybrid | 51.90 | 8.05 | 1.91 |

Reported omnibus duration F(2,64.6)=0.26, p=.772. AI-first versus traditional clicks p<.001. Descriptive reduction in clicks (9.99-5.71)/9.99 = 42.84%; duration difference -1.60 s (-3.32%), not a demonstrated improvement or equivalence. Values are reported means, not PDC measurements. No confidence interval or equivalence margin extracted. The participant-level latent-scale ICC for chat turns is .50; not a causal trust measure.

## Endpoint audit and relevance

Section 4.3 describes task termination on invocation of the expected REST endpoint or participant abandonment using the failure control; the next task begins automatically. The manuscript also characterizes the window as including verification. Section 4.2 does not require verification of every action. The expected endpoint alone does not establish correct payload, final application state, or later user confirmation; the exact failure inclusion in the duration model and quality-matched success denominator are not established by the inspected passages. Treat the reported time as the authors' task-timing outcome, not necessarily time to independently verified correct completion. Redirects after successful tool calls also contribute system-initiated navigation events.

RQ1 implication: fewer manual actions may coexist with similar elapsed times. A future quality-matched comparison needs to distinguish request/interaction effort, agent waiting, final-state correctness, review/correction, and failed attempts; no new evaluation gate or numeric threshold. The study is neither a remote-desktop comparison nor asynchronous concurrency or latency intervention. It cannot determine the slope of task time against WAN delay. Unequal attrition, nonrandom round-robin enrollment, fixed task order, one student sample, one CMS/model, unverified raw data and no subjective workload data limit inference. Nonsignificance does not prove equality; participant variation is a possible design consideration, not proof of stable individual traits. No PDC novelty or H1 rejection/validation.
