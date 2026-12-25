# P235 — Semantic pruning as a strong VM migration comparator

Date: 2026-12-26 JST. Milestone ID: 1 (open). Starting revision: `0ae0ecc04e7ddcbe7844a620fd5026e57c0dda5f`. Additional spending JPY 0.

## Search and source identity

Queries: "cloudlet VM synthesis pipelined provisioning"; "Ha Pillai Just in time provisioning cyber foraging 2013 base VM deduplication semantic gap overlay"; "Just in time provisioning cyber foraging 10.1145/2462456.2464451 Ha MobiSys 2013". Retrieved 2026-12-26. Targeted follow-up to [P019](2026-12-26-p019-kimberley-base-overlay-preparation.md) and [P235 preparation review](2026-12-19-p235-provisioning-preparation-boundary.md), not another systematic search pass. Specific question: does a strong VM comparator already discard state that does not matter to guest execution?

Ha et al., ACM MobiSys 2013, pp. 153–166, DOI [10.1145/2462456.2464451](https://doi.org/10.1145/2462456.2464451), already indexed as P235. [Institutional metadata](https://www.istc-cc.cmu.edu/publications/papers/2013/ha-mobisys-vmsynthesis-2013_abs.shtml); [conference-format primary PDF](https://istc-cc.cmu.edu/publications/papers/2013/ha-mobisys-vmsynthesis-2013.pdf); [university-hosted alternate copy](https://www.cs.columbia.edu/~lierranli/coms6998-7Spring2014/papers/CyberForage-MobiSys2013.pdf). DOI corroborated by secondary metadata; publisher byte identity not established. Text sections 4.2–5.4 inspected; primary PDF screenshots failed, alternate copy pages 7–8 (one-based) rendered successfully for Figures 5–6. The 2012 report and alternate PDF are not additional works. Scoped filename and P235 prior-card/evidence review (including [snapshot durability](2026-12-19-rq2-overlay-snapshot-durability-boundary.md)); no claim of exhaustive semantic deduplication.

## Method and quantitative evidence

The reference is an xdelta3/LZMA delta relative to a prepared compatible base, not a raw full-memory transfer. Section 4 uses 4 KB units, content hashes and delta encoding; section 5 identifies unused disk blocks using guest TRIM/write-event ordering or filesystem inspection, and unused memory via Linux guest metadata. The Windows guests lack the implemented memory-page pruning mechanism. Free disk space discovered during preparation is not necessarily free at the checkpoint: the FACE installation reused previously released blocks. This motivates ordering-aware pruning rather than permanent omission after a discard event.

Figure 6, remaining overlay size as a percentage of each application's reference overlay (labels, not raw measurements):

| Application | Deduplication | Semantic pruning | Combined |
|---|---:|---:|---:|
| OBJECT | 48 | 51 | 22 |
| FACE | 33 | 37 | 30 |
| SPEECH | 52 | 52 | 30 |
| AR | 61 | 64 | 41 |
| FLUID | 28 | 70 | 16 |

Arithmetic means of rounded labels: 44.4%, 54.8%, 27.8%, consistent with section 5.4's reported 44%, 55%, 28%. These are equal-application normalized size summaries, not pooled bytes, recovery latency, or uncertainty intervals. Section 5.4 reports mean omission of 25% of modified disk chunks across five applications and 18% of modified memory chunks across three Linux applications. Windows memory omission was unsupported, not evidence of zero reclaimable memory. Figure 5 verifies the platform caveat.

Table 4 / prior verified method: Dell Latitude 2120 Atom N550 netbook (2 GB RAM) and Dell Optiplex 9010 i7-3770 cloudlet (32 GB RAM); QEMU/KVM 1.1.1, Ubuntu 12.04 hosts, Linux/Windows 7 guests with 8 GB disk and 1 GB RAM; mean measured Wi-Fi 38 Mbps. Five application backends. Independent repetition counts and raw size distributions for Figure 6 not established. These are historical VM provisioning measurements, not smartphone or PDC experiments.

## Interpretation and limits

H2 cannot establish novelty from omitting unused state alone: an optimized VM-level method already does so. Guest-visible equivalence can be more relevant than byte identity when unused blocks are intentionally dropped, but equivalence is scoped to permitted observations. A conceptual counterexample to naive discard-based pruning: block X is released, then allocated and written before the checkpoint; a stale free-block list incorrectly removes live data. This is an illustrative reasoning case, not a bug observed in the authors' system, which merges events in temporal order. For an approved comparison, disclose applicable guest OS/filesystem support, base availability, preparation and transfer/reconstruction costs; compare equivalent observable tasks against optimized methods, not merely uncompressed full snapshots. Whether any task-state approach still improves total recovery cost is unresolved. No threshold, comparator selection, H3 fixture expansion, license decision, code, candidate run, proof, or PDC validation.
