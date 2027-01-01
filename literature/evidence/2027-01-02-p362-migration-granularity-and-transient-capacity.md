# P362 — Migration granularity and transient capacity

Date: 2027-01-02 JST. Milestone ID: 1 (open). Starting revision: 95d7124dda47802e04110a67d3e70b9964545858. Additional spending: JPY 0.

## Search and inclusion

Query: "stream processing live state migration Megaphone". Targeted follow-up to [P361](2027-01-02-p361-capacity-layout-and-startup-headroom.md), not exhaustive. [Version of record](https://www.vldb.org/pvldb/vol12/p1002-hoffmann.pdf), PVLDB 12(9), 1002–1015 (2019), DOI [10.14778/3329772.3329777](https://doi.org/10.14778/3329772.3329777). Inspected Sections 3.2, 4.3–4.4, 5 and 5.3.2–5.3.5 and page images 0, 6, 11 (zero-based). Index search found no matching DOI, title, arXiv 1812.01371 or preliminary workshop title "Latency-conscious dataflow reconfiguration" (reference 19); these versions are not counted separately. Directory name and repository code search for Megaphone had no matches; not an exhaustive semantic duplicate audit. Publication license CC BY-NC-ND 4.0; software license and dependencies not audited. Code URL in Section 6: https://github.com/strymon-system/megaphone (not executed).

## Source observations (1)

Four servers, each four 10-core Xeon E5-4650 v2 sockets, 512 GiB RAM, Ubuntu 18.04; four-worker process pinned to a socket. Open-loop arrivals continue through reconfiguration; latency histograms sampled at 250 ms intervals. Typical experiment moves 25% of state and reports the return to balance. NEXMark and key-count benchmarks; independent repetition counts and raw samples not established.

- Figure 18: with fixed state per bin, smaller migration steps trade longer overall transfer for bounded observed peak latency across increasing domain sizes.
- Figure 19: 16.384 billion keys, 4096 bins; offered load 0.25–32 million records/s. Authors report both fluid and batched strategies meet a 1 s maximum-latency target at up to 4 million records/s; all methods show large latency growth at 32 million records/s. This is a source-specific target, not a PDC threshold.
- Figure 20: 16 billion keys, 4096 bins. Authors report roughly 35 GiB steady-state RSS for batched/fluid and approximately 30 GiB extra allocations during bulk migrations. First process only, not cluster aggregate or measured energy. Figure shows successive increases for bulk migration; do not treat the extra allocation as a universal peak bound.

## RQ2 interpretation and limits

A planned handoff may smooth delays and temporary memory requirements by transferring independently usable state units while work continues. This is established prior art and weakens novelty based solely on incremental application-state transfer. For a leased host with finite notice, longer completion time may instead be costly: the source can disappear before the final batch. Future comparisons should distinguish time to useful continuation, time until all required state is durably recoverable without the old host, transient memory/resource use, and correctness. This is an untested implication, not an observed PDC outcome. Megaphone relies on partitionable state and logical progress tracking; Section 4.4 delegates fault-tolerance guarantees to the underlying runtime. The inspected experiments are planned remappings, not abrupt source-loss trials or whole-VM comparisons. No external-effect oracle or heterogeneous device measurements verified. Do not infer crash survival from a live migration latency curve.

No protocol, comparator, threshold, hypothesis or protected-file change; no new experiment, reproduction, proof or promotion. Next: inspect evidence for deadline-bounded evacuation or failure during partial transfer.