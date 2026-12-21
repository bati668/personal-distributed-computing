# P076 — CRIU nested timing and sensitivity of retained-run comparisons

Date: 2026-12-21 JST. Milestone ID: 1 (open). Starting revision: `3a8ae122ce73c2f36ba9a75c7477abe7a2a1db02`. Additional spending JPY 0. Documentary audit and descriptive reanalysis of historical public measurements, not a new scientific experiment.

## Selection and sources

The prior [P076 artifact audit](2026-12-13-p076-wanco-artifact-selection-audit.md) identified different timing boundaries and retry-until-success selection; the [failure audit](2026-12-10-p076-restore-failure-accounting.md) identified a restoration-ratio direction discrepancy. The new bounded question is whether the CRIU component sum in the inspected script contains overlapping intervals, and how sensitive the retained-workload comparison is to removing just that overlap. This is distinct from the previous failure/median audits and the [P074/P075 cost envelope](2026-12-10-rq2-wasm-portability-cost-envelope.md). Commit searches P076, Wanco, CRIU, memdump and Wasm reviewed; no previous specific nested-counter sensitivity audit identified (not an exhaustive repository search).

Searches on 2026-12-21: '"Bringing Together Cross-ISA Checkpoint" Wanco Tamura restoration time checkpoint 2025'; 'Wanco WebAssembly checkpoint restoration MPLR 2025 Tamura source code benchmark restore time'; 'github Wanco tamura wasm compiler checkpoint restoration benchmark wanco'; 'CRIU stats dumping freezing_time frozen_time memdump_time memwrite_time nested timing checkpoint statistics CRIU source'; 'site:criu.org statistics freezing_time memdump_time memwrite_time frozen_time'; 'site:github.com/checkpoint-restore/criu "TIME_MEMDUMP" "TIME_MEMWRITE"'. Targeted primary-source follow-up, not exhaustive literature search. Count existing P076 only; no new paper or depth upgrade.

