# P249 — Wasm-R3 replay coverage and cost denominator

Date: 2026-12-22 JST. Milestone ID: 1 (open). Starting revision: `65b8080a03aa679937a16f435f9ae94511252dae`. Additional spending JPY 0. Literature screening and artifact documentation review only.

## Search and identity

Queries: "rr lightweight user-space record replay OSDI 2017 Engineering Record And Replay For Deployability log size replay performance paper"; "WebAssembly record replay deterministic execution trace size replay performance paper wasm time travel debugging"; "Wasm-R3 github record reduce replay artifact license wasm-r3 github". Targeted search, not an exhaustive systematic retrieval. Include the directly relevant peer-reviewed Wasm-specific approach; native rr is not screened in this iteration. DOI 10.1145/3689787, author-hosted publication-format PDF, institutional publication record dated 2024-10-08 and conference listing agree. Index at starting revision contains no matching DOI, title, Wasm-R3 or arXiv:2409.00708 identity; targeted evidence and memory filenames also contain no match. Count preprint and proceedings version once. Existing RQ2 Wasmtime 52 and WASI async reviews are distinct; do not claim exhaustive semantic deduplication of every historical narrative.

Sources (accessed 2026-12-22 JST):
- https://dlehmann.eu/publications/Wasm-R3-oopsla2024.pdf
- https://pure.kaist.ac.kr/en/publications/wasm-r3-record-reduce-replay-for-realistic-and-standalone-webasse/
- https://2024.splashcon.org/details/splash-2024-oopsla/130/Wasm-R3-Record-Reduce-Replay-for-Realistic-and-Standalone-WebAssembly-Benchmarks
- https://doi.org/10.1145/3689787
- https://github.com/sola-st/wasm-r3/tree/edf50faf0048a01bd43a55ad2938fa01afa246fc

## 1. Method and observed publication results

Sections 3, 5.1–5.5 and 6; relevant PDF text and rendered pages 16–19 and 21 (article page numbers) inspected. The method instruments Wasm to capture host-visible boundary interactions, eliminates redundant events, and builds standalone modules that emulate the recorded interactions. The accuracy oracle compares recording and replay traces; it does not verify future user actions, live external effects, or durable recovery after host disappearance.

The authors select 43 web application targets after exclusions (authentication, automation, network download and other issues); automated Playwright interactions against live sites. Single Ubuntu 22.04.1 machine, i9-13900k P-cores only, 192 GB DRAM, performance governor; Chromium 123.0.6312.4 recording, browser and standalone Wasm engines for replay. Ten measurements per target for performance and replay optimization, with one failed fib recording omitted and one workload excluded from record overhead measurement (WebGL). This is not a phone, ARM or WAN migration benchmark.

- Table 2 and section 5.2: 27/43 accurate replay benchmarks (62.79% descriptive coverage); 16/43 failures (37.21%), comprising five tool limitations, four dependency limitations and seven unresolved failures. All 27 retained benchmarks run on the six tested engines and their tested tiers; portability is conditional on successful benchmark construction (27/27), not evidence of 100% coverage across the initial set or arbitrary applications. The one ML target onnxjs is not marked successful in Table 2.
- Fig. 9 and section 5.3.1: instrumented Chromium renderer CPU cycles versus uninstrumented: median 3.79x, geometric mean 3.40x, on 26 retained targets. UI automation may produce different work across runs; CPU cycles are not elapsed latency, energy or migration overhead. No confidence interval or causal effect inferred here.
- Table 3 and section 5.4: geometric mean retained event-count fraction 0.47%, i.e. 99.53% reduction in event count, not bytes. The fib row retains 24 of 4,912,039,416 events; this says nothing about time required to rerun those recursive computations.
- Section 5.5: replay binary size reduction 9.98% from memory-write merge optimization; denominator is the replay binary without that optimization, not a whole VM or original task state. The 99.53% event reduction cannot be substituted for this figure or for transferred bytes. Section 6 notes historical SIMD/thread limitations; not a claim about current library support.

## Artifact and feasibility

The public repository README on main describes MIT licensing and identifies OOPSLA_2024 as the paper artifact. Resolved that branch to edf50faf0048a01bd43a55ad2938fa01afa246fc at access time; pinned README and package.json retrieved. The pinned root listing lacks LICENSE and a direct LICENSE lookup returns 404, despite the paper's MIT statement. Exact-version and transitive licenses are not cleared. The artifact README describes Linux x86-64 as the confirmed evaluation environment, Docker and optional additional capability for hardware-counter measurement; build scripts require Rust/Cargo, wasm-pack, Wasabi and Binaryen. No Docker, Cargo or bubblewrap on current PATH; no dependency install, container launch, privilege change or candidate run. Do not follow the artifact's privileged container example on this host. Source revision is an artifact-branch tip, not independently proven to have generated each published figure.

## RQ2 interpretation (untested)

The key increment over the previous Wasmtime review is empirical coverage and cost of a portable *historical* replay artifact. Distinguish (a) trace construction success, (b) portability conditional on construction, (c) continuation of a live task with new inputs after loss of its original host. Neither (a) nor (b) establishes (c).

For a serial illustrative accounting model, let D be extra recording and preparation time, L serialized log plus required code/dependencies not already present, B effective byte/s, and R re-execution and semantic verification time; C = D + L/B + R. A smaller event count has no implication for C without serialized bytes and all time terms. If a retained trace represents a long deterministic prefix, reducing the log need not reduce re-execution of that prefix. Compare to a relevant complete migration path using the same task and preparation accounting. This is an interpretation, not a new evaluation threshold, experiment or novelty claim. Existing external-state recovery limitations remain; a portable replay benchmark is a possible future positive control only, subject to license, isolation and protocol approval. No new H3 requirements or selected baseline.
