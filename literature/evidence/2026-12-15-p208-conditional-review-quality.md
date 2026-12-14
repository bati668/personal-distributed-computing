# P208 — Conditional review correctness versus aggregate performance

Date: 2026-12-15 JST. Milestone ID: 1 (open). Starting revision: `8090b325059c6e0eb5043a2bbf4d40afb5fb8c97`. Additional spending JPY 0. Literature evidence, not an executed PDC experiment.

## Search and identity

Targeted search expressions: `Buccinca Malaya Gajos To Trust or to Think cognitive forcing functions reduce overreliance AI assisted decision making experiment time DOI CHI`; `AI assisted decision making cognitive forcing functions time accuracy Buçinca 2021 author full text`. Known-item follow-up, not exhaustive database search; no retrieval denominator or complete exclusion ledger established. Institutional publication record and author PDF agree on title, authors, venue, article 188 and DOI 10.1145/3449287. ACM landing page retrieval failed. The institutional page distinguishes author and publisher versions; conservatively retain manuscript/metadata access-depth label, despite publication formatting. DOI and normalized title absent from all 207 starting index rows; arXiv is not a separate work.

## Evidence extraction (P208)

[Primary PDF](https://www.eecs.harvard.edu/~kgajos/papers/2021/bucinca21trust.pdf), sections 3.1–3.6 and 4.1, Table 1 (printed page 188:10, PDF page 10; table visually checked). US MTurk participants: 260 recruited, 49 excluded for invalid selections and 12 for only unreported exploratory conditions, leaving 199. Each received two randomly assigned conditions from nine, 13 questions per block including one practice; six conditions reported. Simulated AI recognized the carbohydrate source correctly on 75% of trials. One of three deliberation designs imposed a 30-second display delay. Mixed-effects analysis accounted for repeated participants; post-hoc comparisons used Holm–Bonferroni correction.

Table 1 adjusted overall decision correctness (marginal means, standard errors in parentheses):

| Trial subset | No AI | Immediate explanation category (SXAI) | Cognitive forcing category (CFF) |
|---|---:|---:|---:|
| All | .17 (.03) | .35 (.02) | .33 (.02) |
| Incorrect AI prediction (matched questions for no AI) | .18 (.02) | .03 (.02) | .09 (.01) |

The authors report no significant overall difference between the two AI categories; on incorrect-prediction trials CFF exceeded SXAI, but both were below no AI. Values are adjusted means, not raw proportions or independent samples. The reported aggregate significance is not an equivalence test.

## PDC implication and competing explanation

The prior [review-surface gap](../research_gaps/2026-12-12-rq1-review-surface-and-delegation.md) and [P207](2026-12-15-p207-review-effort-measurement.md) already require quality-matched review. P208 adds a concrete reason to avoid relying on aggregate accuracy: a fast interface may hide poor correction performance in the subset requiring human intervention. Candidate diagnostic only: in a future approved public comparison, use the same independently specified task/error cases across interfaces, separately describe acceptance of correct results, correction of incorrect results, erroneous acceptance and elapsed/active time. Do not condition only on successful completions or treat repeated tasks within a participant as independent. Existing cognitive-forcing designs are a competing explanation/possible control, not a novel PDC feature. No gap promotion, comparator adoption or scoring change.

Limits: simplified nutrition task, simulated advice and selective exclusions; no actual LLM, AR/phone versus PC contrast, network manipulation, or verified per-arm task-duration comparison. The 30-second intervention is not a measured network latency benefit. No independent reanalysis of raw data, reproduction, or evidence for H1–H3. The [institutional record](https://www.iis.seas.harvard.edu/papers/2021/bucinca2021trust.shtml) and DOI identify the peer-reviewed work; no publisher-byte verification.
