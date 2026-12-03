# P049: SpotCheck: Designing a Derivative IaaS Cloud on the Spot Market

- Authors: Prateek Sharma, Stephen Lee, Tian Guo, David Irwin, Prashant Shenoy
- Year: 2015
- Publication: EuroSys 2015
- DOI: 10.1145/2741948.2741953
- Evidence depth: `full_text_relevant_sections`
- Screened: 2026-12-03
- Independently reproduced: no
- Provenance: [review record, entry 2](../evidence/2026-12-03-intercloud-recovery.md)

Sections 5–6 use nested VMs, backup servers and bounded migration with a 30 s bound under the historical EC2 warning model. Real EC2/local microbenchmarks use TPC-W and SPECjbb2005; historical April–October 2014 spot-price replay uses measured overhead and assumed 23 s downtime per migration. The stable single-pool case estimates $0.015 versus $0.07 per VM-hour and 99.9989% availability. Not a six-month continuous measurement or universal guarantee. Backup dependence, correlated revocations, historical pricing and warning assumptions limit transfer to PDC.

## Sources

- [Source 1](https://doi.org/10.1145/2741948.2741953)
- [Source 2](https://people.cs.pitt.edu/~stl86/papers/eurosys15.pdf)
