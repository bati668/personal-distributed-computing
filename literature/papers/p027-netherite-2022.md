# P027: Netherite: Efficient Execution of Serverless Workflows

- Authors: Sebastian Burckhardt, Badrish Chandramouli, Chris Gillum, David Justo, Konstantinos Kallas, Connor McMahon, Christopher S. Meiklejohn, Xiangfeng Zhu
- Year: 2022
- Publication: PVLDB 15(8), pp. 1591–1604
- DOI: [10.14778/3529337.3529344](https://doi.org/10.14778/3529337.3529344)
- Evidence depth: `full_text_relevant_sections`
- Screened: 2026-12-03
- Independently reproduced: no
- Provenance: [review record, entry 3](../evidence/2026-12-03-durable-execution.md)

Partitioned workflow persistence, batched commit and recovery logs provide internal state guarantees, not exactly-once external calls. Cloud throughput results do not measure phone or WAN-disconnected recovery.

## Primary sources

- [Source 1](https://www.vldb.org/pvldb/vol15/p1591-burckhardt.pdf)
- [Source 2](https://doi.org/10.14778/3529337.3529344)
- [Source 3](https://github.com/microsoft/durabletask-netherite/tree/vldb-oct-2021)
