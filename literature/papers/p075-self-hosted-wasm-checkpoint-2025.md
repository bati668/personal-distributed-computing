# P075: Self-Hosted WebAssembly Runtime for Runtime-Neutral Checkpoint/Restore in Edge-Cloud Continuum

- Authors: Yuki Nakata, Katsuya Matsubara
- Year: 2025
- Publication: ACM Mid4CC 2025, 19–24
- DOI: 10.1145/3774898.3778040
- Evidence depth: `preprint_full_text_relevant_sections_published_metadata`
- Screened: 2026-12-04
- Independently reproduced: no
- Provenance: [review record, entry 3](../evidence/2026-12-04-portable-runtime-checkpoints.md)

ACM publication dated 2025-12-14; later author manuscript arXiv:2611.27225 dated 2026-11-20 is the same work, not a new count. Official PDF retrieval failed; mirror of author manuscript pp. 5–6 inspected visually (Fig. 2, Table 2); final-version equivalence not checked. Chiwawa nests a Wasm interpreter in host Wasm runtime. Xeon Silver 4208, 32 GB, Ubuntu 22.04.4; SQLite benchmark with 100 entries, 16-byte keys and 100-byte values, direct Wasmtime 32 versus Chiwawa 13.64–426.95x runtime; peak memory about 77 versus 33 MB. Separate 1,000-entry checkpoint test: 1,076 KB Chiwawa versus 9,232 KB CRIU/Wasmtime (other CRIU runtimes differ). Wizard comparison is tracing mock, not real checkpoint/restore competitor. OS-dependent socket/file state not supported by checkpoint mechanism, and no equivalent external-resource recovery established. Smaller snapshot does not establish total cost advantage.

## Sources

- [Source 1](https://doi.org/10.1145/3774898.3778040)
- [Source 2](https://arxiv.org/abs/2611.27225)
- [Source 3](https://arxiv.cnoctave.top/pdf/2611.27225)
