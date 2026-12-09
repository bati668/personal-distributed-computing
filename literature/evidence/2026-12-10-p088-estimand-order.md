# P088 — Outcome definitions, multiplicity and carryover
Date: 2026-12-10 JST. Milestone ID: 1 (open). Starting revision: `537e8d27b66d813c8c6f594feafcc24825ed62de`. Additional spending JPY 0. Follow-up to [P088 extraction](2026-12-04-speculation-and-interaction.md) and [P067 selection audit](2026-12-10-p067-latency-selection-sensitivity.md), not a new paper or a scientific finding.

## Source and bounded retrieval
Search on 2026-12-10: "Liu Heer effects interactive latency exploratory visual analysis 2014 500 ms experiment fixed time insights interactions". Inclusion: existing P088 only, no alternate version counted. [Institutional record](https://idl.uw.edu/papers/latency), [author-hosted paper](https://idl.cs.washington.edu/files/2014-Latency-InfoVis.pdf), DOI 10.1109/TVCG.2014.2346452, [PubMed](https://pubmed.ncbi.nlm.nih.gov/26356926/). Inspected PDF sections 3.2–3.4 and 5.2–5.3, pages 3 and 8 visually. No original data or R script retrieval or execution; no full-method reproduction.

## Distinguish intervention and outcomes
Sixteen analysts, two sessions each, two datasets and balanced order; each session capped at 30 minutes with voluntary stopping. The 500 ms addition affected selected UI actions; debounce could discard superseded events. This is not a WAN RTT intervention. Section 5 counts and time-normalizes coded utterances, without grading their quality. Authors report latency-by-order interactions for observation and generalization rates (likelihood-ratio chi-square 4.803 and 4.7204, one degree of freedom). The experiment therefore motivates reporting order and prior exposure, but does not establish carryover for asynchronous AI, or equivalent correct work completion.

## Exploratory arithmetic using published Figure 6
The 11 verbal-outcome p values, in figure order, are 0.01922, 0.2101, 0.06878, 0.002735, 0.6073, 0.003541, 0.003752, 0.3891, 0.4953, 0.8869, 0.4033. A hypothetical Holm adjustment restricted to this one family illustrates sensitivity to multiplicity; it does not prescribe an analysis for the source or PDC. Computed locally using JavaScript: sort ascending; at rank i (zero-based), compute min(1,(11-i)*p[i]); take cumulative maximum.

| Outcome | Reported p | Illustrative Holm adjusted p |
|---|---:|---:|
| Generalization | .002735 | .030085 |
| Generalization (multiple views) | .003541 | .035410 |
| Hypothesis | .003752 | .035410 |
| Observation | .01922 | .153760 |
| Observation (multiple views) | .06878 | .481460 |

Remaining six adjusted values equal 1. Four nominal p values below .05 become three in this illustrative family; the observation-rate contrast changes classification. This is summary arithmetic using rounded values, not a refit of the original model, an allegation of erroneous reporting, a correction across all outcomes of the paper, or an approved decision threshold. Outcomes are related; Holm does not require independence. The appropriate confirmatory family would have to be specified before analysis.

## Evidence-to-estimand crosswalk (provisional)
- H1: P088 supplies evidence about UI delay, exploration behavior and possible order effects; P067 supplies subjective response-onset evidence. Neither estimates the workflow-by-WAN-condition contrast in quality-equivalent end-to-end work. Candidate estimand: difference in latency penalties between workflows, with blocked time, correct completion, review/correction and all assigned attempts separately reported. For a later protocol, account for user-level clustering and prior exposure; do not treat clicks as independent humans or infer equivalence from failure to reject a null.
- H2: compare total time until equivalent useful continuation, not VM downtime or bytes alone. Include preparation, replay and failures. Report transfer and recovery endpoints separately; never redefine unfinished tasks as zero duration.
- H3: the public foundation reports abstract recoverable vs authoritative counts; neither is an application-level success measurement. Use the already proposed fixed-version document oracle, retain all attempts, and keep preparation/reconciliation and local resource costs visible. No new fixture or threshold selected.

These distinctions refine the existing [gap record](../research_gaps/2026-12-04-speculation-and-interaction-gaps.md); no new gap claim, protocol, baseline, hypothesis change or promotion. No candidate execution, PDC experiment, independent reproduction or holdout access. Index unchanged (175).