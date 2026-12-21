# P251 — Kappa: A Programming Framework for Serverless Computing

Wen Zhang, Vivian Fang, Aurojit Panda, Scott Shenker. ACM SoCC 2020 (October 19–21), pp. 328–343. DOI: [10.1145/3419111.3421277](https://doi.org/10.1145/3419111.3421277).

Screened 2026-12-22 JST for RQ2/H2 and secondarily RQ3/H3. Publication-format author-hosted [paper](https://people.eecs.berkeley.edu/~zhangwen/papers/kappa.pdf), relevant sections 3.1–3.4, 4, 5.1–5.3, 6 and 7.1; rendered PDF pages 334–336 inspected. [DBLP proceedings](https://dblp.org/db/conf/cloud/socc2020.html) confirms bibliographic identity. Targeted inclusion: explicit continuation/checkpoint method and measured restart of short-lived workers. Not a systematic search expansion or independently reproduced result.

The compiler captures live variables and continuation functions at instrumented pause points, allowing restart on another function invocation. The prototype relies on a coordinator, durable checkpoint storage and compatible application code. The paper's checkpoint and spawn latencies are not complete source-loss recovery measurements. External service effects are explicitly not guaranteed once-only under coordinator failure. No dedicated standby worker is described for each task, but shared long-lived infrastructure is present.

See [evidence](../evidence/2026-12-22-p251-kappa-restart-control-plane-boundary.md) for methods, measured conditions, limitations and the provisional gap. Public artifact exists; [BSD-2-Clause license](https://github.com/NetSys/kappa/blob/de1ab3393d1e6358f66427645c77833d4dc99693/LICENSE) checked at the pinned repository HEAD. Exact experiment revision, dependencies, build and execution not verified. Not an adopted comparator.
