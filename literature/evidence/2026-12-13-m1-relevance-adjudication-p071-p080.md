# M1 provisional relevance adjudication — P071–P080

Date: 2026-12-13 JST. Milestone ID: 1 (open). Starting main: `b7e9296d4bc5a03a99541b727fd2845bbf8182bc`. Additional spending: JPY 0.

## Method

Continue the consecutive series from P061–P070. Read ten indexed paper cards and five source evidence records dated 2026-12-04 (heterogeneous-isa-migration, portable-runtime-checkpoints, wasm-host-resource-recovery, vdi-economics-and-power-measurement, vdi-workload-and-consolidation). Apply the previous provisional inclusion approach: distinct peer-reviewed primary work with relevant methods, including indirect evidence and counterevidence, not independent screening or milestone approval. Targeted direct-source reinspection on 2026-12-13, not a new exhaustive database search. Retrieval keys: "10.1145/3759426.3760985 Wanco Section 5.2 restoration time"; "10.1186/1472-6947-12-119 hospital VDI sensitivity benefits". Original search strings remain in the linked evidence records.

| ID | Provisional disposition and relevance | Method and boundary |
|---|---|---|
| P071 | Include; RQ2 native cross-ISA comparison | Redis migration under emulated mobility; pre-copy downtime excludes earlier transfer; specialized toolchain and source changes, not abrupt host loss. |
| P072 | Include; RQ2 state representation | NPB, three runs, single-thread cross-ISA compiler conventions; compilation failures omitted and no direct Popcorn timing comparison. |
| P073 | Include; RQ2/RQ3 offload costs | Four deterministic workload queues, one-hour run per queue; extra boards confound software-only comparisons; remote-memory dependencies and estimated energy. |
| P074 | Include; RQ2 checkpoint timing | PolyBenchC, routine vs request-triggered checkpoints; same-host core switch emulates migration, no WAN transfer or abrupt-loss result. |
| P075 | Include; RQ2 runtime-neutral state | Nested Wasm interpreter, SQLite; large runtime penalty despite smaller snapshots; no OS resource recovery; later author manuscript not a new work. |
| P076 | Include; RQ2 portable AOT snapshots | Ten runs per program, local x86 testbed, restore failure excluded; author-hosted PDF freshly inspected below. |
| P077 | Include; economic feasibility, indirect program evidence | Actual initial hospital investment plus projected benefits, not realized five-year returns or endpoint elimination; publisher HTML freshly inspected below. |
| P078 | Include; resource cost methodology | Longitudinal device power observations; sampling error is dataset-specific, no causal PC replacement evidence. |
| P079 | Include; economic feasibility, indirect | Five hypervisors benchmarked; cost/performance model depends on vendor calculator, assumed densities and weighting; no realized costs. |
| P080 | Include; workload demand | Three months, six SME clients of one provider; aggregate session metrics and CPU/storage demand, not person-level productive time or modern AI traces. |

## Fresh primary reinspection

P076 — Tamura et al., MPLR 2025, DOI 10.1145/3759426.3760985. Author-hosted PDF https://shudo.net/publications/202510-MPLR-2025-WASM/tamura-MPLR-2025-WASM.pdf ; sections 5 and 7; PDF page index 7 screenshot inspected. Testbed i7-14700F, Ubuntu 24.04.2, 32 GB, ten runs per program. The checkpoint/restore instrumentation has average runtime overhead 36% against the same compiler without it. The paper's explicit restore examples point in opposite directions: fannkuch-redux Wanco 0.10 ms vs CRIU 4.00 ms (ratio 0.025 using the printed rounded values); pr Wanco 26.69 ms vs CRIU 14.37 ms (ratio 1.857). These support a direction-dependent tradeoff, not the stated ratio range as printed; do not use that range without raw data clarification. The triangle-counting program crashed during restore and was excluded. Filesystem and network state restoration remain unsupported. Smaller snapshot and short local restore are not equivalent to useful task continuation after source loss; future protocol proposals should include failed restoration, preparation, host-resource reconstruction, and correct output. These are source-derived observations and simple arithmetic, not a PDC experiment. No final publisher-version equivalence check.

P077 — Yoo et al., BMC Medical Informatics and Decision Making 2012, DOI 10.1186/1472-6947-12-119. Publisher HTML https://link.springer.com/article/10.1186/1472-6947-12-119 ; Methods, Results, sensitivity and Discussion. PMC link returned a browser challenge. Study concerns a 910-bed hospital, 400 VMs, 1,100 users, no thin-client replacement. Five-year model, 4.66% discount rate, assumed 20% shorter administration/recovery time and 10% fewer service demands. Base NPV about USD 192,000; with 20% lower benefits about negative USD 147,000; with 20% higher benefits about USD 597,000. Authors explicitly identify benefits as estimated, not observed. These scenarios are neither a confidence interval nor a current price forecast. PC nonownership cannot be inferred from this VDI investment. Separate direct expenditure, opportunity-cost estimates and observed task outcomes in any future PDC economic analysis; avoid treating saved staff minutes automatically as cash savings.

## Status

Ten provisional includes, consecutive screening reaches 80/202. No new distinct works or index changes. Index at start: 202 distinct IDs, 162 distinct nonempty normalized DOIs, 157 publisher-section and 45 author-manuscript/metadata records. Formal verified-relevant count unknown. Eight paper dispositions depend on earlier evidence rather than fresh source inspection. Prior methods, limits and excluded versions retained. H1–H3 remain unvalidated; no experiments, independent replication, proof, acceptance changes or promotion. No paid API or cloud provisioning.
