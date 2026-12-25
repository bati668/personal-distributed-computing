# P124 — Connection latency versus full propagation and destination readiness

Date: 2026-12-26 JST. Milestone ID: 1 (open). Starting revision: `04164c8c354fa715f3149046d32010e37d7a1e64`. Additional spending JPY 0. Targeted method-quality review, no new indexed work or experiment.

## Search and identity

Public queries: "virtual machine replication external effects recovery" (exploratory); "PersonalRAID mobile storage Sobti FAST 2002 replay performance table" (known-item retrieval). Include official proceedings and original methods for a previously indexed comparator; exclude mirrors and duplicate versions as new works. Sobti, Garg, Zhang, Yu, Krishnamurthy and Wang, PersonalRAID: Mobile Storage for Distributed and Disconnected Computers, FAST 2002 pp. 159–174. [Proceedings](https://www.usenix.org/conference/fast-02/personalraid-mobile-storage-distributed-and-disconnected-computers) BibTeX does not list a DOI; no DOI established. [Primary proceedings HTML](https://www.usenix.org/legacy/publications/library/proceedings/fast02/full_papers/sobti/sobti_html/index.html), sections 2, 3.6, 4, 5.1–5.5 and Tables 1–3, 5, 7–9 inspected directly as HTML. No PDF figure extraction. [P124 card](../papers/p124-personalraid-2002.md), [earlier review](2026-12-06-soulpad-personalraid.md) and [abrupt-departure gap](../research_gaps/2026-12-06-carried-state-abrupt-departure.md) already cover recording performance and unimplemented recovery. The delta here is the explicit timing-boundary comparison, including a small qualification to the authors' prose.

## Source-reported conditions and timing

Two Dell Inspiron 4000 hosts (800 MHz Pentium III, 256 MB RAM, Red Hat Linux 6.2/kernel 2.2.18), 1 GB IBM Microdrive (measured 1.5 MB/s), 2 GB logical namespace, 4 KB blocks. Workloads: modified Andrew benchmark (256 MB large file, approximately 55,000 small files), Mozilla source unpacking (MOZ1) and compilation (MOZ2). The workloads sync disks before timed departure; unsynchronized writes can add flushing time. The authors compare a checkpoint read allowing I/O directly from the carried log and a blocking archive or file-update restoration. Local segment cleaner did not run during the replay benchmark. Repetition counts, variance, raw data and current device applicability not established.

All entries below are seconds. Connection and replay columns are author-reported; the sum is arithmetic, not an observed concurrent completion trace.

| Workload | PR-VA connection (T8) | VA to LFS replay (T9) | Sum | Alternative blocking restoration (T8) |
|---|---:|---:|---:|---:|
| MMAB | 7 | 553 | 560 | 411 (untar) |
| MOZ1 | 7 | 340 | 347 | 225 (untar) |
| MOZ2 | 7 | 56 | 63 | 67 (unhoard) |

For MMAB and MOZ1, the phase sums are longer than the blocking alternatives (149 and 122 seconds respectively), even though the connection latency is much shorter. The source prose says the simpler alternatives take less time than the sum; the MOZ2 row as printed is a four-second exception. No raw traces or uncertainty are available here; do not infer a material difference from this exception. The archive alternatives also transfer different physical representations, use different storage stacks, and include replay in their connection timings. The sums exclude preceding recording and departure and are not end-to-end useful-task time; overlap with actual user I/O could alter replay duration. Table 5 reports 558 s versus 548 s for pre-/post-replay MOZ2 compilation (CPU-heavy); this is not a general measure of interactivity or of complete synchronization. The 7 s figure is a connection checkpoint-read latency on an existing member host, not an observed time to first successful user task, arbitrary-host setup, or source-loss recovery.

## RQ2/RQ3 interpretation

Prior art already separates when useful I/O can begin from when replication finishes. The two completion events should not be collapsed into a single performance speedup. Distinguish (a) readiness of a previously enrolled destination, (b) useful task continuation while replay is outstanding, (c) completed propagation/capacity reclamation and (d) continuation at a previously unenrolled or failed host. Section 3.6 requires a recovery-like full reconstruction to add a host; section 4 explicitly states that reconfiguration, crash recovery and device-loss recovery were not implemented. Section 2 also warns that an infrequently visited member can retain unsent data on the carried device until capacity is exhausted. The reported timings cannot establish readiness at an arbitrary borrowed host, work preservation after abrupt loss, or a modern phone's costs. Ordinary local-first replication with pre-positioned state may remove the apparent gap. No new acceptance gate, baseline, algorithm or change to the fixed H3 M0–M2 fixture. No novelty or independent-validation claim.
