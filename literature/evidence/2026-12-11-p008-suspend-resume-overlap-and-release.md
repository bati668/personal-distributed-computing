# P008 — Suspend/resume latency, overlap and resource release

Date: 2026-12-11 JST. Milestone ID: 1 (open). Starting revision: `4d05babdf7c8f25909b12275dae65df57e548a67`. Additional spending: JPY 0.

## Identity and selection
Kozuch and Satyanarayanan, Internet Suspend/Resume, IEEE WMCSA 2002, pp. 40–46. DOI: https://doi.org/10.1109/MCSA.2002.1017484 (matches DBLP https://dblp.org/rec/conf/wmcsa/KozuchS02). Author-hosted proceedings PDF: https://www.cs.cmu.edu/~satya/docdir/kozuch-wmcsa-2002.pdf . Search on 2026-12-11: "Kozuch Satyanarayanan Internet Suspend Resume 2002 suspend resume time table VMware prototype 10.1109/MCSA.2002.1017484". Targeted follow-up, not exhaustive. Inspected text §§2–4 and rendered PDF pages 3–4 (Figures 1–3). Included because it directly measures planned state suspension and restoration on interchangeable hosts. Existing [P008 card](../papers/p008-internet-suspend-resume-2002.md) and [original evidence, entry 4](2026-12-03-state-and-interactivity.md) record configuration but not Figure 3 timing/overlap analysis. Commit-text search for P008 returned no matches; this is not a comprehensive directory audit. No new indexed work; no index change.

## Primary measurements and limitations
Three Pentium 4 1.7 GHz machines with 512 MB RAM, Red Hat Linux 7.2, NFSv3, 100 Mb/s Ethernet; VMware Workstation 3.0 on clients; Windows XP VM with 128 MB RAM and 2 GB configured disk. Figure 2 reports about 1 GB virtual disk file and 134 MB suspended volatile-state file. Copyout stores chunks; copyin reconstructs files before launching VMware. Figure 3 mean seconds (SD in parentheses), three repetitions per condition:

| Event | Uncompressed | gzip --fast |
|---|---:|---:|
| Cold resume | 125 (0.2) | 73 (4.3) |
| Warm suspend | 114 (5.1) | 158 (1.4) |
| Cold suspend | 146 (19.6) | 158 (0.9) |

Cold resume uses rebooted client; cold suspend uses cold caches for copyout; warm suspend immediately follows resume. Test file contents held fixed. Reported average compression ratio about 49%. Resume improvement = 52/125 = 41.6%; warm suspend increase = 44/114 = 38.6%; cold suspend increase = 12/146 = 8.2%. These are descriptive source-mean calculations, not independent measurements, confidence intervals, or modern benchmarks. No raw runs, paired covariance, license for reproducing proprietary software, current hardware measurements, power, pricing or random host failures verified. §3.4 reports resume failures related to display configuration and path differences even on similar hosts. §4 discusses future encryption, authentication, locality/differential transfer, synthesis and prefetch; do not count those as implemented in this paper.

## Derived accounting example (not an experiment)
Let S and R be reported mean suspend and resume durations; let g >= 0 be time from beginning suspension to the next request. Assume a planned departure, source remains available until copyout completes, no intervening failure, no prefetch or overlap of resume with copyout, destination ready, and no extra queueing or authentication. The waiting time after request in this simplified plug-in model is W(g)=max(S-g,0)+R. This is not an expectation under random timings (max of means need not equal mean of max). Using source means:

| Case | g=0 | g=120 s | g>=158 s |
|---|---:|---:|---:|
| Warm, no compression |239|125|125|
| Warm, compression |231|111|73|
| Cold, no compression |271|151|125|
| Cold, compression |231|111|73|

Compression therefore reduces modeled waiting by 8–52 s (warm) or 40–52 s (cold) depending on g, while increasing measured suspension duration. Warm example at g=0: 8/239 = 3.35%, not 41.6%. At long gap: 52/125 = 41.6%. Release of a usable compute slot and completion of durable copyout are distinct events; the table does not measure either the reservation billing interval or physical resource release. If the source disappears before state becomes durable, the assumed formula is inapplicable. If data are prepositioned, charge preparation and storage separately. Never infer cost savings from resume improvement alone.

## PDC implications / competing explanation
H2 comparisons should include a cache-aware VM or checkpoint comparator, not assume every migration must copy an uncached full image. Record separately: user-blocked time after next request, elapsed durable checkpoint time, resource occupancy/release, transfer, and recovery correctness. A candidate with lower resume latency can be challenged if it retains a borrowed resource longer, increases total cost, or cannot resume after premature source loss. Existing techniques already exploit user travel to hide work; this is a measurement-accounting observation, not a novel PDC mechanism or adopted protocol. H1–H3 remain unvalidated. No change to criteria, baselines, hypotheses, protected paths, holdout or promotion. No execution of candidate code or independent reproduction.
