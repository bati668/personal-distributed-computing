# P043: Accountable Carbon Footprints and Energy Profiling For Serverless Functions

- Authors: Prateek Sharma, Alexander Fuerst
- Year: 2024
- Publication: SoCC 2024, pp. 522–541
- DOI: [10.1145/3698038.3698531](https://doi.org/10.1145/3698038.3698531) (publisher_metadata_and_published_pdf)
- Evidence depth: `full_text_relevant_sections`
- Screened: 2026-12-03
- Independently reproduced: no
- Provenance: [review record, entry 4](../evidence/2026-12-03-lifecycle-and-shared-energy.md)

Sections 5.1 and 7, Table 3: statistical energy attribution and marginal-energy validation on a Xeon server, i5 desktop and Jetson Orin AGX; more than 100 traces including marginal traces, >99% warm starts. For one four-function trace, full-disaggregation cosine similarity is 0.985/0.998/0.992 respectively; not a universal absolute-error guarantee. Carbon examples assume five-year lifespan and fixed 386 g CO2/kWh. Server-level boundary omits shared external networking/storage for workflows. Public traces are a reproduction lead, not yet obtained or run.

## Sources

- [Source 1](https://doi.org/10.1145/3698038.3698531)
- [Source 2](https://homes.luddy.indiana.edu/prateeks/papers/faasmeter-socc24.pdf)
