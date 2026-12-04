# Portable runtime checkpoints — 2026-12-04

Milestone ID: 1. Starting revision: 9a11a181b620e11b856713bd67c0bd04e5a7936e. Search date: 2026-12-04. Queries: "HEXO heterogeneous ISA unikernel migration paper evaluation DOI"; "WebAssembly checkpoint restore migration edge computing paper Wasm runtime migration evaluation"; "WebAssembly migration checkpoint restore execution state systems paper portable runtime migration"; "HEXO Olivier Mehrab embedded systems offloading 2024 pdf Netswap evaluation". Targeted web and primary-source search, not exhaustive systematic database coverage. Include distinct relevant published research with inspectable method sections; exclude preliminary HEXO 2019 and the later arXiv version of Mid4CC 2025 as additional works. Deduplication against current index by title, DOI and known version identity. No artifacts executed.

## 1. P073 — HEXO: Offloading Long-Running Compute- and Memory-Intensive Workloads on Low-Cost, Low-Power Embedded Systems

Accepted manuscript pp. 10 and 14, Table III and Figs. 15–16 inspected visually. HermitCore/Uhyve use native x86-64 and Arm64 binaries and guest/hypervisor cooperation at migration points. Consolidation compares one Xeon E5-2637v3 with the same server plus one or three LePotato boards (2 GB RAM, 100 Mb/s Ethernet), three active cores per machine, four deterministic queues, one one-hour run per queue. With three boards, EP-only throughput +67% and estimated jobs/kJ +56%, but CG-only throughput +13%; mixed five-workload queue +30% throughput and +22% jobs/kJ. Energy estimated from measured power with three active cores, not integrated per-job energy. Extra hardware confounds software-only comparisons; no socket migration, and post-copy/Netswap retain remote-memory dependency. Netswap experiments use different Raspberry Pi 4 boards with 1 Gb/s Ethernet. Not a disconnected phone recovery experiment. HPDC 2019 preliminary version excluded from separate count.

Sources: https://doi.org/10.1109/TCC.2024.3482178 ; https://research.manchester.ac.uk/en/publications/hexo-offloading-long-running-compute-and-memory-intensive-workloa/ ; https://www.pure.ed.ac.uk/ws/portalfiles/portal/482122876/OlivierEtalIEEETCC2024HEXOOffloadingLong-running.pdf.

## 2. P074 — Live migration of compiled Wasm modules across the Compute Continuum

Published article sections 3–6, Tables 5–6, Fig. 10 discussion inspected through indexed PDF text; screenshot failed. Bytecode instrumentation creates region-boundary checkpoints, either routinely or only on pending migration. PolyBenchC compiled to Wasm, ThinkPad E15 Ubuntu 22.04.01, fixed CPU affinity/frequency, real-time FIFO, 5–20 runs per computation. Routine checkpoints often more than double runtime; request-triggered mode adds negligible overhead when no migration occurs. Authors report under 30% overhead for 3mm and correlation in a migration emulation that changes CPU cores on the same host; actual network transfer and cross-host orchestration not measured. Entire linear memory restored; region granularity and component coordination remain open. Request-triggered checkpointing cannot alone preserve progress after unannounced loss.

Sources: https://doi.org/10.1016/j.sysarc.2025.103532 ; https://research.unipd.it/handle/11577/3558761 ; https://research.unipd.it/retrieve/3f09ee34-9cc7-4356-b4a9-ffc7694ad4a2/JSA%202025%20-%20Tinto.pdf.

## 3. P075 — Self-Hosted WebAssembly Runtime for Runtime-Neutral Checkpoint/Restore in Edge-Cloud Continuum

ACM publication dated 2025-12-14; later author manuscript arXiv:2611.27225 dated 2026-11-20 is the same work, not a new count. Official PDF retrieval failed; mirror of author manuscript pp. 5–6 inspected visually (Fig. 2, Table 2); final-version equivalence not checked. Chiwawa nests a Wasm interpreter in host Wasm runtime. Xeon Silver 4208, 32 GB, Ubuntu 22.04.4; SQLite benchmark with 100 entries, 16-byte keys and 100-byte values, direct Wasmtime 32 versus Chiwawa 13.64–426.95x runtime; peak memory about 77 versus 33 MB. Separate 1,000-entry checkpoint test: 1,076 KB Chiwawa versus 9,232 KB CRIU/Wasmtime (other CRIU runtimes differ). Wizard comparison is tracing mock, not real checkpoint/restore competitor. OS-dependent socket/file state not supported by checkpoint mechanism, and no equivalent external-resource recovery established. Smaller snapshot does not establish total cost advantage.

Sources: https://doi.org/10.1145/3774898.3778040 ; https://arxiv.org/abs/2611.27225 ; https://arxiv.cnoctave.top/pdf/2611.27225.

## Interpretation

Portable execution state is established prior art. The evidence reveals different costs of planned migration, checkpoint preparation and continuous execution, and incomplete external-resource recovery. See [gap record](../research_gaps/2026-12-04-portable-runtime-checkpoint-gaps.md). Three newly screened works; 75 cumulative; not a scientific milestone completion or independent reproduction.
