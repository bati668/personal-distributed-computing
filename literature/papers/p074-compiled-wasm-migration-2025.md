# P074: Live migration of compiled Wasm modules across the Compute Continuum

- Authors: E. Tinto, L. Marchiori, T. Vardanega
- Year: 2025
- Publication: Journal of Systems Architecture 168, 103532
- DOI: 10.1016/j.sysarc.2025.103532
- Evidence depth: `full_text_relevant_sections`
- Screened: 2026-12-04
- Independently reproduced: no
- Provenance: [review record, entry 2](../evidence/2026-12-04-portable-runtime-checkpoints.md)

Published article sections 3–6, Tables 5–6, Fig. 10 discussion inspected through indexed PDF text; screenshot failed. Bytecode instrumentation creates region-boundary checkpoints, either routinely or only on pending migration. PolyBenchC compiled to Wasm, ThinkPad E15 Ubuntu 22.04.01, fixed CPU affinity/frequency, real-time FIFO, 5–20 runs per computation. Routine checkpoints often more than double runtime; request-triggered mode adds negligible overhead when no migration occurs. Authors report under 30% overhead for 3mm and correlation in a migration emulation that changes CPU cores on the same host; actual network transfer and cross-host orchestration not measured. Entire linear memory restored; region granularity and component coordination remain open. Request-triggered checkpointing cannot alone preserve progress after unannounced loss.

## Sources

- [Source 1](https://doi.org/10.1016/j.sysarc.2025.103532)
- [Source 2](https://research.unipd.it/handle/11577/3558761)
- [Source 3](https://research.unipd.it/retrieve/3f09ee34-9cc7-4356-b4a9-ffc7694ad4a2/JSA%202025%20-%20Tinto.pdf)
