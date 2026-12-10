# P178 — Sustainable data analysis with Snakemake

- Authors: Felix Mölder et al.
- Venue: F1000Research 10:33. First published 2021-01-18; version 3 dated 2025-09-23.
- DOI: [10.12688/f1000research.29032.3](https://doi.org/10.12688/f1000research.29032.3); versions counted once.
- Primary full text: https://pmc.ncbi.nlm.nih.gov/articles/PMC8114187/
- Access: 2026-12-10; relevant HTML sections 2.5.2, 3.5, software/data availability, open review. Two approved reviewers shown for v3.
- Relevance: RQ2; dependency-aware reuse of completed file-producing jobs, a competing explanation for savings from task-granularity state transfer.
- Method: recursive SHA-256 execution-description keys over declared code, parameters, inputs, environment and predecessor jobs; deterministic output and declared dependencies required.
- Original evaluation: v3 graph construction benchmark on artificially expanded country dataset, one i7-1370P core, 32 GB RAM, WD PC SN740 SSD; 11 jobs at 0.5 s/90 MB, 90,000 at 37 s/1.1 GB. Not migration/recovery or cache-hit timing; uncertainty not established.
- Limits: artifact custody after host departure, private-data cache security, nondeterministic external effects and mobile workload cost not demonstrated by these sections. No PDC reproduction.
- Evidence: [dependency-validated replay](../evidence/2026-12-10-rq2-dependency-validated-replay.md).
