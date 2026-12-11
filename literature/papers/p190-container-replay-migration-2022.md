# P190 — Implementation of the Zero-Downtime Service Migration System for Mobile Edge Computing Based on Containerization

- Taewoon Kim, Journal of Korean Institute of Communications and Information Sciences 47(4), pp. 690–699, April 2022.
- DOI: [10.7840/kics.2022.47.4.690](https://doi.org/10.7840/kics.2022.47.4.690).
- Sources: [publisher PDF](https://journal.kics.or.kr/digital-library/manuscript/file/37695/NODE11056617.pdf#page=1), [publisher record](https://engjournal.kics.or.kr/digital-library/37695), [KCI metadata](https://www.kci.go.kr/kciportal/ci/sereArticleSearch/ciSereArtiView.kci?artiId=ART002831746).
- Accessed 2026-12-11. Published text of relevant sections III–V inspected; page-image retrieval failed. RQ2/RQ3; distinct work.
- Method: full versus differential container transfer with checkpoint/restore and buffered request replay; source remains available during transition.
- Result: author reports 124.90 versus 6.91 seconds mean migration and 958 versus 49 MB stated migration payload. Destination image availability and old-host continuity are essential conditions.
- Limits: one emulated handoff, low-rate synthetic requests, no verified raw data, license, independent reproduction, or externally observable effect-correctness measurement.
- [Source audit](../evidence/2026-12-11-p190-cache-and-replay-boundary.md).
