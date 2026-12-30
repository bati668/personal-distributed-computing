# P337 evidence — mean delay versus small latency variation

Accessed 2026-12-31 JST. Starting revision: e46536d170cab8b974f1673f0efe4916dbd1ac61. Milestone 1. Spending JPY 0.

Queries: `CHI 2026 small latency variations`; `"Effects of Small Latency Variations" Schmid 2026 dataset OSF`. One distinct work selected following P336; title, publication DOI, and both university repository identifiers (78952, 80849) checked against the pinned index. Repository entries and versions are not separate works.

## Source and method
Effects of Small Latency Variations in 2D Target Selection Tasks, Andreas Schmid, Isabell Röhr, Martina Emmert, Niels Henze, Raphael Wimmer, CHI 2026, DOI 10.1145/3772318.3791712. University repository identifies the inspected [PDF](https://epub.uni-regensburg.de/78952/1/varying-latency-chi26.pdf) as an accepted manuscript; its [current publication entry](https://epub.uni-regensburg.de/80849/) identifies a published version, not separately reviewed. [Bibliographic record](https://hcirxiv.org/2026.chi.1405/). Relevant extracted text and rendered manuscript pages 4, 6, 10 inspected, including Fig. 1, Fig. 3 and Sections 4.1–4.3 and limitations.

32 participants, controlled lab study; two-dimensional static and moving target selection, four conditions crossing mean added input delay (50/150 ms) with variation (0 or ±50 ms). Uniform per-mouse-event random delays for high variation; values are added to apparatus latency, not WAN RTT. Static target diameters 80/160 px, distances 400/600/800 px; moving targets additionally vary direction and speed (200/400 px/s). Authors used repeated-measures ANOVA or aligned-rank-transform ANOVA as appropriate.

## Source-reported results
- Static selection: marginal mean task time 0.66 vs 0.93 s at 50 vs 150 ms mean added delay; variation contrast 0.77 vs 0.81 s (p=.003). No significant base-by-variation interaction.
- Moving selection: mean task time 0.69 vs 0.98 s at low/high mean delay. Variation main effect p=.119; moving-target error rates 13.07% vs 23.41% for low/high mean delay (p<.001); variation effect p=.112.
- Static trajectory distance ratio 1.23 vs 1.26 under constant/varying added delay (p<.001). Neither task establishes equivalence for nonsignificant outcomes.

These marginal means are not individual condition cell means. No raw data reanalysis, reproduction or PDC measurement.

## Limits and unresolved gap
Short laboratory tasks; largely student sample; fixed static-then-moving task order within latency condition; no long delay bursts or disconnects, actual WAN transport, AR interaction, AI delegation or knowledge-work output quality. Random event-level delay is not a model of temporally correlated WAN queues or handoff outages. The comparison suggests separating mean delay, variation distribution and burst structure when interpreting RQ1. A jitter-only advantage may be small for some interactive tasks, a competing explanation against overstating an asynchronous AI advantage. A fair comparison still needs equivalent output quality, correction/review and user-blocked time. No new criterion, baseline, threshold, hypothesis version or novelty claim adopted.

[Paper record](../papers/p337-schmid-small-latency-variations-2026.md).
