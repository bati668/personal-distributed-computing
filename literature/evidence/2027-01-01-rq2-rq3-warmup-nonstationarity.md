# RQ2/RQ3 — Readiness is not necessarily steady performance

Date: 2027-01-01 JST. Milestone ID: 1 (open). Starting revision: 5e316e15f14fa31cf6007d1ef73af88b32b56395. Additional spending JPY 0.

## Search and disposition

Targeted query: "benchmark warmup steady state software performance". Inspected publisher HTML, sections 3–5 and 7 (relevant full-text sections), and publication metadata, accessed 2027-01-01. Traini, Cortellessa, Di Pompeo and Tucci, *Towards effective assessment of steady state performance in Java software: are we there yet?*, Empirical Software Engineering 28, article 13 (2023; online 2022-11-28). DOI [10.1007/s10664-022-10247-x](https://doi.org/10.1007/s10664-022-10247-x); [publisher](https://link.springer.com/article/10.1007/s10664-022-10247-x). Screening disposition: auxiliary measurement-method source, not added to the PDC paper index because it measures Java microbenchmarks rather than distributed task continuity. DOI/title absent from pinned index; evidence/memory filename scan and latest [energy accounting review](2027-01-01-rq3-energy-setup-and-measurement-window.md) indicate a distinct question. No exhaustive semantic deduplication or systematic retrieval denominator. No separate preprint counted.

## Source results and limits

Sections 4.1–4.3: 586 successful JMH benchmarks sampled from 30 open-source systems (14 of 600 failed); ten fresh JVM processes per benchmark, 3000 measurement iterations of 100 ms each, no discarded initial warmup. Linux bare-metal Xeon server; JVM 8/11. Changepoint detection estimates stable terminal segments. Section 5.1: 89.1% of individual processes reached the study's defined steady state; 43.5% of benchmarks had mixed outcomes across repetitions. Section 7: finite measurement horizon, controlled single server, execution-time rather than event-based stability, and post-hoc reconstruction of configurations limit transferability. No raw-data reanalysis or artifact/license audit performed. The source's stability thresholds are not PDC acceptance thresholds.

## Implication for PDC

Separate logical readiness (assets, version, credentials, executable task) from empirical performance stability. A preloaded phone can still experience compilation or thermal transients; remote resource reuse can change cache/queue state. These are possible mechanisms, not findings from this Java study about phones. A fixed number of warmup tasks does not prove that both arms have comparable performance states.

For future performance comparisons, retain full chronological observations from task arrival through useful continuation, including early slowdowns and failures. Where relevant distinguish fresh and reused session strata under the same task semantics and disclose how they were initialized. Do not discard entire sessions merely because a detector finds no steady period: this conditions on an outcome of the execution policy. For example, if only one arm reliably stabilizes, comparing only stabilized runs estimates a conditional subset, not performance across all arrivals. Repeated observations within a session may be dependent; the inferential unit should match the actual allocation and session structure, not the number of loop iterations. A fixed session horizon and explicit non-completion outcomes can avoid relying on a steady-state assumption. No numerical rule or estimator is adopted here.

Falsifiable concern: a steady-only comparison may differ materially from a full-session comparison under declared arrival and reuse conditions. If both estimates agree with meaningful precision under the relevant conditions, the concern is weakened in that setting. The paper does not establish any PDC-specific effect or novelty.

This is optional measurement guidance for future H2/H3 performance work, not an added prerequisite for the [minimal fixed-version H3 fixture](2026-12-10-rq3-minimal-fixed-version-handoff.md). No code, experiment, proof, comparator adoption, hypothesis change, or promotion.
