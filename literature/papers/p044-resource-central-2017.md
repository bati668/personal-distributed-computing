# P044: Resource Central: Understanding and Predicting Workloads for Improved Resource Management in Large Cloud Platforms

- Authors: Eli Cortez, Anand Bonde, Alexandre Muzio, Mark Russinovich, Marcus Fontoura, Ricardo Bianchini
- Year: 2017
- Publication: SOSP 2017
- DOI: [10.1145/3132747.3132772](https://doi.org/10.1145/3132747.3132772) (published_metadata_and_published_pdf)
- Evidence depth: `full_text_relevant_sections`
- Screened: 2026-12-03
- Independently reproduced: no
- Provenance: [review record, entry 1](../evidence/2026-12-03-dynamic-resource-acquisition.md)

Section 6.2 uses a month of trace-driven scheduling for 336,000 VM arrivals on 880 servers; CPU overcommit is restricted to non-production VMs, with 125% allocation and 100% predicted utilization limits in the default setting. The prediction-aware soft rule reports zero scheduling failures, compared with 0.25% for no overcommit. It still records 77 server readings above physical CPU capacity; naive overcommit yields six times as many. The modified scheduler was simulated, not deployed at the time; aggregated five-minute maxima are pessimistic proxies for contention. The workload and provider knowledge do not represent personal cross-provider demand. Predictive capacity admission already exists; do not claim it as PDC novelty.

## Sources

- [Source 1](https://doi.org/10.1145/3132747.3132772)
- [Source 2](https://www.microsoft.com/en-us/research/wp-content/uploads/2017/10/Resource-Central-SOSP17.pdf)
