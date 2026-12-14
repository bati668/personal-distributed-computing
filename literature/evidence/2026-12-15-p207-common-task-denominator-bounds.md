# P207 — common-task denominator bounds

Date: 2026-12-15 JST. Milestone ID: 1 (open). Starting revision: `097497ebaebc971f22ac127b756405fbb7fb9ae8`. Additional spending JPY 0. Targeted source-quality follow-up and arithmetic identification analysis, not a new paper, experiment, regression reanalysis, or independent reproduction.

## Selection, source and access

The earlier [P207 record](2026-12-15-p207-review-effort-measurement.md) explicitly distinguishes available-case percentages from paired contrasts. This follow-up asks whether the direction of the paired binary contrast is even identifiable from the published-in-manuscript marginal counts. This is a bounded unresolved evidence question, not another corpus expansion.

Search expressions: "Lee The Impact of Generative AI on Critical Thinking 936 957 11 CHI 2025 correction 3713778"; "10.1145/3706598.3713778 full text 936 957 excluded examples Lee Microsoft published version". Direct ACM landing and PDF routes inaccessible; institutional metadata and 23-page author-hosted PDF accessible. DOI [10.1145/3706598.3713778](https://doi.org/10.1145/3706598.3713778); [institutional metadata](https://www.microsoft.com/en-us/research/publication/the-impact-of-generative-ai-on-critical-thinking-self-reported-reductions-in-cognitive-effort-and-confidence-effects-from-a-survey-of-knowledge-workers/); [author PDF](https://www.microsoft.com/en-us/research/wp-content/uploads/2025/01/lee_2025_ai_critical_thinking_survey.pdf). Reviewed Sections 3.1.3, 3.3.1–3.3.2, Table 4 and Appendix survey question 3; visual check of PDF pages 6 and 10 (one-based). Same work P207, no identity/depth change. No participant records retrieved. The earlier 957-minus-two-11-versus-936 discrepancy remains unresolved; no correction established.

## What the marginal counts identify

Source conditions: retrospective survey of 319 workers, three examples per worker; 936 retained examples as reported. Ratings compare perceived effort with versus without GenAI; N/A is allowed when an activity is irrelevant. Model denominators can also differ for other exclusions. Table 4 contains synthesis S: 825 observations, 43 positive ratings; evaluation E: 764 observations, 120 positive ratings. Each positive rating pools +1 and +2. Available-case fractions 43/825 = 5.21% and 120/764 = 15.71% differ by approximately 10.50 percentage points. This is not a paired effect.

Assume each model observation corresponds to a distinct retained task example from the same reported universe of N=936. Let m be the count included in both columns. Inclusion-exclusion gives 653 <= m <= 764. Let s and e count positive ratings in the common subset. Without joint data, the margins imply:

- max(0, 43 - (825 - m)) <= s <= min(43,m).
- max(0, 120 - (764 - m)) <= e <= min(120,m).

For these m, 0 <= s <= 43, and m-644 <= e <= 120. Thus the common-subset difference (e-s)/m lies between (m-687)/m and 120/m. Across allowable m the sharp outer bounds are -34/653 = -5.21 percentage points and 120/653 = +18.38 percentage points (rounded).

Constructive feasibility at m=653: 172 synthesis-only and 111 evaluation-only examples, no examples outside both. Lower endpoint: assign 43 synthesis positives and 9 evaluation positives within both, remaining 111 evaluation positives to evaluation-only and zero synthesis positives to synthesis-only. Upper endpoint: assign zero synthesis positives and 120 evaluation positives within both, all 43 synthesis positives to synthesis-only, zero evaluation positives to evaluation-only. Other rating categories can fill remaining slots consistently with marginal counts. These are constructed possibilities, not actual observations. No distributional or random-missingness assumption is made. Bounds are conditional on the reported 936 universe, not a confidence interval, participant-level inference, or an estimate of actual elapsed time. N/A is not equivalent to a zero effort rating; do not impute it. Actual overlap and paired difference are unknown.

## Implication for PDC

Even the direction of the common-task binary contrast is not established by the two marginal proportions. This narrows the strength of the earlier descriptive interpretation without contradicting the source's own regression results or qualitative findings. For H1, predefine matched task identities, required review activities, applicability, incomplete observations, objective quality and measured review time; report device escalation and failures. Do not discard cases where an interface prevents a required review, and distinguish legitimately inapplicable steps from missing observations. Existing [review-surface gap](../research_gaps/2026-12-12-rq1-review-surface-and-delegation.md) already covers matched review requirements. No new gap, criterion, baseline, or hypothesis version introduced. No PDC experiment, independent reproduction, or novel method claimed.
