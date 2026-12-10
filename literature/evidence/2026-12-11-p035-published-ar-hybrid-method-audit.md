# P035 — Published-version method audit: display substitution versus PC nonownership

Date: 2026-12-11 JST. Milestone ID: 1. Starting revision: `0679cd6a21d2e4809a297abb79c372183c870d68`. Additional spending: JPY 0. Existing work, not a new indexed paper.

## Search, identity and access

Targeted public query: "Cheng Carden Augmented Reality Productivity In-the-Wild diary study 2025 3592962 final pdf Spacetop". Include only the published counterpart of P035 for direct verification of its method and hybrid-use counts; exclude secondary summaries and duplicate versions. The [existing card](../papers/p035-ar-productivity-diary-2025.md) and [original review, entry 4](2026-12-03-endpoints-and-xr.md) previously relied on the preprint. Match by authors, DOI, journal volume/issue and pages. No new identity.

- Published identity: Cheng et al., IEEE TVCG 31(10), 9195–9212, DOI [10.1109/TVCG.2025.3592962](https://doi.org/10.1109/TVCG.2025.3592962); [PubMed](https://pubmed.ncbi.nlm.nih.gov/40711904/).
- [Author-hosted typeset journal PDF](https://ycheng14799.github.io/files/publications/cheng2025arinthewild.pdf#page=1): parsed text accessible with page fragment, matching journal pagination and DOI; direct non-fragment access and screenshots of PDF pages 1 and 11 failed. Relevant sections III, IV-F, VI-A and VII-C inspected as extracted text only, not verified pixel-by-pixel or byte-identical to publisher download.
- [Preprint v1](https://arxiv.org/html/2502.14241v1), sections 2.2–2.4 and 3.6, and [lab page](https://augmented-perception.org/publications/2025-ar_in_the_wild.html). No raw diary records collected.

## Correction and cross-version verification

The earlier review's "at least 40 minutes" is a method-description error. Published pp. 9199–9200 and preprint section 2.2 both specify at least 30 minutes per session, on ten of fourteen days, rather than a 40-minute minimum. The recorded mean is 42 minutes (SD 16). Fourteen participants submitted 143 diary entries. The published abstract and method report 103 cumulative hours; the conclusion says over 104 hours, an unresolved internal discrepancy. Use the methods value with its qualification; do not infer a corrected total. Participants were compensated, selected their own tasks and environments, and had no requirement to replace their existing computers. The test device had its own Snapdragon processor, keyboard and trackpad; it was not a phone-only or borrowed-compute architecture. The published report notes Sightful support, and the lab page reports hardware and funding.

Published section IV-F (p. 9205, Fig. 11 and adjacent text) confirms the previously extracted counts and explicitly describes manual switching of input between devices, not a technically integrated cross-device interaction.

| Observed coded category | Sessions / 143 | Participants / 14 | Descriptive session share |
|---|---:|---:|---:|
| Any additional physical display | 98 | 14 | 68.5% |
| Phone alongside AR laptop | 83 | 14 | 58.0% |
| Conventional computer alongside AR laptop | 28 | 9 | 19.6% |

Shares are arithmetic on source counts, not new empirical measurements. The categories overlap; at least 83+28-98=13 sessions contained both a phone and a computer, at most 28 (set bound only, not an observed joint count). Five participants relied on conventional computers for unavailable applications/information; examples include 3D software and code editing. Two cited display hardware limitations. These are distinct reasons that may overlap. Do not interpret 28/143 as a probability of PC dependence, or the complement as independently completed work. The study reports repeated, self-selected sessions and qualitative code frequencies rather than population prevalence. No task-level denominator for intended work, objective quality-controlled success, duration on each additional device, randomized comparison, or independent PDC recovery result is established here. No binomial confidence interval computed because session dependence and selection are unresolved.

## PDC interpretation (provisional, no promotion)

Separate three conditions in later study design: (1) AR display/input sufficiency, (2) application/runtime availability without a dedicated PC, (3) recoverable custody of task state on departure. An AR session can succeed at (1) yet still depend on a conventional computer for (2); even meeting both does not establish (3). A later PDC workload report should explicitly distinguish optional co-use from required fallback and identify which missing capability caused it. This is an observational accounting suggestion, not a new acceptance criterion, hypothesis or confirmed gap. Existing fixed-version RQ3 browser fixture is unchanged; this field study does not establish that AR hardware or cloud runtime should be included in that experiment.

No code, experimental execution, independent reproduction or new paper. The index and prior card retain their historical depth label pending visual verification of the typeset PDF; this append-only record corrects the earlier description without overwriting it.