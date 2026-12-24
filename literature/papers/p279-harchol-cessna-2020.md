# P279 — Making Edge-Computing Resilient

Harchol, Mushtaq, Fang, McCauley, Panda and Shenker. ACM SoCC 2020, pp. 253–266, October 19–21. DOI [10.1145/3419111.3421278](https://doi.org/10.1145/3419111.3421278). Reviewed 2026-12-25 JST. [Author-hosted conference-format PDF](https://cs.nyu.edu/~apanda/assets/papers/cessna-socc2020.pdf); [evidence](../evidence/2026-12-25-p279-cessna-recovery-boundary.md).

- Method: CESSNA combines session-specific checkpoints with ordered replay of messages and nondeterministic events to recover an edge process with surviving clients and servers.
- Evidence: sections 4.3 and 7.2 and figures 4–6 inspected. In the authors' crash-injection microbenchmark, local recovery with a hot backup was reported as 21 ms for container isolation and 0.71 ms for software isolation (medians); local restore of 10 MB without hot backup was 585 ms and 46 ms respectively. These are source measurements, not PDC measurements.
- Limits: application API and language requirements differ; the video case does not replay camera inputs. Session-level output consistency is not a proof of arbitrary external side-effect semantics, simultaneous endpoint failure recovery, or disconnected operation. Artifact/code license, raw data, sample counts and publisher-byte equivalence not verified.
- Relevance: direct RQ2 counterexample to novelty claims based solely on session checkpoint/replay and host-failure recovery; candidate comparison family only, no adoption or independent reproduction. The 2019 Berkeley technical report is an earlier version, not a separate counted work.
