# P237 — Restore locality and the first-use accounting boundary

Date: 2026-12-19 JST. Milestone ID: 1 (open). Starting revision: `a50a5bd6505a68d0228962c2b04358a1800ac16c`. Additional spending JPY 0.

## Search and selection

Queries: "serverless snapshot restore REAP reducing cold starts snapshot prefetching ASPLOS 2021 evaluation working set Firecracker paper"; "Firecracker snapshot restore serverless REAP cold start page faults benchmark DOI USENIX"; "Benchmarking Analysis Optimization Serverless Function Snapshots Ustiugov DOI ASPLOS 2021 DBLP". Purposive follow-up to [P236](2026-12-19-p236-keepalive-miss-cost-custody.md), not a comprehensive search. All 236 indexed records screened for title/DOI/author/REAP/vHive matches; none. The preprint arXiv:2101.09355 is the same work, not an extra entry. Other search leads not included.

## Entry 1 — P237

[Original conference-format PDF](https://ustiugov.github.io/assets/files/REAP_ASPLOS21.pdf), [University of Edinburgh](https://www.research.ed.ac.uk/en/publications/benchmarking-analysis-and-optimization-of-serverless-function-sna/), [DBLP](https://dblp.org/rec/conf/asplos/Ustiugov0KBG21.html). DOI 10.1145/3445814.3446714; direct resolver failed. Relevant sections 3–7 and six rendered pages (zero-based 3, 4, 6, 8, 9, 10) inspected.

Methods (§4.1–4.2, §6.1): single worker, Xeon E5-2680 v3, 256 GB RAM, 200 GB SATA3 SSD, Ubuntu 18.04/kernel 4.15; guest one vCPU and 256 MB, no swapping or memory sharing. Nine FunctionBench functions plus helloworld; ten invocations per function in latency characterization, cold host page cache flushed. Independence of samples and confirmatory uncertainty not established. Inputs for large functions reside on same-host S3 service. Worker latency includes request processing but excludes external WAN and full deployment.

Results (§6.2–6.4, Figs. 7–8): helloworld 232 ms baseline versus 60 ms REAP; video_processing 2642 versus 2540 ms. Across selected functions, reported speedup 1.04–9.7x, mean 3.7x. Initial recording adds 15–87% invocation overhead (mean 28%); subsequent starts exploit the trace. Fig. 5 prose names four lower-reuse functions but refers to three; preserve ambiguity rather than silently correcting the source. No raw artifact, source license or build verification.

## PDC interpretation

Compare optimized VM restoration, not merely full eager transfer. A warm runtime and a durable, version-matched checkpoint are different requirements. REAP starts from an existing initialized snapshot and does not demonstrate recovery of a user's changing task or external effects after permanent host loss. Local SSD timings cannot substitute for remote checkpoint retrieval.

For one matched workload, let B be baseline latency, R subsequent optimized latency and C incremental first-record cost, assuming baseline-equivalent first invocation apart from C. Over N invocations, optimized total is B+C+(N-1)R, versus NB. Break-even requires (N-1)(B-R)>C. This is accounting, not a measured experiment. If the recorded working set disappears with each borrowed host, the number of usable reuses may be zero. If a new host retrieves it, count transport, compatibility checks and retention. Do not apply averaged ratios across functions to infer a break-even N. No thresholds, comparator adoption, protocol expansion, scientific novelty claim, proof or experiment.
