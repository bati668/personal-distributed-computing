# Foundational offloading methods — follow-up review, 2026-12-04

Milestone ID: 1. Starting revision: `4797c1ac4084d080e5b7a7aa6792ad077d3d99f0`. Access date: 2026-12-04. Evidence upgrade only; two existing distinct works, no additions to the denominator. Search queries: "MAUI making smartphones last longer code offload Cuervo 2010 pdf energy 3G wifi DOI"; "CloneCloud elastic execution Chun Maniatis Naik Patti pdf section 6 20x 2011 wifi 3g"; "CloneCloud 10.1145/1966445.1966473 ACM Chun Ihm". Inclusion: previously indexed peer-reviewed work with publisher metadata and accessible primary proceedings-format PDF; exclude alternate copies as new identities. Relevant sections and figure/page images inspected, not exhaustive verification.

## 1. P004 — MAUI (MobiSys 2010)

[ACM DOI](https://doi.org/10.1145/1814433.1814441); [Microsoft research publication](https://www.microsoft.com/en-us/research/publication/maui-making-smartphones-last-longer-with-code-offload/); [proceedings PDF hosted by CMU](https://www.andrew.cmu.edu/course/15-821/assets/READINGS/PAPERS/cuervo2010.pdf). Sections 4.1–4.2, 6–7; printed p. 57 inspected visually.

Method: annotated .NET methods, profiled state-transfer/compute costs, integer optimization of handset energy subject to a time constraint. HTC Fuze/Windows Mobile 6.5, 3 GHz dual-core server with 4 GB RAM; battery current sampled at 5 kHz. Comparisons use local execution, Wi-Fi RTTs 10/25/50/100 ms, and 3G. Nearby execution reduced handset energy for video game and chess by 27% and 45%; forced 3G offload for these workloads was worse than local. Face recognition went from 19 s to under 2 s (nearby server). The speech translator exceeded local memory capacity. A timeout permits local or alternate-server retry, but operations whose external effects cannot safely be repeated are excluded. Only one thread is offloaded at a time. This is not a system-wide energy measurement or a general safe replay protocol. Historical devices and hand-selected workloads limit transfer to modern PDC.

## 2. P011 — CloneCloud (EuroSys 2011)

[ACM DOI](https://doi.org/10.1145/1966445.1966473); [proceedings PDF hosted by author at UPenn](https://www.cis.upenn.edu/~mhnaik/papers/eurosys11.pdf). Sections 5–6, 8; Figure 9 and accompanying text (PDF page 11, one-based) inspected visually.

Method: static analysis and profiling select migratable Dalvik thread segments; remote clone execution and reintegration. HTC G1 and Xeon 3 GHz/ESX 4.1; Wi-Fi 69 ms/6.6 Mbps, 3G 680 ms/0.4 Mbps; five runs per measurement. Virus scanning, image search, and behavior profiling, each at three workload sizes. All smallest cases stayed local. Wi-Fi offloaded six of nine cases; 3G five. In the medium behavior-profiling case, 3G offload consumed more handset energy despite lower execution time (Fig. 9, 0.8x improvement). Native execution state and device-specific resources constrain mobility; concurrent local writes to existing objects are restricted; the remote host is assumed trusted. Reported maxima are workload-specific and handset-only, not whole-system energy, independent replication, or a deployment guarantee.

## Interpretation

Both papers already establish adaptive sub-VM placement and show that optimal placement is conditional. MAUI explicitly anticipates local fallback while excluding unsafe external effects; CloneCloud already transfers a subset of execution state. Neither proves any H1–H3 claim. The proposed PDC comparison must account for timeout, retry, preparation, and equivalent external semantics. See [gap note](../research_gaps/2026-12-04-offload-method-review-gaps.md). No experiment, code execution, or paid service used.
