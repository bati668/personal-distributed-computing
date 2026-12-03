# P045: Autopilot: workload autoscaling at Google

- Authors: Krzysztof Rzadca, Pawel Findeisen, Jacek Swiderski, Przemyslaw Zych, Przemyslaw Broniek, Jarek Kusmierek, Pawel Nowak, Beata Strack, Piotr Witusowski, Steven Hand, John Wilkes
- Year: 2020
- Publication: EuroSys 2020
- DOI: [10.1145/3342195.3387524](https://doi.org/10.1145/3342195.3387524) (published_metadata_and_published_pdf)
- Evidence depth: `full_text_relevant_sections`
- Screened: 2026-12-03
- Independently reproduced: no
- Provenance: [review record, entry 2](../evidence/2026-12-03-dynamic-resource-acquisition.md)

Sections 4.1–4.3 analyze production job-days, primarily high-priority services active throughout a month; some special SLOs and custom recommenders are excluded. The paper compares manual soft/hard limits, sliding-window recommendations and ML. Mean relative slack is 46% with manual soft limits and 23% with ML recommendations. A separate before/after cohort of 500 migrated jobs has mean slack of 75% before and 20% in the subsequent month. Job samples differ in footprint, migration is not randomized, and slack is defined from requested limits and usage, not the bill or energy. Results do not establish interactive-session startup latency or mobile demand performance. Resource adjustment and uncertainty margins are established; a PDC comparison should not use only a static allocation strawman.

## Sources

- [Source 1](https://research.google/pubs/autopilot-workload-autoscaling-at-google-scale/)
- [Source 2](https://john.e-wilkes.com/papers/2020-EuroSys-Autopilot.pdf)
