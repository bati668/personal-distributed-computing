# End-to-end responsibilities and spatial work — 2026-12-03

Milestone ID: 1. Starting revision: `a46a0d7d8d8e059266920f96c711d48cc882f92c`. Search date: 2026-12-03. Four newly screened distinct works (one position paper and one preprint inspected with published identity), plus an uncounted technical guidance source. No original PDC experiment.

## Search protocol

Targeted public web queries, not an exhaustive systematic search:
- Saltzer Reed Clark end to end arguments system design reliable file transfer 1984 pdf DOI
- Pat Helland Life beyond distributed transactions CIDR 2007 pdf
- AR VR productivity working in virtual reality for a week comparative study 2022 office work Biener full text
- Augmented Reality Productivity In-the-Wild diary study Spacetop authors pdf DOI 2025
- transactional outbox pattern official AWS prescriptive guidance duplicate messages idempotent consumer
- augmented reality office productivity virtual monitors physical monitors knowledge work experiment headset text entry study CHI

Include primary research or primary design papers with identifiable methods/arguments directly relevant to task correctness or practical substitution of a PC interface. Count publication versions once. No prior work duplicated by canonical title or DOI. The Pavanatto 2021 monitor comparison was located but not extracted beyond abstract; defer and do not count in this pass. Carry/Find and SEC 2025 leads remain deferred.

## Entry 1 — End-to-End Arguments (P032)

[Author-hosted manuscript](https://web.mit.edu/saltzer/www/publications/endtoend/endtoend.pdf), [bibliographic DOI record](https://cir.nii.ac.jp/crid/1362825894072220800). The 1981 and revised 1984 versions are one work for counting. PDF pp. 2–5: careful file transfer considers errors in storage, memory, software, network and hosts; end applications must check their actual intended result even when network delivery is reliable. A lower-layer retry can still be worthwhile for efficiency. Page 2 visually checked. This is a design argument with examples, not a measured comparison. It challenges novelty based solely on distinguishing message arrival from successful work.

## Entry 2 — Life beyond Distributed Transactions (P033)

[CIDR proceedings PDF](https://www.cidrdb.org/cidr2007/papers/cidr07p15.pdf). First page visually checked; explicitly a position paper. Relevant pp. 138–140: independently managed entities, retries and remembering previous effects at the recipient; the information needed for duplicate detection should accompany entity migration. No DOI identified. The argument assumes a scalable application setting and is not a benchmark of mobile disconnection or permanent loss of an effect authority. The position paper excludes availability from its main scope; do not infer a general impossibility theorem.

Supplementary non-paper source: [AWS transactional outbox guidance](https://docs.aws.amazon.com/prescriptive-guidance/latest/cloud-design-patterns/transactional-outbox.html). Atomic local data/event recording addresses the dual-write problem, but downstream duplicate messages still require idempotent handling. No services provisioned. Do not count guidance as a paper or assume FIFO messaging guarantees exactly-once arbitrary external effects.

## Entry 3 — VR for one workweek (P034)

[Published PDF](https://pokristensson.com/pubs/BienerEtAlTVCGISMAR2022.pdf), DOI on first page. Relevant sections 3.1, results and 4.1; Fig. 1 and Fig. 3/Table 2 visually checked. Sixteen analyzed participants worked in both conditions, counterbalanced, with five eight-hour days each. The VR condition used a Quest 2 and a physical keyboard/touchpad with remote display; participants chose actual work rather than identical prescribed tasks. Self-rated productivity (7-point scale) averaged 4.11 in VR versus 4.89 physical; two participants withdrew on day one of VR. Reported means are not objective task throughput. Table 2 appears to report F=1.01, p=.01, partial eta-squared=.46 for the productivity environment effect (df 1,15); these do not appear mutually consistent. Do not reuse that inferential statistic without checking underlying data. The paper links an [anonymized dataset](https://gitlab.com/mixedrealitylab/quantifying-the-effects-of-working-in-vr-for-one-week); not downloaded or reanalyzed here. Hardware, task variability, attrition and short study horizon constrain generalization to optical AR glasses or current devices.

## Entry 4 — AR productivity diary (P035)

[Author preprint HTML](https://arxiv.org/html/2502.14241v1) sections 2, 3.6, 5, 6.3; [published identity](https://pubmed.ncbi.nlm.nih.gov/40711904/), DOI 10.1109/TVCG.2025.3592962. The linked final PDF could not be opened, so detailed extraction is from preprint v1, not verified final text. Fourteen participants used a Sightful Spacetop EA, optical see-through glasses tethered to a keyboard/trackpad base, for daily sessions of at least 40 minutes over two weeks. Preprint reports 143 sessions, 98 involving another physical display, including 83 phone and 28 computer sessions (nonexclusive). Browser-only software and display constraints motivated some continued computer use. The design did not require full computer replacement or randomly compare output quality; diary observations cannot establish causal productivity effects. Count preprint and journal as one work.

## Synthesis and evidence limits

System-level task recovery and end-user interface sufficiency are separate obligations. A fault-tolerant compute plane does not ensure an application effect occurred, and a usable wearable display does not show a dedicated PC is unnecessary. The reviewed designs and studies already cover these subproblems; combining them is not automatically novel. See [candidate gap](../research_gaps/2026-12-03-endpoints-and-xr-gaps.md). No candidate executed, no proof, no independent replication. No changes to SSOT, criteria, harness or baselines. Additional spending JPY 0.
