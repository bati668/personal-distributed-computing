# P220 — RTT proxy and interaction measurement

Date: 2026-12-16 JST. Milestone ID: 1 (open). Starting revision: `d228f5ba4d73da5f36f8f136f19cfeedf6c8c688`. Additional spending: JPY 0.

## Search and selection

Known-item recovery of the deferred lead in [P082–P084 evidence](2026-12-04-remote-interaction-measurement.md), not a new broad search. Queries: `"Protocol-agnostic method for monitoring interactivity time" TeCLA invalid samples timeouts screen changes Arellano 2021`; `"Evaluation of RTT as an estimation of interactivity time" Arellano 2023 pdf`. The unfragmented PDF URL failed, but extracted text from the #page=1 search result was accessible. Page images 4 and 5 (zero-based 3 and 4) failed to load. No publisher PDF or byte identity check. DOI, title, 2023 proceedings and accepted-version status verified against [institutional publication metadata](https://academica-e.unavarra.es/entities/publication/320a39f8-64c3-48ab-9afd-eb44231bb326/full). Compared DOI and normalized title to all 219 index entries: no matching work. Include provisionally because its field measurement addresses RQ1 observation validity; not a direct test of H1.

## 1. P220 — source method and results

[Accepted manuscript](https://academica-e.unavarra.es/bitstreams/094bb570-bb2b-4d91-ae7e-9c4a6afa3445/download#page=1), sections III–VI, Tables I–II; [DOI](https://doi.org/10.1109/ITNAC59571.2023.10368539).

- Observational monitoring at 11 offices of one organization, 47 users over six months, Citrix and RDP, Windows 7 Embedded thin clients. TeCLA passive screen-change measurements, RTT sampled once per second; authors report checking absence of network congestion/loss. 424,998 interactions, not independent participant samples.
- Reported overall Pearson r=0.2947; within RTT bands below 120 ms, coefficients are close to zero (approximately -0.0494 to 0.0453); 120–200 ms band r=0.3486 and 200–361 ms band r=0.5043 (Table II). These are associations conditional on observed bands, not causal response slopes. Range restriction can attenuate correlation. No new computation on raw data.
- The paper maps latency to MOS with ITU-T G.1030, rather than collecting direct satisfaction ratings. It reports pairwise Z-tests over six interactivity bands; the text mixes 0.01 and 0.05 cutoffs. Six of 15 printed p-values are below 0.05; multiplicity, within-user dependence and temporal correlation need attention. Nonrejection of equal means does not establish independence. Raw data, sampling/alignment detail and uncertainty accounting were not independently verified.
- P082's [published method](https://link.springer.com/article/10.1007/s11042-021-10708-3), sections 3.3–3.4, cancels measurements on mouse movement, groups some inputs, and flags unstable displays. It is not established that the field study used exactly the same cancellation/filter settings. Report missing events and exclusions if available; do not assume its reported sample count covers every attempted interaction.

## Interpretation for RQ1

RTT is an exposure, not an interchangeable outcome with screen response, useful output or completed work. A candidate future protocol may vary imposed network conditions independently, record attempted actions including failures, measure input-to-useful-response and quality-checked task completion, and preserve participant/workload/session clustering. Compare matched asynchronous non-AI and optimized interactive workflows where applicable; do not treat a low within-band correlation as evidence that AI solves latency. This refines the existing [interaction observation gap](../research_gaps/2026-12-04-interaction-observation-gaps.md); no duplicate gap file, new threshold, comparator adoption, experimental cell or novelty claim. No PDC experiment or reproduction.
