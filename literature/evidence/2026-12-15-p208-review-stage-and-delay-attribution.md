# P208 — Review-stage correctness and attribution of delay

Date: 2026-12-15 JST. Milestone ID: 1 (open). Starting revision: `704e33df3a45c5a60bcd4abeafa8e9a9788db0c9`. Additional spending JPY 0. Targeted primary-source follow-up, not a new work, experiment, or independent reanalysis.

## Source and bounded question

The [earlier P208 extraction](2026-12-15-p208-conditional-review-quality.md) explicitly leaves per-arm duration unverified. Does the reported cognitive-forcing improvement establish that waiting improves full-task correctness, and can its time cost be quantified? Search expression: "Buçinca Malaya Gajos 2021 cognitive forcing functions time spent task duration response time decision making 30 seconds". Known-item follow-up, not a systematic retrieval denominator. [DOI 10.1145/3449287](https://doi.org/10.1145/3449287); [author-hosted PDF](https://www.eecs.harvard.edu/~kgajos/papers/2021/bucinca21trust.pdf). Read Sections 3.2–3.6, 4.1 and Table 2; visually checked printed pages 188:7, 188:9 and 188:11 (zero-based PDF pages 6, 8, 10). Same author-hosted work as P208; publisher-byte identity not verified. Index unchanged.

## Distinct stages of a correct decision

The source experiment analyzed 199 participants after exclusions, with two randomized condition blocks of 13 questions each (one practice per block). Simulated AI identified the target ingredient correctly on 75% of trials. Table 2 reports adjusted marginal means for trials on which its prediction was wrong:

| Outcome | Immediate explanation category (SXAI) | Cognitive forcing category (CFF) | Reported contrast |
|---|---:|---:|---|
| Correct target identification | .08 | .27 | p much less than .0001; d=.66 |
| Correct complete decision | .03 | .09 | p=.003; d=.37 |
| Agreement with wrong AI, target identification | .64 | .48 | p=.003; d=.36 |
| Agreement with wrong AI, complete decision | .30 | .26 | not significant; d=.12 |

The increases in adjusted correctness means are 19 and 6 percentage points, respectively. Do not treat these as raw paired transition probabilities, subtract them to estimate a causal mediation effect, or infer a significant difference between the two improvements. The mixed models and repeated observations do not provide a joint transition table. The reported absence of significance for complete-decision agreement does not establish equality. Detecting an erroneous component and producing a fully correct replacement are distinct outcomes.

## Delay attribution and remaining limitation

The CFF category pools on-demand access, initial human judgment followed by an opportunity to revise, and a 30-second delayed suggestion. Section 4.1 reports no significant within-category differences; this neither identifies a delay-only effect nor proves the three interfaces equivalent. Section 3.5 reports a 15-minute mean duration for the entire study, including its procedure; Section 3.6 does not list per-task elapsed time as an objective endpoint. No per-condition time distribution or paired accuracy/time data was found in these inspected sections. No data or code reanalysis; no new publisher-format verification. The 30-second display manipulation is not a WAN latency measure, and should not be multiplied by the pooled category effect to claim a time/quality benefit.

## PDC interpretation

For RQ1, a future approved comparison should distinguish detection, successful correction, incorrect approval, end-to-end elapsed time and active human effort. Hold the AI outputs, their error cases, review obligations and interaction policy fixed when varying transport latency; compare deliberation policies separately rather than attributing a bundled intervention's effect to network latency. For example, a phone could correctly flag an erroneous paragraph yet still require a large display to repair the document. This is a hypothetical measurement example, not a PDC result. See the existing [review-surface gap](../research_gaps/2026-12-12-rq1-review-surface-and-delegation.md). No new gap, metric requirement, baseline, criterion, architecture, or hypothesis version adopted. Simplified food task, controlled simulated errors, participant exclusions, no real LLM or device/network comparison; H1–H3 remain unvalidated.