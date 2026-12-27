# P309 — MobiCOP: delayed local fallback versus result return

Date: 2026-12-28 JST. Milestone ID: 1 (open). Starting revision: `96bb457e2eebf023db013d45b98e75651accfbfe`. Additional spending JPY 0. Literature inspection, not an executed experiment.

## Search and identity

Queries: Sanabria mobile code offloading unpredictable environments; "10.1109/ACCESS.2023.3292887" pdf dataset github; "An Empirical Study of Mobile Code Offloading in Unpredictable Environments" filetype:pdf; Pablo Sanabria MobiCOP Android offloading empirical dataset source github; MobiCOP github Benedetto Sanabria code offloading android. Search and access date 2026-12-28 JST. Targeted follow-up, not a systematic retrieval denominator.

The 2023 field-study lead remains unindexed: publisher returned a JavaScript robot challenge; DOI and DBLP record direct opens failed; institutional abstract and bibliographic listings available, no verified methods or artifact/data. See [preceding evidence](2026-12-28-field-offloading-network-diagnosis-boundary.md). Related work by overlapping authors is not evidence that the two papers used the same implementation or measurements.

## 1. P309 — published source

Benedetto et al., Wireless Communications and Mobile Computing (2018), article 8715294, published 2018-01-09. DOI 10.1155/2018/8715294. [Publisher HTML](https://onlinelibrary.wiley.com/doi/10.1155/2018/8715294) sections 3.2–3.3, decision engine and 4–4.2 (including prose accompanying figures 5–6 and table 2) inspected; no PDF analyzed or figure values digitized. [Institutional metadata](https://www.ing.uc.cl/publicaciones/mobicop-a-scalable-and-reliable-mobile-code-offloading-solution/). No matching DOI/title/author name or MobiCOP identity in the pinned index; directory-name checks found no MobiCOP record. Not an exhaustive semantic audit. A 2017 conference antecedent was found via institutional abstract and is not registered separately here.

Mechanism: explicit task inputs, learned placement estimates, resumable transfers, asynchronous return and timeout-triggered local execution; optional parallel execution and cold-start parallelism. Server runtime is preinstalled and assumes a cloud messaging service. Mid-task synchronization is outside the design.

Evaluation: Lenovo A319 (512 MB), Galaxy S5 (2 GB), AWS m4.xlarge/Android 6, Wi-Fi/3G, Monsoon power monitor. N-Queens (N=14), chess (8 plies), Mandelbrot (3000 x 3000), and video conversion (48 s, 4.5 MB). Unstable-link proxy experiment used 1% failure per 10 KB, selected N-Queens and video. High-end-device Mandelbrot is a counterexample to a universal benefit: output transfer can outweigh the computation advantage even under stable connectivity. No verified per-condition raw observations, repetition count, uncertainty estimate or exact artifact revision; no source-code license established. The reported scalability protocol has an internal unit inconsistency (6/minute in setup vs 6/second in narrative); do not use that scenario as a precise replication input without clarification.

## PDC interpretation and limitations

The prior work already implements both reactive fallback and speculative duplicate execution. Novelty cannot rest on either feature alone. For a deterministic, side-effect-free task, if the remote result is unavailable until timeout, reactive completion includes elapsed waiting and local compute, whereas concurrent execution can return the first usable result at additional resource cost. This is conditional reasoning, not measured PDC latency. If local memory cannot accommodate the task, neither policy guarantees local completion. For stateful tasks, returning the first result is insufficient without correctness and external-effect semantics. No evidence here establishes survival of borrowed-host disappearance, independent durable custody, equal-quality AI outputs, or exactly-once effects.

For later RQ2/RQ3 protocol review distinguish remote execution completed, result available on the carried device, local fallback initiated, and recoverable useful completion. The existing H3 fixed-version proposal remains unchanged. This is a prior-art boundary, not a new criterion, baseline or novelty claim. Do not start the original cloud setup or adopt any license. No scientific experiment or independent replication.
