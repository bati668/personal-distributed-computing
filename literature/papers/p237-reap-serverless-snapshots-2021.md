# P237 — Benchmarking, Analysis, and Optimization of Serverless Function Snapshots

Ustiugov, Petrov, Kogias, Bugnion and Grot. ASPLOS 2021, pp. 559–572. DOI [10.1145/3445814.3446714](https://doi.org/10.1145/3445814.3446714).

Sources: [conference-format PDF](https://ustiugov.github.io/assets/files/REAP_ASPLOS21.pdf), [institutional publication metadata](https://www.research.ed.ac.uk/en/publications/benchmarking-analysis-and-optimization-of-serverless-function-sna/), [DBLP](https://dblp.org/rec/conf/asplos/Ustiugov0KBG21.html). Screened 2026-12-19; provisional include for RQ2 and shared-resource recovery cost.

REAP exploits recurring memory-page access patterns to accelerate restoration from initialized microVM snapshots. Local SSD, selected serverless functions, and repeated invocation are important conditions. Not evidence for arbitrary mutable task continuation or cross-host recovery. [Method and limitations](../evidence/2026-12-19-p237-reap-restore-locality.md). No implementation adopted or reproduced.
