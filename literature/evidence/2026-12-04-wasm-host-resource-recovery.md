# Wasm checkpointing and host-resource recovery — 2026-12-04

Milestone 1; starting commit `d5d6cf49255655044c04d84eca695b876b4c6510`. Search date: 2026-12-04. Bounded continuation of the portable runtime review. Queries: "Nomad WebAssembly migration distributed computing paper checkpoint host resources"; "WharF WebAssembly distributed computing live migration paper host resources"; '"WharF" WebAssembly migration paper'; '"Nomad" "Femtoclouds" WebAssembly Nurul Hoque pdf'; '"Bringing Together Cross-ISA" WebAssembly Wanco paper'; '"Transparent and Efficient Live Migration" Wharf publication SOSP OSDI EuroSys'. Web discovery followed by primary/institutional source inspection. Include a relevant identifiable peer-reviewed work with inspected methods; retain incomplete leads and preprint counterevidence separately. Not an exhaustive database search.

## 1. P076 — Wanco

- [Source 1](https://doi.org/10.1145/3759426.3760985)
- [Source 2](https://sigplan.github.io/OpenTOC/mplr25.html)
- [Source 3](https://shudo-lab.org/papers/)
- [Source 4](https://shudo.net/publications/202510-MPLR-2025-WASM/tamura-MPLR-2025-WASM.pdf)

Author-hosted draft sections 3–5, 7; visually checked PDF pages 1 and 8 (one-based). ACM DOI redirect inaccessible; institutional and conference metadata confirm identity. The authors use on-stack replacement to convert native execution into a portable Wasm snapshot while accommodating control-flow integrity. Table 3: i7-14700F, Ubuntu 24.04.2, 32 GB; ten runs per program, checkpoint at midpoint of previously measured runtime. Includes graph, small LLM, and algorithm benchmarks. C/R instrumentation increases runtime by 36% on average (vs same compiler without C/R); checkpoint times 0–80.5% lower than CRIU; snapshot size reduction factors 1.06–25.35. The triangle-counting benchmark crashed during restore and was excluded (§5). Section 5.2 states a restoration ratio whose direction appears inconsistent with examples; do not use that range without reconciliation. External network and filesystem state are unsupported (§7). The reported testbed is x86; do not infer measured cross-device or WAN migration performance from this comparison. No reproduction.

## Supplemental counterevidence — Wharf (not counted)

Yang et al., 2024, [arXiv:2410.15894v1](https://arxiv.org/html/2410.15894v1), DOI [10.48550/arXiv.2410.15894](https://doi.org/10.48550/arXiv.2410.15894). [DBLP](https://dblp.org/rec/journals/corr/abs-2410-15894.html) classifies as informal; peer-reviewed version not established. Sections 4 and 6 inspected in author HTML. MVVM rebuilds file handles/offsets and uses a gateway for network reconnection (FTP proof of concept). Logs distinguish replayable and non-replayable host operations. Section 6 reports M3 Max, Xeon Gold 5418Y and Epyc 7742 hosts, 18 benchmarks, usually ten trials, emulated 1 Gbps links. Against native edge execution the cyber-foraging examples report speedups of 1.41x (matrix multiplication) and 1.04x (SSSP), but 1.15x slowdown for OrbSLAM. A 4 GB working set compressed to roughly 900 MB required about nine seconds to migrate. Planned migration is not abrupt loss recovery; gateway availability, file contents and authority continuity remain dependencies. Do not interpret benchmark results as proof of generic external-effect exactly-once semantics. No publication count or reproduction.

## Deferred lead — Nomad (not counted)

Nurul-Hoque and Harras, IC2E 2021, [DOI 10.1109/IC2E52221.2021.00032](https://doi.org/10.1109/IC2E52221.2021.00032), [IEEE record](https://ieeexplore.ieee.org/document/9610311/), [OpenAIRE metadata](https://oamonitor.ireland.openaire.eu/rpo/rcsi/search/publication?pid=10.1109%2Fic2e52221.2021.00032). IEEE access requires browser verification; DOI retrieval failed. Author publication list confirms identity, but methods and numeric outcomes not inspected. Revisit via an accessible author manuscript. No count increment.

## Counting and interpretation

The starting index contained 75 distinct works, with no matches to these titles or DOIs. One new peer-reviewed work (P076) with relevant author manuscript sections; 76 total screened works, 58 publisher full-text and 18 author manuscripts. Wharf and Nomad are separate uncounted leads. No experiments, formal verification, independent reproduction, or hypothesis promotion.
