# AR productivity and PC-substitution denominator

Date: 2026-12-09 JST. Milestone ID: 1 (open). Starting commit: `4236abf26422ab282605cd4d8065da4fec728e11`. Targeted reinspection of P035 and P037, no new work identity, no experiment. This supplements the earlier [endpoint review](2026-12-03-endpoints-and-xr.md) and [monitor review](2026-12-03-spatial-performance-and-energy.md), rather than replacing them.

## Retrieval and selection

Known-item search: "Cheng Carden Cho AR productivity in the wild 2025 3592962 author paper final pdf"; "site:ycheng14799.github.io/files/publications/cheng2025arinthewild.pdf sessions computers physical". Also opened the indexed Frontiers article and arXiv HTML. Inclusion: same DOI and authors as existing P035/P037; relevant methodology and limitations. No new literature identity or new systematic search denominator.

P035, DOI [10.1109/TVCG.2025.3592962](https://doi.org/10.1109/TVCG.2025.3592962). Newly accessible final-publication text via indexed author-hosted [p. 9195](https://ycheng14799.github.io/files/publications/cheng2025arinthewild.pdf#page=1), [p. 9199](https://ycheng14799.github.io/files/publications/cheng2025arinthewild.pdf#page=5), [p. 9205](https://ycheng14799.github.io/files/publications/cheng2025arinthewild.pdf#page=11), [p. 9209](https://ycheng14799.github.io/files/publications/cheng2025arinthewild.pdf#page=15). Publication July 25, 2025; October issue. Text confirms the preprint's primary session counts; direct PDF retrieval without page fragment and page screenshots failed. Therefore this is relevant published text inspection, not verified visual layout or complete final-PDF audit. Keep index depth label unchanged conservatively; no new paper count. [arXiv v1 HTML](https://arxiv.org/html/2502.14241v1) sections 2, 3.6, 5 and appendix A3 provide the earlier full-text context. [Lab page](https://augmented-perception.org/publications/2025-ar_in_the_wild.html) also identifies hardware sponsorship.

## P035: distinguish usage, dependence, and substitution

Fourteen university knowledge workers used a Spacetop EA with optical glasses attached to a computing/keyboard base. Sessions lasted at least 40 minutes over two working weeks; 143 sessions and 103 hours reported in the abstract. Final text dates data collection March 19–August 29, 2024, with compensation tied to sessions/interview. The participant-selected task set and the diary instrument did not enumerate all required work during a PC-free day. The final publication confirms the following counts:

| Observation | Reported count | Descriptive fraction |
| --- | ---: | ---: |
| Session with another physical display | 98/143 | 68.5% |
| Session with phone use | 83/143 | 58.0% |
| Session with conventional computer use | 28/143 | 19.6% |
| Participants reporting conventional computer use in sessions | 9/14 | 64.3% |
| Session without reported conventional computer use (arithmetic complement) | 115/143 | 80.4% |

Device categories overlap; these are not independent Bernoulli observations (repeated sessions within people). The complement is neither a successful PC-free task rate nor an estimate of ownership substitution. A concurrent device might be optional, or necessary; a session without its reported use might omit a required unsupported task. Five participants relied on physical laptops to access unavailable apps or information, including code editors and 3D software. The final text explicitly describes manual input switching and lack of integrated cross-device interaction. The AR laptop itself contains a compute base; the study does not evaluate phone plus borrowed/remote compute. No causal comparison, failure-recovery test, or objective all-day completion denominator. No raw data reanalysis. Do not pool repeated sessions or derive a population CI from these summaries.

## P037: separate interface performance from ownership

[Published HTML](https://www.frontiersin.org/journals/virtual-reality/articles/10.3389/frvir.2023.1215820/full), DOI 10.3389/frvir.2023.1215820. Earlier review documented the counterbalanced 27-person comparison with a common Windows host. Fresh inspection of sections 6–7 and statements confirms a noncommercial prototype and restricted raw data access due to consent; no request for raw data was sent. It measures virtual monitor usability rather than the availability of computing resources or recovery under disconnection. Neither its descriptive comparison nor P035 diary usage certifies PC-free task completion.

## Implication for bounded PDC evaluation

Candidate measurement distinction (not a criterion or adopted protocol): enumerate required tasks independently of a participant's choice of endpoint; record whether each is completed correctly, deferred, skipped, or completed on an otherwise excluded conventional PC. Distinguish optional complementary use from essential dependency, and record the needed owned/borrowed resources and preparation. Compare equivalent task sets with and without a dedicated PC; record unsupported tasks rather than silently excluding them. The three separate quantities are display substitution, compute dependency, and recoverable task completion. The existing vision already requires these distinctions; this is a source-grounded measurement refinement. H1–H3 remain unvalidated. No new candidate, experiment, independent reproduction, or major finding. No new threshold, scope, baseline, or acceptance policy.