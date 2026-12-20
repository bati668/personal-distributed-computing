# P027 — Figure 9 label reconciliation across all four workloads

Date: 2026-12-20 JST. Milestone ID: 1 (open). Starting revision: `1d87a49f9a83fefec00a537aa1f89eff9fbd2233`. Additional spending: JPY 0. Documentary and descriptive reanalysis of author-released data, not a PDC experiment or independent reproduction.

## Source and bounded question
Follow up the [previous denominator audit](2026-12-20-p027-netherite-artifact-denominator.md): can the Figure 9 labels distinguish all available rows from a simple five-iteration subset? Checked the pinned PDC index and evidence/memory directory names; no existing full four-workload label comparison identified. Search 2026-12-20: "Netherite Efficient Execution of Serverless Workflows VLDB 2022 Figure 9 throughput five runs artifact notebook hello sequence producer Microsoft durabletask-netherite"; "github microsoft durabletask-netherite vldb-oct-2021 results throughput Notebook.ipynb hello.csv iteration experiment". Include [published paper](https://www.vldb.org/pvldb/vol15/p1591-burckhardt.pdf), DOI [10.14778/3529337.3529344](https://doi.org/10.14778/3529337.3529344), visually inspected printed page 1600 (Figure 9), and the author [artifact directory](https://github.com/microsoft/durabletask-netherite/tree/021139fa2cc0f50b7ee131bf888ffb0a47abcc84/results/throughput). Earlier preprint and later product blog not counted as separate evidence for this figure. No new work.

## Data provenance and method
Fixed upstream commit `021139fa2cc0f50b7ee131bf888ffb0a47abcc84`; Git blob identities:
- hello.csv: e61994028c7941d7046d64374032aee92164f642
- bank.csv: c2d66c73cadbf64a87772bc214d820e3555b243b
- wordcount.csv: de6c35c86dfe2f02361fb335074e8bb9755c8384
- collision.csv: 9f7f6c492094399b3d7d5ae9b2527031cd82d730
- Notebook.ipynb: 694539abf43805d9ee39c426ca5ef36c1378b1af

Read all four CSVs and notebook as text through GitHub; did not execute upstream code. Notebook cells 2–5 have stored parse outputs reporting respectively 143, 145, 145, 145 lines including headers (hello, bank, collision, wordcount), with 12 configurations per engine each. Cell 1 groups all rows by plan/node and engine; cell 6 normalizes arithmetic mean throughput against the original EP1/one-node mean; cell 7 saves the combined chart. These saved outputs corroborate, but do not independently authenticate, historical execution.

Recomputed in a bounded JavaScript data calculation. Split each line into nine fields (verified length), skip header; group by columns 0,1,2 (plan,nodes,tag), rate = numeric column 7 / column 8 (size/duration, zero-based); for each selection compute arithmetic means and normalize by selected original EP1/1-node mean of that same workload. Compare one-decimal rounded means against manually transcribed printed figure labels, in EP1, EP2, EP3 order, each with nodes 1,4,8,12. Evaluate three declared descriptive selections: all available rows; omit iteration 0; omit iteration 5 (iteration column 6). Recompute denominator for each selection. No imputation. Initial transcription/column-selection mistakes were corrected before the reported calculation; no inference uses the initial output. This is a deterministic label audit, not statistical testing or a new sample.

## Observations

| Workload | CSV data rows | Groups with 5 / 6 rows | All rows: matching labels / 24 | Omit 0 | Omit 5 |
|---|---:|---:|---:|---:|---:|
| Hello5 | 142 | 2 / 22 | 24 | 6 | 8 |
| Bank | 144 | 0 / 24 | 24 | 7 | 6 |
| Word Count | 144 | 0 / 24 | 24 | 7 | 7 |
| Collision Search | 144 | 0 / 24 | 24 | 4 | 9 |
| Total | 574 | 2 / 94 | 96 | 24 | 30 |

Omit-0 selection retains 478 rows; omit-5 retains 479. The original Hello5 EP3/4-node group lacks iteration 2, and EP3/12-node group lacks iteration 5 (previous audit). Other groups have iterations 0–5. The all-row calculation matches every printed label at one-decimal precision. This strengthens evidence that the released all-row data are consistent with the published figure despite its five-run caption; it does not uniquely identify the historical input subset or explain missing observations. Other subsets are not exhaustively tested. Manual figure reading remains a limitation; no pixel-level comparison or independent reviewer.

At EP3/12 nodes, ratios Netherite/original (unrounded means):
| Workload | All | Omit 0 | Omit 5 |
|---|---:|---:|---:|
| Hello5 | 12.1669 | 11.7935 | 12.0207 |
| Bank | 7.8213 | 8.1686 | 7.6022 |
| Word Count | 18.5808 | 19.0456 | 18.4563 |
| Collision Search | 2.3583 | 2.2677 | 2.3247 |

All three selections preserve the direction at that configuration. This is a sensitivity check on previously collected data, not a confidence interval, paired inference, or an assessment of the statistical independence of trials. The published experiments use Azure EP1/2/3, 12 partitions and 1/4/8/12 hosts; no deployment executed. Benchmark sizes and exact selection/deployment history remain unresolved. No allegation of misconduct or paper invalidation.

## Implication and stopping rule
PDC should retain actual row identities, inclusion/exclusion decisions, and analysis denominators; rounded aggregate agreement does not establish independent replication, task equivalence, or a historical execution count. This is evidence quality, not a new acceptance criterion or a change to the H3 fixture. H1–H3 remain proposed. Close this particular provenance follow-up unless additional upstream history/author clarification becomes available. No index change, baseline adoption, holdout retrieval, candidate execution, new empirical data, formal proof, paid API, cloud launch or major publication.
