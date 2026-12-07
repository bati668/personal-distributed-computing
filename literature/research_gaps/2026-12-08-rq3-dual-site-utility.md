# RQ3 provisional comparison dimension: availability-conditioned utility

Date: 2026-12-08 JST. [Source review](../evidence/2026-12-08-rq3-incremental-decremental.md). Not a new acceptance criterion or novelty claim.

The P149 additive partition model h(S)+g(E\S) can describe a planned transition with mutually exclusive allocations and independent utilities. For PDC, distinguish connected utility, durable local recovery utility after permanent source loss, and authoritative external effects. A task duplicated at both sites must not be counted twice if the metric is unique useful work; a task spanning both sites can be usable when connected but unusable after source loss. These are semantic distinctions, not measured results.

Illustrative example: a document and compatible runtime are both present on a borrowed host. Only the document has reached the phone. With source reachable, the task may continue remotely. After permanent source loss, a local edit is possible only if a compatible runtime is also available (or an equivalent alternate recovery path exists). A byte-count or old-plus-new availability metric alone would not establish post-loss task continuation. The assumption about runtime availability must be explicitly disclosed.

Future falsification: compare an existing migration/replication method that preserves source state until durable destination acknowledgement with a local-fallback candidate on matched task semantics, preparation costs and source-loss traces. If existing mechanisms achieve the same recoverable outcomes and cost, the proposed gap narrows. Compare fixed-budget and resource-augmented policies separately; extra prepositioned bytes or bandwidth must not be hidden. No baseline selected, no threshold set, no hypothesis revised.
