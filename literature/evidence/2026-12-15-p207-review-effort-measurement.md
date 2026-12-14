# P207 — perceived review effort is not measured review time

Date: 2026-12-15 JST. Milestone ID: 1 (open). Starting revision: `3964f92eb68cd4aa34217c11e9031824ac82cd0d`. Additional spending JPY 0. Targeted literature screening, not new experiment.

## Search and identity

Search expressions: "CHI 2025 The Impact of Generative AI on Critical Thinking self reported cognitive effort confidence knowledge workers Microsoft paper 319 verification"; "CHI empirical experiment AI assistant knowledge workers verification effort review cognitive offloading task productivity asynchronous human AI"; DOI lookup "10.1145/3706598.3713778 ACM CHI dblp". Accessed institutional record and author-hosted PDF; ACM landing page could not be retrieved. Read PDF Sections 3.1–3.3, 4.1, 5.2, 6.1 and 6.3, and inspected page images 5, 10, 14 (one-based). Conservative manuscript-plus-publication-metadata label; no byte-identical publisher verification. Institutional metadata and PDF agree on work DOI; PDF page count differs from metadata pagination, not a separate work. No title/DOI match in the pinned 206-work index. Provisional include because human review is an explicit H1 competing cost. No claim of exhaustive retrieval or independent relevance review.

Sources: [DOI](https://doi.org/10.1145/3706598.3713778), [Microsoft Research publication](https://www.microsoft.com/en-us/research/publication/the-impact-of-generative-ai-on-critical-thinking-self-reported-reductions-in-cognitive-effort-and-confidence-effects-from-a-survey-of-knowledge-workers/), [PDF](https://www.microsoft.com/en-us/research/wp-content/uploads/2025/01/lee_2025_ai_critical_thinking_survey.pdf).

## Source-reported method and bounded extraction

Prolific survey: 333 responses, 319 retained workers who used GenAI at work at least weekly; English survey. Three recalled examples per participant, with task-category order randomized, not treatment assignment. Reported 936 retained examples. Self-assessed cognitive activity effort coded -2 through +2, with N/A possible. Participant random intercepts account for repeated examples in authors' logistic/linear regressions. No measured task durations, controlled network conditions, or independently assessed output quality. Section 6.3 discusses self-report conflation, confidence calibration and sampling limitations.

Table 4, descriptive arithmetic on its own denominators:

| Activity | Lower effort (-2,-1) | Same (0) | Higher (+1,+2) | N |
|---|---:|---:|---:|---:|
| Synthesis | 626 | 156 | 43 | 825 |
| Evaluation | 423 | 221 | 120 | 764 |

Higher-effort fractions: 43/825 = 5.21%; 120/764 = 15.71%. These are example-level rating distributions with different available-case denominators, not worker proportions, paired differences, causal estimates, time ratios or statistically tested contrasts. Section 3.3.1 reports 957 raw examples, two exclusions of 11 each, then 936 retained; subtraction would yield 935 if disjoint. Overlap or reporting discrepancy not resolved; use Table 4's internally summing denominators, not a reconstructed corpus count. No participant data acquired and no regression independently fitted.

## PDC implication and competing explanation

Existing [review-surface gap](../research_gaps/2026-12-12-rq1-review-surface-and-delegation.md) and [P107](../papers/p107-confirmation-scheduling-2026.md) already address review and scheduling; [P067](../papers/p067-human-llm-latency-2026.md) addresses response latency rather than WAN RTT. P207 supplies survey evidence that perceived ease in producing an artifact is not a valid proxy for ease of checking it. Candidate comparison should record actual review/correction duration, quality-checked outputs and confidence separately. For example, a hypothetical 10-minute reduction in production and 12-minute increase in nonoverlapping review would make a sequential task two minutes slower; this arithmetic is not empirical or a new threshold. A conventional remote desktop with equivalent AI and a richer review surface could outperform wearable-only review; existing tools may be sufficient. Disconfirmation of the broad H1 benefit requires a matched task/quality/latency protocol, not this survey. No new gap counted, no baseline or acceptance criteria modified, no promotion or experiment. 
