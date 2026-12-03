# Retry boundaries and edge virtual desktops — 2026-12-03

Milestone ID: 1. Starting revision: `44733c6c83a5eee31831641572d9eb0bcc03a7f7`. Search date: 2026-12-03. Four distinct peer-reviewed works with relevant sections inspected; no project experiment or reproduction.

## Search protocol

Targeted public web queries (not exhaustive):
- RIFL implementing linearizability at large scale low latency RPC exactly once Lee Ousterhout SOSP 2015
- Olive exactly once fault tolerance remote execution edge mobile systems Olive OSDI application
- Boki stateful serverless shared logs SOSP 2021 paper
- edge VDI virtual desktop infrastructure edge computing mobility latency paper
- Edge Computing for Legacy Applications Satyanarayanan Eiszler 2020 DOI

Include primary papers with mechanisms and reported experimental conditions relevant to RQ2/RQ3 or interactive remote work. Deduplicate by canonical title/DOI and publication version. The EdgeVDI article extends earlier VM Handoff work (P012); count the distinct article with VDI applications, not the underlying handoff experiments as new independent evidence. Carry/Find and SEC 2025 access leads remain deferred from the preceding pass; not retried here. Sources were read and selected figures visually inspected. No artifact code executed.

## Entry 1 — RIFL (P028)

[Published paper](https://web.stanford.edu/~ouster/cgi-bin/papers/rifl.pdf), DOI 10.1145/2815400.2815416 on first page. Sections 3, 7 and 9; Fig. 7/Table 1 visually inspected. Request identity and durable completion information travel with the affected object. A lease prevents old retries after cleanup, but a client that loses state can no longer know the outcome; section 9 also identifies the end-to-end problem when intermediate servers fail. Reported experiment: sequential 100-byte writes, one client, four-server RAMCloud cluster with triple replication, InfiniBand, one million writes. Median about 14.0 vs 13.5 microseconds; log cleaning disabled. Not a mobile or inter-provider result. The ultimate-client ambiguity is already explicit prior art; exposing ambiguity alone is not novel.

## Entry 2 — Olive (P029)

[USENIX OSDI proceedings](https://www.usenix.org/conference/osdi16/technical-sessions/presentation/setty) and [paper](https://www.microsoft.com/en-us/research/wp-content/uploads/2016/10/olive.pdf). Proceedings BibTeX supplies no DOI. Sections 3.1 and 5.1–5.3, Fig. 3 visually inspected. An intent is deterministic and bounded, using storage-based recovery. Measurements used Azure Table Storage and a colocated G3 VM (8 cores, 112 GB RAM, Windows Server 2012 R2); reported averages of at least 1,000 measurements with 95% confidence intervals. Single-operation logging has substantial overhead (Fig. 9); batching amortizes overhead (Fig. 10). Comparisons with raw storage do not provide equivalent recovery guarantees. No proof here of offline completion across unavailable storage authorities.

## Entry 3 — Boki (P030)

[Published paper](https://www.cs.utexas.edu/~witchel/pubs/jia21sosp-boki.pdf), DOI 10.1145/3477132.3483541, first page visually inspected; sections 2 and 7. Boki orders shared records through a separate metadata log. BokiFlow adapts Beldi techniques to shared logs. Evaluation uses EC2 c5d instances, Ubuntu 20.04, roughly 107 microseconds inter-VM RTT, three-way replication. In section 7.2, Beldi is ported to the same Nightcore runtime; both use DynamoDB for user data, but Boki also has three log-storage nodes. Movie workload at 200 requests/s: reported median 26 vs 121 ms. The setup does not represent WAN partitions or phone power costs. Artifact repository is a lead, not an adopted or executed baseline.

## Entry 4 — EdgeVDI (P031)

[Accepted article](https://elijah.cs.cmu.edu/DOCS/satya2020-edgevdi.pdf) and [project publication page](https://openedgecomputing.org/edge-computing-for-legacy-applications/index.html). DOI 10.1109/MPRV.2020.3026229 from bibliographic catalogue metadata, not checked against the publisher. Article content identified as final except pagination. Fig. 3 and the handoff description visually inspected; also inspected distributed-data experiment. It begins RDP at the available VM and migrates execution in the background using compression, deduplication and iterative dirty-state transfer. In the weather workload, data of 3.6 GB per site are accessed by NFS; baseline WAN 200 ms RTT and 20 Mb/s. The authors report one-quarter total runtime for VM movement despite about 12 GB of dirty state. This is a workload-specific comparison against a stationary VM, not against an optimized application checkpoint or disconnected phone. Earlier VM Handoff mechanisms overlap P012; no double counting of those experimental results as independent replications.

## Synthesis

RIFL is direct counterevidence to treating ambiguous outcomes after lost client state as a new discovery. Olive and Boki constrain claims about portable logs and exactly-once semantics when storage remains reachable. EdgeVDI is a stronger conceptual comparator than a stationary cloud desktop for H2. See [gap analysis](../research_gaps/2026-12-03-retry-and-edgevdi-gaps.md). Source results are not PDC measurements. Screened distinct works: 27 -> 31; mixed depth, not milestone closure. Zero additional spending.
