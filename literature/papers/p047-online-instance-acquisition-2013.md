# P047: To Reserve or Not to Reserve: Optimal Online Multi-Instance Acquisition in IaaS Clouds

- Authors: Wei Wang, Baochun Li, Ben Liang
- Year: 2013
- Publication: ICAC 2013
- DOI: Not located in publisher record; use canonical USENIX work URL (not_found_in_publisher_record)
- Evidence depth: `full_text_relevant_sections`
- Screened: 2026-12-03
- Independently reproduced: no
- Provenance: [review record, entry 4](../evidence/2026-12-03-dynamic-resource-acquisition.md)

Competitive analysis of online reservation plus on-demand acquisition under fixed reservation periods, homogeneous instances and hourly demand. Section VII reconstructs demand curves from 29 days of May 2011 Google traces (933 users, over 11,000 machines). Under its model the paper proves deterministic competitive ratio 2-alpha and randomized ratio e/(e-1+alpha), where alpha is the reservation discount fraction; these are worst-case bounds against a future-knowing offline optimum, not measured personal savings. Google internal workloads proxy IaaS demand; historical tariff assumptions, homogeneous capacity and acquisition-only cost omit latency, migration, security and user-owned hardware. Proof not independently checked. Online procurement without exact future demand is established prior art; reserve/rent decisions alone are not a novel PDC contribution.

## Sources

- [Source 1](https://www.usenix.org/conference/icac13/technical-sessions/presentation/wang_wei)
- [Source 2](https://files.usenix.org/s3fs-public/cdn/icac13_wang.pdf)
