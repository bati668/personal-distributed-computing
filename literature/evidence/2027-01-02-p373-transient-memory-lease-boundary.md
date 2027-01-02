# P373 — Transient resource leases versus durable custody

Date: 2027-01-02 JST. Starting revision: f70fdabdfdf2e5ddbfb161201a2cfe72bf55f8b4. Milestone ID: 1. Cost JPY 0. Known-item literature review following [P372](2027-01-02-p372-remote-backing-loss-boundary.md), not exhaustive search or PDC experiment.

## 1. Identity, search and access

Queries: "Memtrade cloud memory harvesting"; "Memtrade marketplace disaggregated memory clouds 2023 DOI article 41". Primary sources: [publication-formatted paper](https://waldspurger.org/carl/papers/memtrade-sigmetrics23.pdf), [DOI](https://doi.org/10.1145/3589985), [lab publication list](https://symbioticlab.org/publications/). Reviewed sections 3, 4.2, 5, 6, 7 and 8; visually checked PDF pages 11, 17, 19, 21, 22 (one-based). Included because voluntary resource withdrawal directly constrains RQ2/RQ3. Excluded duplicate preprint arXiv:2108.06893 and two-page abstract DOI 10.1145/3578338.3593553 from additional counts. No claim of exhaustive search or independent eligibility adjudication.

## 2. Source observations

- Section 4.2: Redis-based producer stores use approximate LRU eviction; producer demand can trigger early reclamation. Standard allocation granularity 64 MB; expiry may end the store if not renewed.
- Section 7.2: the authors' trace-driven simulation uses 48 hours of Google cluster traces, 1,400 consumers, 100 producers, 512 GB consumer capacity, 1 GB minimum slab and 10 minute minimum lease. Reported average early slab revocation: 4.59%. This is a slab-level result, not an observed user task failure rate, a probability of device loss, or an independent Bernoulli sample. Do not extrapolate via independence assumptions.
- Section 7.3: separate CloudLab experiment with 64 producer and 46 consumer VMs. Consumer YCSB/Redis; storage fallback is SSD. Table 2 consumer average latency (ms), no Memtrade vs Memtrade, for 10/30/50% remote-memory configurations: 1.10/0.71, 1.54/0.88, 2.49/0.89 respectively. Ratios from rounded table values: 1.55, 1.75, 2.80. The 0% local-memory case is 0.62 ms; remote cache is not faster than all-local RAM here. Table 2 Storm producer 5.33 to 5.47 ms implies 2.63% from rounded values, while prose reports up to 2.1%; unresolved discrepancy, not silently harmonized.
- Section 7 setup: 192 GB DRAM per server, dual Xeon Silver 4114, 10 Gb NIC, Xen 4.9.2, Ubuntu 18.04 kernel 4.15, SSD/HDD. Independent repetition count for these comparisons not established here. Code link listed by lab; exact revision, license, dependencies, raw data and runnable status not audited.

## 3. PDC boundary (interpretation, not result)

Temporary capacity allocation and durable task custody are distinct contracts. Cache eviction is harmless to correctness only where required data can be reconstructed or obtained elsewhere. Acknowledged user edits or pending external actions cannot be assumed recoverable solely because a memory lease is active, or because cached bytes are encrypted. A producer's return of capacity and loss of the consumer's own network or backing store are different fault conditions. The SSD-backed benchmark does not demonstrate offline smartphone continuation, arbitrary process-state portability, or survival of loss of all authoritative copies. Producer-demand and failure correlations are not measured for PDC.

For the already proposed RQ3 handoff, inspect whether every acknowledged logical edit remains recoverable after the effective source cut, and distinguish cache miss/reconstruction from irreversible loss. Compare against ordinary local-first under the same preparation and task semantics; no protocol, criterion or comparator changed. These are literature-derived limitations, not a new hypothesis or architecture selection.

No code run, scientific experiment, proof, or independent reproduction. No cloud start. No promotion.
