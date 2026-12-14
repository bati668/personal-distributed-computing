# P206 — sticky availability and transactional visibility

Date: 2026-12-15 JST. Milestone ID: 1 (open). Starting revision: `f309e426852e0ec568f16064c334e745cd492764`. Additional spending: JPY 0.

## Search and inclusion

Queries: "Highly Available Transactions Virtues and Limitations Bailis VLDB session guarantees transactions partition availability DOI PDF"; "10.14778/2732232.2732237 ACM Highly Available Transactions". Targeted known-item search, not exhaustive retrieval. Include the distinct peer-reviewed work for its transaction-level extension of session guarantees and measured cost of visibility. All 205 indexed DOI/title identities checked using normalized strings; no match. The HotOS precursor and extended arXiv version are not counted separately. P060, P155 and P181 notes and P181 evidence consulted to avoid restating their gaps as new.

## Entry 1 — P206

PVLDB 7(3), 181–192 (November 2013; VLDB 2014 presentation). DOI 10.14778/2732232.2732237; DBLP and publication metadata agree. Sources:
- https://doi.org/10.14778/2732232.2732237
- https://www.vldb.org/pvldb/vol7/p181-bailis.pdf
- https://amplab.cs.berkeley.edu/publication/highly-available-transactions-virtues-and-limitations/
- https://dblp.org/rec/journals/pvldb/BailisDFGHS13.html
- https://vldb.org/2014/program/lib/FullProgram.html

Published PDF sections 4–5.3 and 6.2–6.3 inspected, with PDF page images 5–9 (zero-based) checked including Table 3 and Figures 3–6. PDF's printed publication date is 2013; conference listing is 2014. Paper license is CC BY-NC-ND 3.0, not a verified implementation license; no adoption.

Under the source's replica-availability and transaction model, a commit or internal abort must eventually be possible. Sticky availability adds access to a replica with session context. The source's §5.1.3 gives the partitioned-replica counterexample for read-your-writes; causal consistency and PRAM also need stickiness in this model. §5.2 identifies guarantees unavailable under arbitrary partitions, including general snapshot isolation and serializability. Distinguish these from weaker cut-isolation definitions. MAV (§5.1.2) uses version metadata and delayed exposure to preserve transaction visibility; responsiveness does not mean that newly committed data become immediately visible everywhere.

Section 6.3 prototype: Java, Thrift, LevelDB with synchronous disk writes; MAV also uses a durable WAL. Five EC2 m1.xlarge servers per cluster by default, clients affinitized to their local cluster; YCSB 50/50 read/write, groups of eight operations, 100,000 uniformly accessed keys, 1 KB values, 180 seconds per configuration. In the two-cluster WAN setup the master comparator averages about 300 ms per transaction; at five clusters nearly 800 ms. In the five-cluster test MAV peaks at roughly half the eventual-consistency throughput; the authors associate this with anti-entropy, GC and I/O overhead. Figure 4 varies transaction length from 1 to 128 operations and shows a decreasing MAV throughput relative to eventual consistency. No repetition count or confidence interval identified in the inspected experimental section. Master implements single-key linearizability, not full transactional serializability; the authors omit their slower two-phase-locking results. No matched-semantics performance claim, current network prediction, actual smartphone handoff, end-user workload, or reproduced measurement is supported by these results. Figure 3B's geographical label and surrounding prose do not fully agree on region naming; avoid relying on its exact endpoint pair.

## PDC interpretation — illustrative, unexecuted

P181 already establishes the need for both a session frontier and reachable data. P206 adds a useful distinction: an available replica may return a consistent but older transaction view; availability of the response, visibility of a multi-item update, and useful task continuation are not interchangeable.

Consider an AI producing a document and a matching review manifest in a single logical update. A phone that obtains only one component must not present a mismatched pair as a completed review. A transactionally visible pair from an earlier version may be valid as historical output but must not be mistaken for the just-completed task. A carried cache holding both components and their version binding can support bounded offline review, assuming durable intact custody, while an absent component must remain pending. The example neither refutes MAV nor establishes a new theorem: the original model already addresses atomic visibility, and a phone with a cache changes the availability assumptions.

Competing explanation: existing atomic visibility, session-aware replication and ordinary versioned manifests/local-first storage suffice. A later comparison could log response availability, correct-version completeness, visibility lag, transfer and local retention costs separately, under same-replica and forced-replica-change conditions; this is a candidate observation, not a selected baseline, threshold, protocol, or evaluation modification. See [P181](2026-12-10-p181-session-state-and-device-handoff.md), [P060](../papers/p060-invariant-confluence-2014.md), [P155](../papers/p155-conloc-2025.md). No new gap claimed. No execution, independent proof check, reproduction, or promotion.
