# M1 relevance adjudication — P081–P090

Date: 2026-12-13 JST. Milestone ID: 1 (open). Starting main: `f546628ee11ebb46f4c8e131f680e25b121df659`. Additional spending: JPY 0.

## Scope and method

Consecutive bounded adjudication of ten existing indexed works under the research constitution and the existing RQ1–RQ3. Read all ten paper cards and their five historical evidence records; freshly revisited two primary PDFs (P085, P088) by exact indexed URL, not a new discovery search. The earlier search strings and inclusion/exclusion history remain in the linked source records. Include provisionally when the identified primary research and reported method/results provide direct technical evidence or a material comparator, confounder, or limitation for the program. Relevance is not a favorable result for PDC. Do not count alternate versions or repeat visits. No independent adjudicator; no exhaustive search denominator or full formal relevance count established.

## Individual adjudication

| ID | Identity (DOI where available) | Method / relevance | Limitation | Decision |
|---|---|---|---|---|
| P081 | 10.1145/3078468.3078479 | 28-day production VDI storage trace; 75.5% of VM-level traffic from disconnected but powered-on VMs; PC-nonownership resource accounting | Traffic is not avoidable energy or cost; one installation | Provisional include |
| P082 | 10.1007/s11042-021-10708-3 | TeCLA scripted display-change measurement, campus deployment; RQ1 measurement baseline candidate | Not photon-level or useful-work completion, OS/protocol confounding | Provisional include |
| P083 | 10.1109/CloudCom.2010.106 | VDBench controlled latency/loss and VM-load tests; RQ1 shared-resource contention | Server trace proxy misses client stages; historic stack and inconsistent printed percentage | Provisional include |
| P084 | 10.1371/journal.pone.0207512 | Scripted office/web/video protocol comparison; RQ1 traffic-quality tradeoff | Different hosting arrangements, derived MOS and uncongested access | Provisional include |
| P085 | NSDI 2025 official proceedings; DOI not located | Mobile cloud gaming pipeline measurement and intervention, RQ1 alternative to AI latency hiding | Game-specific pipeline, edge placement and record selection | Provisional include |
| P086 | 10.1145/2742647.2742657 | Kahawai collaborative rendering with mobile GPU and remote enhancement; RQ1/RQ3 local fallback | Requires local runtime/assets and specialized coordination; offline play is not durable knowledge work | Provisional include |
| P087 | USENIX ATC 2008 proceedings; DOI not confirmed | Predictive client display with repairs; non-generative RQ1 comparator family | Small student sample, sparse predictions, no required completed documents | Provisional include |
| P088 | 10.1109/TVCG.2014.2346452 | Counterbalanced visual-analysis latency experiment; RQ1 behavior and order effects | Open-ended work, no quality score or verified correct insights | Provisional include |
| P089 | OSDI 2026 official proceedings; paper DOI not confirmed | libDSE speculative execution with persistence dependencies and commit barrier; RQ2 external effects, RQ1 non-AI alternative | Cloud-only workloads; archive DOI is not paper DOI; no authorized exact reproduction | Provisional include |
| P090 | 10.1145/1357054.1357072 | Counterbalanced interruptions during email work; RQ1 attention and time-accounting confounder | Active-task time excludes interruptions; limited quality measures and population | Provisional include |

Existing method records: [P081](2026-12-04-vdi-workload-and-consolidation.md), [P082–P084](2026-12-04-remote-interaction-measurement.md), [P085–P086](2026-12-04-mobile-rendering-interaction.md), [P087–P089](2026-12-04-speculation-and-interaction.md), [P090](2026-12-04-interruption-and-notification-cost.md). Eight decisions rely on these earlier records, not a fresh original inspection.

## Fresh original-source checks

### P085 — LoopTailor
[Official proceedings](https://www.usenix.org/conference/nsdi25/presentation/li-yang), [published PDF](https://www.usenix.org/system/files/nsdi25-li-yang.pdf). Access 2026-12-13. Sections 2.2 and 5.1–5.3; PDF page index 11 (printed 605) visually inspected. The November 2023 evaluation retained 21,743 records collected using 100 mobile devices. Mean interactive latency was 139 ms before optimization and 91 ms after; p99 was 158 and 95 ms, respectively. Mean non-network latency was 121 and 76 ms. Descriptive arithmetic: mean reduction 48/139 = 34.5%; p99 reduction 63/158 = 39.9%; 45/48 = 93.75% of the difference in rounded means is accounted for by the non-network component (not a causal attribution or a percentile decomposition). Table 4 additionally compares disabling VSync (106 ms mean, 121 ms p99) and in-VM streaming (141 ms mean, 162 ms p99); disabling VSync has visual side effects. The separate initial measurement (section 2.2) excluded about 6% of records including insufficient-bandwidth cases, retaining 20,096, with 81% of valid records in the same city as the server. Do not apply that exclusion percentage to the November evaluation. No general productivity, durable task completion, or PDC measurement.

### P088 — Liu and Heer
[Institutional publication record and DOI](https://idl.uw.edu/papers/latency), [PDF](https://idl.cs.washington.edu/files/2014-Latency-InfoVis.pdf). Access 2026-12-13. Sections 3–6, especially 5.3 and 6.1; page index 7 visually inspected. Sixteen participants, 32 sessions, 500 ms extra delay for selected queries. Figure 6 reports likelihood-ratio tests for observation rate (p=.01922), generalization rate (p=.002735), and hypothesis rate (p=.003752); single-view observation and generalization did not show significant main effects. Section 5.3.2 reports latency-by-order interactions for observation and generalization rates; prior slow condition can influence the following faster session. Session length was not significantly different. The authors did not score the quality of coded verbal insights. These are original reported analyses, not new PDC statistics, and are not proof of equivalence or robust effects for all task types. Raw logs and R scripts are referenced in the article; current availability, license, and executable reproduction not checked.

## Implications and counterevidence

An RQ1 comparison that uses RTT alone, an unoptimized remote desktop, or only elapsed work time can misattribute graphics-pipeline improvements or changed human behavior to asynchronous AI. Candidate observations for a later human-approved protocol: input-to-display latency with component breakdown, equivalent task quality and completeness, active human time versus elapsed completion time, correction/review effort, all attempted tasks including failures, and counterbalanced order with carryover sensitivity. These are proposals, not new criteria or selected baselines. Gaming evidence cannot establish knowledge-work usability; open-ended insight rates cannot establish verified output quality. H1–H3 remain unvalidated.

## Counts and status

10 provisional includes, zero exclusions or deferrals in this bounded batch, 90 consecutive adjudications in the current series (prior 80 plus 10). Formal verified-relevant count unknown. Index unchanged: 202 entries and distinct IDs; 162 distinct populated normalized DOIs; 157 published relevant-section records, 45 author-manuscript plus published-metadata records. No new distinct works, new scientific experiments, independent reproductions or proofs. No holdout, protected-file changes, promotion, cloud provisioning, or paid API.
