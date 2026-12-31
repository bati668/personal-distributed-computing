# P353 — SessionStore: reconciliation is not necessarily recoverable work

Date: 2027-01-01 JST. Milestone ID: 1 (open). Starting revision: 858f57a4036b9d78810a3e9c8a184b2b9a4b7f31. Additional spending JPY 0.

## Search and selection

Known-item and exploratory public searches: "edge computing session migration reuse"; "\"Towards Session Consistency for the Edge\" Mortazavi DOI"; "\"SessionStore: A Session-Aware Datastore for the Edge\" 2020 Mortazavi". Not an exhaustive search; no retrieval denominator. The 2018 [HotEdge workshop precursor](https://www.usenix.org/conference/hotedge18/workshop-program) was treated conservatively as the same research lineage, not a second counted work. The pinned index had no SessionStore, Mortazavi, PathStore or matching DOI entry. Evidence and memory filenames inspected for related records; CESSNA already indexed as P279 and not re-added. No claim of exhaustive semantic deduplication. Include the more developed ICFEC 2020 paper because it directly studies session mobility and partial state transfer.

## Primary-source extraction

[Proceedings PDF](https://www.cs.toronto.edu/~mortazavi/papers/Sessionstore_Mortazavi.pdf), DOI [10.1109/ICFEC50348.2020.00014](https://doi.org/10.1109/ICFEC50348.2020.00014), [author publication list](https://www.cs.toronto.edu/~mortazavi/). Relevant text inspected; images of printed pp. 65–66 (sections V.C, VI and Table III) successfully inspected via author copy after screenshot access failed for the institutional mirror. DOI printed in paper; DOI registry resolution not independently checked. Source code and license not inspected.

The storage layer tracks read and write queries associated with each session, then reconciles affected rows when changing replicas; the root is persistent and lower tiers hold partial replicas. Section V.C describes interrupted migration: missing rows must await source recovery, or the application may abandon the session.

Section VI: emulated hierarchical deployment on separate 8-core, 16 GB machines, 1 Gbps links, default two-way delays 2 and 20 ms on the respective layers. Java RUBBoS discussion board with 100 emulated clients, 2,203 queries; 100 migration observations (one per client), not independently established samples. Three workloads: ordinary comments or additional 10/100 KB per row. Table III, 100 KB condition, cold e1 to e3: full reconciliation 220.3 MB and 10.7 s mean; session-aware 24.32 MB and 1.09 s. In sibling e1 to e2 without other users, Table III gives 13.1 KB and 20.8 ms in that condition; later accesses may fetch from the parent. With 100 existing destination users, 10.7 MB and 153 ms. Different placements and deferred costs preclude treating those columns as equivalent cold transfers.

## Interpretation (PDC inference, untested)

Selective session state transfer is established prior art; reduction of transferred bytes alone is not novel. A cheap handoff may shift required work to later reads. A source-dependent reactive protocol also need not preserve a user's work after permanent source loss. Distinguish (a) normal switching with live source, (b) deferred retrieval with reachable parent, (c) permanent loss of every remote holder before synchronization. For future RQ2 work, report bytes and time through equivalent useful task continuation, including subsequent required reads and preparation; for RQ3, distinguish session consistency from durable carried-device recovery. This is a bounded measurement concern, not a new acceptance gate, proof, or amendment to the minimal H3 fixture. SessionStore's server-side discussion-board workload is not a VM migration comparison, AR/phone benchmark or all-source-loss local editing experiment. No claim that PDC outperforms it.

No execution, baseline selection, license approval, promotion or protocol amendment. Raw source experiment data not independently analyzed.
