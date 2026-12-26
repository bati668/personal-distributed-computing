# P303 — packet-burst contrasts and statistical reporting boundary

Date: 2026-12-27 JST. Milestone ID: 1 (open). Starting revision: `eae4c01754247d1727f14ece637c07da069efc66`. Additional spending: JPY 0. Literature verification and summary arithmetic only.

## 1. Source and inclusion

Nicholas Milef, Adam Ryason, Di Qi, Samuel O. Alfred, Cullen D. Jackson, Suvranu De. Disruptions to shared mental models from poor quality of service in collaborative virtual environments. Scientific Reports 11, 23556 (2021), 7 December 2021. DOI [10.1038/s41598-021-02567-7](https://doi.org/10.1038/s41598-021-02567-7).

Known-item follow-up queries: "Milef disruptions shared mental models"; "Disruptions to shared mental models" "12.3" Milef; title + pdf/repository; title + correction/erratum; "quality of service for collaborative virtual reality" data set Milef OSF. Retrieved [publisher PDF text](https://www.nature.com/articles/s41598-021-02567-7.pdf#page=7) and [PMC PDF text](https://pmc.ncbi.nlm.nih.gov/articles/PMC8651719/pdf/#page=7) using page-fragment URLs. Relevant sections include Table 1, Methods, Results, Discussion, Data availability and ref. 48. [PubMed](https://pubmed.ncbi.nlm.nih.gov/34876607/) verifies metadata. Direct non-fragment PDF access and page screenshots for publisher pages 7, 8, 11 failed; PMC page screenshots 6 and 7 returned a browser challenge. No claim of visual verification. The prior [screening](2026-12-27-m1-network-bursts-and-collaborative-outcome-screen.md) is preserved. Exact index search by title/DOI/author at starting revision found no corresponding work; related evidence/memory directory names checked. Semantic/exhaustive corpus review not performed. Register one screened work, not two PDF copies or the dataset. Uniform verified-relevant count remains unknown.

## Methods and limits

20 participants in rotating three-person VR tasks, five network presets, local simulation on Windows PCs with RTX 2070/i7-6850k and HTC Vive, wired LAN, UDP state updates at 30 Hz and software-imposed link conditions. Added one-way delay 0/500/1000 ms; at 500 ms the two burst presets coalesce packets for 15 ms with 25% trigger chance and 30 ms with 50% trigger chance. See Table 1. Duration and probability change together. The server times completion of all nine targets; receiver-side dropped-object count is a narrower error outcome. The authors report a mean trial duration of 59.77 s (SD 7.57 s); no separate direct measurement of correction time. Repeated individual and team observations may be dependent; the exact aggregation/analysis unit is not established from summary statistics alone. This design does not establish a latency-by-burst interaction, AI-workflow productivity or general device nonownership.

## Newly verified contrasts and arithmetic

Publication text Results: the mild burst comparison against 500 ms baseline was not statistically significant for completion time (p=.145), although the error contrast was reported significant. Strong-burst vs baseline completion-time contrast was significant; overall burst and fixed-delay time tests were significant. Thus do not treat every detectable error change as a demonstrated change in completion time. Abstract/conclusion use narrower language about performance than the team completion-time result; preserve both rather than treating a non-significant error test as equivalence.

Local command: Python with scipy.stats.f.sf(F,df1,df2), and df1*F/(df1*F+df2) for the conventional partial eta-squared implied by the stated F statistic. Computed directly from printed rounded values:

| Contrast/statistic | Printed p | Recomputed upper-tail p | Printed eta-squared | Implied partial eta-squared |
|---|---:|---:|---:|---:|
| fixed-delay errors F(2,38)=0.23 | .796 | .79563159 | .02 | .01196048 |
| burst errors F(2,38)=18.496 | <.0005 | .00000245813 | .90 | .49327928 |
| baseline vs mild burst F(1,19)=9.7 | .006 | .00570778 | .83 | .33797909 |
| mild vs strong burst F(1,19)=12.3 | <.0005 | .00235687 | .88 | .39297125 |
| role contrast F(1,19)=4.77 | .042 | .04170037 | .55 | .20067312 |
| role contrast F(1,19)=4.53 | .047 | .04661220 | .52 | .19252019 |

The earlier flagged p-value mismatch now appears in the retrieved publication text, not just an indexed extract. Its nominal significance at 5% is unchanged; no revised author result or misconduct inference. The paper prints eta-squared rather than explicitly partial eta-squared in these passages. The calculated partial values are conditional on that definition; they are NOT corrected estimates of an unspecified effect-size statistic. Do not use printed effect sizes for PDC power planning before definitions and source data are checked. No correction located in this limited search, not proof of absence. Raw data are cited in ref. 48 at OSF project pmr4t; project URL and public API metadata could not be opened in this run. No data files inspected, no participant-level analysis, no dataset redistribution.

## PDC implication

For RQ1, separate task errors, correction effort and completion time. A mild interruption may increase errors without a detected completion-time change; a non-significant contrast does not establish equivalence. Network topology and end-user exposure differ even under a nominally identical preset. Stronger tests would preserve task semantics, review burden and dependence structure, and record the actual latency/stall trace, not just assigned delay. These are interpretations of the unchanged H1 proposal, not new evaluation gates, an adopted baseline or a novelty finding. No implementation or empirical PDC experiment.
