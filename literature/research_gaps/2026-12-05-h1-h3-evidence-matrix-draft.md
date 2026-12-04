# H1–H3 comparative evidence matrix — provisional, 2026-12-05 JST

Starting revision: `ef500d7e09d798bd6a6f22d4346d7bd152526ad2`. Milestone 1 synthesis preparatory to Milestone 2. Fourteen registered paper cards read at the starting revision; this is a purposive subset of 104, not an exhaustive matrix or independent reinspection of all originals. Source-reported outcomes are not PDC results. F = published full-text relevant sections recorded; A = author manuscript relevant sections and published metadata recorded. Links identify individual provenance; evidence depth follows the index rather than asserting a new inspection. No effect pooling.

| Hypothesis | Prior evidence and experimental unit | Competing explanation or limitation | Depth |
|---|---|---|---|
| H1 | [P010 Snowbird](../papers/p010-snowbird-2007.md): interaction-aware execution phases on selected applications | Phase separation predates generative AI; local capacity matters | F |
| H1 | P067 human–LLM latency: 240 participants, 2/9/20 s first-token onset | Onset is not RTT; lack of significant interaction-count effect is not quality equivalence | F |
| H1 | P094 three company field trials, 4,867 developers; weekly PR estimate +26.08% | Code completion and PR proxy; no latency intervention or equivalent autonomous workflow | A |
| H1 | P104 Outatime, mobile gaming user experiments | Non-generative speculation hides delay at resource cost; not knowledge work | F |
| H2 | P012 VM migration, 195 public-cloud migrations plus lab comparison | Multipath networking, shared-disk assumptions and simulated variants; full recovery cost differs from memory transfer | F |
| H2 | P074 instrumented compiled Wasm; 5–20 runs per computation | Routine checkpoints often double runtime; same-host core-change emulation, no measured network transfer | F |
| H2 | P075 Chiwawa, separate SQLite runtime and snapshot tests | Smaller checkpoint (1,076 vs 9,232 KB for specific configurations) with large interpreter overhead and missing OS-resource state | A |
| H2/H3 | P025 Beldi, serverless workflow prototype | Durable logged recovery already exists; no arbitrary external effect deduplication or offline handset execution | F |
| H2/H3 | P028 RIFL, distributed RPC completion records | Expired leases or lost client state can leave outcomes unknown | F |
| H3 | P013 Coda, disconnected file operation | Prior art for caching, reintegration, and limits of working-set coverage | F |
| H3 | P015 Bayou, replicated storage prototype | Tentative and committed writes differ; conflict resolution is not external authority | F |
| H3 | P016 local-first, design essay and prototypes | Qualitative evidence, not a controlled productivity or replacement experiment | F |
| H3 | P057 Exo-Leasing, two clients and one server, warm-cache trials | Pre-reserved rights and lease expiry limit disconnected actions; reconciliation costs | F |
| H3 | P060 invariant confluence, theorem and prototype | Some operations require coordination under the model; no general offline external effects or independent proof check | F |

Paper identifiers and exact card paths are in [the index](../papers/index.json). The P010 link above is resolved from the index when writing this record. The additional [METR screening](../evidence/2026-12-05-metr-counterevidence-screening.md) is not counted as registered papers and is a methodological counterweight for H1.

## Residual comparison gaps (not novelty claims)

- H1: distinguish a workflow effect from the interaction between network conditions and workflow. A synchronous remote desktop, a non-AI asynchronous workflow, and an AI-assisted workflow are comparison families, not adopted baselines. Keep task semantics/quality comparable and report user-blocked time separately from active time, completion, review and compute costs. H1 is challenged if the latency advantage disappears or reverses under these controls.
- H2: measure useful continuation rather than checkpoint bytes alone. Preparation, external resources, authority, reconstruction and failure recovery all matter. Application checkpoints, portable runtimes and VM migration are competing families. H2 is challenged if total recovery costs erase the advantage or observable semantics fail.
- H3: separate local output, durable recoverable work and authoritative acceptance. Existing offline replication, reservations and coordination-avoidance techniques are strong comparators. H3 is challenged if cache/rights preparation or reconciliation removes the benefit, or the work is lost at host departure.

A future bounded common workload could be a document or code-edit/review task plus an externally acknowledged operation, but this is not selected and not an approved protocol. An externally acknowledged action must not be simulated as accepted merely because it is queued locally. Across all hypotheses, workload selection and PC ownership economics remain open. No formal hypothesis revision, experimental design approval, baseline adoption, novelty finding or validation follows from this matrix.
