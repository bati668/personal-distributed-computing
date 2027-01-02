# P371 — Input shift, prefetch coverage and backing-state availability

Date: 2027-01-02 JST (17:33 scheduled start). Milestone ID: 1 (open). Starting revision: 0020da4caef32e1da8bc2cb7212ab792c88396bf. Additional spending JPY 0.

## Selection and source provenance

Queries: "bati668 personal-distributed-computing GitHub"; "serverless snapshot prefetch working set prediction varying inputs REAP FaaSnap"; "serverless snapshot working set input dependent prefetch FaaSnap paper"; "FaaSnap 10.1145/3492321.3524270 Ao Porter Voelker EuroSys 2022"; "github ucsdsysnet faasnap license". Targeted follow-up, not comprehensive search. P237 reinspection plus one new work directly evaluating input shift. Parsed all 370 index entries; no FaaSnap/title/DOI match, 290 populated normalized DOI strings all distinct. Do not count PDF mirrors or artifact separately. FaaSnap: Lixiang Ao, George Porter, Geoffrey M. Voelker, EuroSys 2022, pp. 730–746, DOI 10.1145/3492321.3524270. [Author-hosted conference PDF](https://www.sysnet.ucsd.edu/~voelker/pubs/faasnap-eurosys22.pdf), [DBLP](https://dblp.org/rec/conf/eurosys/AoPV22.html), [conference programme](https://2022.eurosys.org/index.html%40p%3D494.html), [DOI](https://doi.org/10.1145/3492321.3524270). DOI verified in PDF and DBLP; publisher landing page not independently inspected. Inspected sections 3–4 and 6.1–6.5, visually checked zero-based PDF pages 8, 10, 11.

## P237 counterpoint

[REAP PDF](https://ustiugov.github.io/assets/files/REAP_ASPLOS21.pdf), DOI 10.1145/3445814.3446714, Fig. 5 (PDF index 6) and §6.3. For image_rotate the printed figure lists 6,132 common and 1,311 unique pages; for video_processing 8,038 common and 2,527 unique. Common/(common+unique) is 82.38% and 76.08%, respectively, using the plotted counts. This is a symmetric overlap-style descriptive ratio of the published categories, not recall of a first-run predictor, byte traffic or probability of successful recovery. Earlier P237 record retains the inconsistency in the prose's count of lower-reuse functions. Authors conjecture a video aspect-ratio change alters allocation; this is not an isolated causal experiment.

## P371 methods and results

The paper combines prefetch concurrent with VM execution, a host-page-cache-based record, ordered groups, and different mappings for zero and file-backed pages. Section 6.1: authors use AWS c5d.metal (96 vCPU, Xeon Platinum 8275CL 3 GHz, 192 GB RAM, 25 Gbps network, NVMe peak read 1589 MB/s); guests 2 vCPU and 2 GB. This is their platform, not provisioned by PDC. Three synthetic and nine application functions; comparisons include Firecracker lazy snapshots, REAP, FaaSnap and cached snapshots. Relevant file caches dropped before tests. Section 6.3/Fig. 8 varies test input size from 0.25 to 4 times the recording input, changes contents, repeats each condition three times and reports mean/SD. At larger ratios REAP is slower than plain Firecracker for multiple workloads; FaaSnap retains benefits in these tests. No general bound on prediction error or future workloads. No claim of independent test samples.

Section 6.4 Table 3 printed values:

| Function / method | Total time ms | Fetch time ms | Fetch size (source unit M) | Guest pagefault size (M) | Page fault waiting ms |
|---|---:|---:|---:|---:|---:|
| ffmpeg REAP | 1408 | 257 | 201 | 20 | 780 |
| ffmpeg FaaSnap | 1070 | 107 | 146 | 32 | 866 |
| image REAP | 480 | 51 | 22 | 31 | 342 |
| image FaaSnap | 136 | 55 | 88 | 7.2 | 109 |

For image, 480/136=3.53x speedup, with 88/22=4x fetch size. For ffmpeg, 1408/1070=1.32x despite page-fault waiting time increasing (866 vs 780 ms). Fetch and execution overlap, so columns must not be summed as disjoint durations. The table's fetch size is not total network traffic or extra distinct bytes; no conversion of source's M unit assumed. Table 3's particular input ratio and repetition count not established. Figure 8's separate three repetitions cannot be silently assigned to Table 3. No raw results downloaded or reanalyzed.

## PDC interpretation and limitations

RQ2: a faster restore can move more prefetched data, and phase overlap can matter more than a single fault metric. An optimized snapshot baseline is a competing explanation for H2. RQ3: distinguish predictive coverage (required pages already staged) from availability (missing pages retrievable from an independent source). If the predictor misses a required page, but the backing source is reachable, a demand read may recover it; if no equivalent state is reachable and it is not reconstructible, execution may fail. FaaSnap assumes a restorable VM image and external state storage; the implementation section uses host in-memory Redis for external function data. Neither that configuration nor the studied input shifts establish durable user work across arbitrary host loss, smartphone resource limits, or an equivalent knowledge-work task. No new metric, protocol, fixed H3 fixture expansion, or novel method proposed as validated.

[Artifact](https://github.com/ucsdsysnet/faasnap) is publicly listed with MIT license at its top level and build instructions for modified Firecracker and guest kernel, rootfs, daemon and Redis. No pinned artifact revision, transitive licenses, dependency/advisory audit, raw-result provenance or executable feasibility confirmed. No code downloaded or run; no comparator formally adopted. Literature observation only, not an experiment, proof, or independent reproduction.