- [P076 author-hosted PDF](https://shudo.net/publications/202510-MPLR-2025-WASM/tamura-MPLR-2025-WASM.pdf), DOI [10.1145/3759426.3760985](https://doi.org/10.1145/3759426.3760985), ACM MPLR 2025; sections 5.1–5.4, 7 and PDF pages 8–9 (one-based) inspected visually. Intel i7-14700F, Ubuntu 24.04.2, 32 GB, ten repetitions per retained program, checkpoint requested at halfway point of previously measured execution time. Triangle counting excluded after restore crash. Author file not compared to publisher copy; no paper-result revision identity established.
- [CRIU Statistics](https://criu.org/Statistics), accessed 2026-12-21: memory-dump time includes memory-write time; frozen time also includes these. [Current CRIU mem.c](https://github.com/checkpoint-restore/criu/blob/criu-dev/criu/mem.c), inspected current source excerpt: regular dump starts TIME_MEMDUMP before page transfer, xfer_pages brackets TIME_MEMWRITE, and TIME_MEMDUMP stops afterward. Exact historical CRIU build used for the CSV is not verified; apply this interpretation conditionally, not as proof of a paper error.
- [Pinned Wanco artifact](https://github.com/tamaroning/wanco/tree/3c2e400dda5ce51d78333223f6fcbde08e6b198a), the same pre-publication revision as prior audit. [CRIU script](https://github.com/tamaroning/wanco/blob/3c2e400dda5ce51d78333223f6fcbde08e6b198a/benchmark/scripts/chkpt-restore-criu.py), blob cfd8866a4f8035023dc666aea9a41cb38b2f71b2, extracts freezing_time, memdump_time and memwrite_time, divides each by 1000 and adds them to checkpoint_time_ms. It separately extracts restore_time. [Wanco script](https://github.com/tamaroning/wanco/blob/3c2e400dda5ce51d78333223f6fcbde08e6b198a/benchmark/scripts/chkpt-restore-wasm.py), blob d216d96ba4ca19c52d29851829263cdacb85f5ee, uses runtime timing files divided by 1000. Both return milliseconds and bytes despite stale microsecond comments in the CSV dictionaries.

## Component overlap (conditional deduction)

Let F=freezing_time, D=memdump_time, M=memwrite_time, all in ms. The script reports C=F+D+M. Under the documented nesting (0<=M<=D, F>=0), summing D and M counts that subinterval twice. Removing only the duplicated subinterval yields C'=F+D=C-M. Consequently C/2<=C'<=C. This bound is algebraic, not a corrected estimate of full checkpoint wall time: other phases may be missing and timing scopes may differ. The CSV contains only the combined C, not the component values or frozen_time, so the exact correction is not identifiable from it. Do not substitute C' for a measured end-to-end interruption.

## Descriptive sensitivity analysis

Read the two complete public CSVs through the connector: [Wanco](https://github.com/tamaroning/wanco/blob/3c2e400dda5ce51d78333223f6fcbde08e6b198a/benchmark/results/chkpt-restore-wasm.csv) blob 7b3f97569d700489b6ba4467af8dcce2a49f3826; [CRIU](https://github.com/tamaroning/wanco/blob/3c2e400dda5ce51d78333223f6fcbde08e6b198a/benchmark/results/chkpt-restore-criu.csv) blob 197a0a082f803aa79ac2a9c29942a83985e51098. Locally authored JS parsed four comma-separated columns, checked finite numeric values, grouped by exact program string (120 rows per method, 10 each for 12 shared workloads), and computed arithmetic means: W=mean(Wanco checkpoint+restore), C=mean(CRIU checkpoint), R=mean(CRIU restore). No row pairing, inferential statistics, new executions or independent samples. Conditional difference W-(C'+R) is bounded by [W-C-R, W-C/2-R] using the same inequality for each observation. Units ms, rounded for display.

| Workload | W | C | R | Lower | Upper |
|---|---:|---:|---:|---:|---:|
| llama2.c | 4.1214 | 6.1164 | 4.1444 | -6.1394 | -3.0812 |
| nbody | 1.5451 | 5.1151 | 3.8786 | -7.4486 | -4.8910 |
| binary-trees | 17.4758 | 16.9791 | 6.7040 | -6.2073 | 2.2822 |
| fannkuch-redux | 1.6017 | 5.5121 | 4.0047 | -7.9151 | -5.1590 |
| mandelbrot | 1.5901 | 5.1124 | 3.8388 | -7.3611 | -4.8049 |
| bc | 32.2203 | 43.5091 | 14.1477 | -25.4365 | -3.6820 |
| bfs | 30.0975 | 44.3117 | 15.1505 | -29.3647 | -7.2088 |
| cc | 67.4788 | 46.1300 | 15.7332 | 5.6156 | 28.6806 |
| cc_sv | 52.6932 | 45.8497 | 15.7718 | -8.9283 | 13.9965 |
| pr | 70.2324 | 43.4072 | 14.6230 | 12.2022 | 33.9058 |
| pr_spmv | 62.5987 | 43.1029 | 14.3817 | 5.1141 | 26.6655 |
| sssp | 55.1993 | 73.7318 | 22.7333 | -41.2658 | -4.3999 |

Unmodified component sum: W lower for 9/12, higher for 3/12. Under the conditional overlap-only adjustment, 7 remain lower, 3 remain higher and 2 are sign-indeterminate (binary-trees, cc_sv). These are workload categories among retained historical rows, NOT success rates, confidence intervals, full downtime estimates, or a comparison of equivalent task completion. Other omitted phases could reverse any apparent ordering. All 12 have smaller mean recorded snapshot size for Wanco, but no observed network transfer or destination-preparation cost; no crossover bandwidth claim. Raw timing components, exact CRIU version, failed attempts and common external wall-clock measurements are needed to resolve interpretation.

For a future RQ2 measurement, use a common externally observed request-to-correct-continuation endpoint; keep nested timers as diagnostics, not additive wall-time components. Preserve raw phase timing and all attempts. No new protocol requirement, baseline adoption or change to fixed H3 fixture. Root MIT license excludes benchmark directory; exact artifact and transitive licenses remain unresolved. No upstream code or raw CSV redistribution, execution, installation, formal proof, promotion, major claim, paid API or cloud provisioning.