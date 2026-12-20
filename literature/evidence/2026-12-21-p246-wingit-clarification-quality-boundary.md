# P246 — WingIt: clarification timing and quality boundary

Date: 2026-12-21 JST. Milestone ID: 1 (open). Starting revision: `d2a51d971d7c7009b57c7b2930a049256b4db8ad`. Additional spending JPY 0. Literature inspection and arithmetic only.

## Search and identity

Targeted follow-up to [P245](2026-12-21-p245-soylent-quality-and-delivery-boundary.md), [P244](2026-12-21-p244-batchactive-non-ai-comparator.md) and the [review-surface gap](../research_gaps/2026-12-12-rq1-review-surface-and-delegation.md). Queries included "crowdsourcing asynchronous delegation requester review correction time measured EmailValet crowd assistant user study task completion human", "WingIt crowdsourcing synchronous asynchronous requester task clarification requester time DOI", "WingIt Manam Quinn 2018 results requester time accuracy synchronous asynchronous task instructions completion time", and "WingIt Manam Quinn github source code crowdsourcing". EmailValet and MyriadHub surfaced but were not fully screened or counted. No match to WingIt, title fragment or DOI suffix 13338 in the entire pinned 245-entry JSON index. No complete duplicate-content audit of historical evidence files.

The [AAAI proceedings PDF](https://ojs.aaai.org/index.php/HCOMP/article/download/13338/13186) was initially returned as PDF text; subsequent retrieval and page-image requests were blocked. Relevant method/results text and extracted Figure 3 values were available via [author copy](https://aq.gs/papers/wingit.pdf#page=7); page-image attempts there also failed. [DBLP proceedings metadata](https://dblp1.uni-trier.de/db/conf/hcomp/hcomp2018.html) confirms identity. DOI 10.1609/hcomp.v6i1.13338 appears in [secondary metadata](https://bishtref.com/articles/10.1609/hcomp.v6i1.13338) and [a later proceedings reference](https://ci.acm.org/2023/assets/wips_demos/HCOMP-23_paper_3159.pdf); DOI redirect was inaccessible. Access depth is relevant proceedings-format text, not verified page images or publisher-byte identity.

## Source-reported experiment (pp. 111–115)

The authors prepared 34 information-retrieval tasks with 65 deliberate ambiguities. Five randomly assigned treatments: immediate or deferred requester clarification, using questions or instruction edits, and no clarification. 304 distinct paid workers; the authors served as requesters; synchronous response promised within three minutes. Speculative answers could become shared instructions, and the system design allows intervening results to be discarded if the requester rejects the clarification.

Figure 3 extracted values (page image unavailable, percentages not raw observations):

| Treatment | Correct responses (%) |
|---|---:|
| Async Q&A | 41.18 |
| Async Edit | 40.20 |
| Sync Q&A | 62.75 |
| Sync Edit | 63.73 |
| No clarification | 39.22 |

Pooled worker completion medians: asynchronous 136 s, synchronous 173 s; source reports p < 0.05. Arithmetic reduction 37/173 = 21.39%. Matching interaction format, correctness differences favor sync by 21.57 and 23.53 percentage points respectively. These are descriptive comparisons of reported summaries, not new samples or equal-quality speedups. The paper reports no statistically significant difference between its asynchronous arms and no-clarification arm for accuracy. This does not establish equivalence. The reported pooled odds ratio of roughly 2.5 is not a risk ratio. No reconstructed counts, confidence intervals, or p-values; raw observations not inspected.

## PDC interpretation and remaining uncertainty

A wrong shared interpretation can invalidate multiple otherwise completed tasks. Worker time, requester active clarification/review time, time until corrected output reaches the endpoint, and the original task denominator need separate accounting. Record stale-specification outputs and rework on the original task, rather than treating retries as additional independent successes. A strong conventional workflow that delays only genuinely blocking clarification may explain a benefit without AI. This is a candidate measurement interpretation consistent with existing H1; no baseline/criteria or protocol change. The study does not provide a measured distribution of final requester review/correction duration, matched quality across modes, physical network RTT manipulation, AI inference, or carried-device limitations. Shared evolving instructions and repeat tasks also create potential dependence across responses; no cluster-aware reanalysis without raw data. Author-requester behavior and intentionally ambiguous factual search tasks limit generalization.

No original source repository, artifact revision, software/data license or runnable zero-cost reproduction identified in the bounded search. Historical experiment paid workers; none recruited or paid here. No code executed, adopted, or major result claimed. No new H3 prerequisite.
