# Fencing and receiver boundary — source review

2026-12-05 JST. Milestone ID: 1. Starting revision: `a050d65565e09f50985cc6dac980dd4fc6a11ccb`. Bounded extension of [workflow identity](2026-12-05-workflow-identity-lifecycle.md). Searches: `Chubby lock service sequencer lock delay Burrows 2006 fencing token stale client Google paper`; `Gray Cheriton leases distributed file cache consistency 1989 DOI ACM`; `ZooKeeper wait-free coordination internet-scale systems 2010 session expiry lock paper`; `etcd lock API lease transaction revision protects external resources fencing etcd documentation`; `The Chubby lock service for loosely-coupled distributed systems DOI dblp 2006`. Include directly relevant primary paper with inspectable methods/operating conditions; documentation separately. Exclude duplicate versions and ancillary search leads (Gray and ZooKeeper deferred, not method-reviewed). No exhaustive database search claimed.

## 1. P106 — Chubby (2006)

Publisher HTML inspected, sections 2.1, 2.2, 2.4, 4.1, 5. Proceedings and author institution confirm identity; DBLP lists no DOI. https://www.usenix.org/legacy/event/osdi06/tech/full_papers/burrows/burrows_html/

https://www.usenix.org/conference/osdi-06/chubby-lock-service-loosely-coupled-distributed-systems

https://research.google/pubs/the-chubby-lock-service-for-loosely-coupled-distributed-systems/

https://dblp.org/rec/conf/osdi/Burrows06.html

The lock service is advisory. Recipients need to check a lock generation/sequencer; merely obtaining a lease does not constrain an independently reachable external resource. The reported lock-delay option mitigates ordinary delays but is not a substitute for receiver validation. Section 4.1 describes a production snapshot (10-minute RPC-rate window): 22k direct and 32k proxied clients, about 1–2k RPC/s, and a 14-second observed failover. A separate observational sample spans 700 cell-days, excludes data-center shutdown maintenance and records 61 outages. Typical cells use five replicas, needing a majority. These are author's operational measurements, not controlled phone/edge experiments; no PDC reproduction. No unconditional cross-service exactly-once guarantee inferred.

## 2. etcd v3.6 official documentation (not counted as papers)

- https://etcd.io/docs/v3.6/learning/why/ — Notes on the usage of lock and lease, version validation and external resources.
- https://etcd.io/docs/v3.6/learning/api_guarantees/ — KV durability and ordering, watch limitations, lease API and ambiguous completion.
- https://etcd.io/docs/v3.4/dev-guide/api_concurrency_reference_v3/ — lock ownership key and transactions protecting etcd updates.
- https://github.com/etcd-io/etcd/blob/main/contrib/lock/README.md — example illustrating expired lease and resource-side validation; README inspected, not run or adopted.

The documented protection for etcd keys relies on conditional updates, not a lease alone. External resources need compatible version checking. An etcd revision is ordered within its own KV history; do not assume independent clusters provide one global monotonic sequence. A timeout may leave the client uncertain about commitment; watch delivery is not linearizable. No software installation, license audit or reproduction. These docs are not empirical evidence of PDC performance.
