# P324: Serverless in the Wild: Characterizing and Optimizing the Serverless Workload at a Large Cloud Provider

- Authors: Mohammad Shahrad, Rodrigo Fonseca, Íñigo Goiri, Gohar Chaudhry, Paul Batum, Jason Cooke, Eduardo Laureano, Colby Tresness, Mark Russinovich, Ricardo Bianchini.
- Venue: USENIX ATC 2020, pp. 205–218.
- DOI: unknown; not listed in official proceedings metadata.
- Evidence depth: full_text_relevant_sections (university-hosted proceedings-format PDF; relevant sections 2, 3.5–3.6, 5.1–5.2 and 6; rendered pages 9, 10, 12 zero-based inspected; official PDF direct access failed).
- Screened: 2026-12-30 JST; not independently reproduced.
- Sources: [proceedings](https://www.usenix.org/conference/atc20/presentation/shahrad), [PDF copy](https://cs.uwaterloo.ca/~brecht/courses/Perf-Eval-Shared/readings/f22/Serverless-in-wild-atc20.pdf), [preprint](https://arxiv.org/abs/2003.03423) (same work).

Trace-driven simulation finds a trade-off between cold-start frequency and idle-memory-time, using equal memory demands and zero execution durations. A separate scaled-trace OpenWhisk implementation was evaluated on 19 VMs. Adaptive retention and pre-warming are existing methods; neither warm status nor the source's cost proxy establishes portable task custody or end-to-end useful continuation. See [evidence and caveats](../evidence/2026-12-30-p324-prewarming-resource-accounting.md). No code or trace execution or comparator adoption.
