# Lease clocks, session expiry and receiver fencing — source review

Date: 2026-12-09 JST. Milestone ID: 1 (open). Starting revision: `8db347cabcdd484e3da85f1cdcc98ca403665749`. Follow-up to [credential reissuance](2026-12-09-credential-reissuance-handoff.md), [receiver fencing](2026-12-05-fencing-receiver-boundary.md), and [offline reservations](2026-12-08-rq3-offline-reservation-and-fencing.md). The latter records already cover Chubby (P106) and etcd; this iteration resolves two deferred primary-paper leads rather than recounting Chubby.

## Search and selection

Queries: "ZooKeeper wait-free coordination for internet-scale systems paper lock ephemeral sequential session expiration evaluation OSDI 2010"; "Gray Cheriton Leases efficient fault-tolerant mechanism distributed file cache consistency 1989 paper clock lease DOI"; "site:usenix.org ZooKeeper wait-free coordination internet-scale systems Hunt 2010 full paper"; "ZooKeeper Hunt Konar Junqueira Reed 2010 dblp DOI". Correct ZooKeeper venue is USENIX ATC 2010. Include directly relevant peer-reviewed proceedings with inspectable method and evaluation sections; compare identities against all 172 indexed titles and DOI fields. Exclude duplicate versions, slides and documentation from counts. Gray/Cheriton's proceedings DOI 10.1145/74850.74870 and serial DOI 10.1145/74851.74870 are treated as one work. No exhaustive search claimed. First Stanford PDF URL failed; archived course mirror of the published paper succeeded. PDF text and selected page images inspected for both works.

## 1. P173 — Leases (SOSP 1989)
https://doi.org/10.1145/74850.74870
https://dblp.org/rec/conf/sosp/GrayC89.html
https://web.stanford.edu/class/archive/cs/cs240/cs240.1076/readings/89-leases.pdf

Sections 2, 3.1–3.2, 5; PDF indices 3 and 6 visually inspected. A time-limited grant controls cached access; the server delays writes until holders approve or their leases lapse. The safety assumptions exclude certain Byzantine failures, particularly clock failures; the paper requires bounded drift at minimum and persistence of server writes through crashes. Too-fast server or too-slow client clocks can violate consistency.

Evaluation: analytic model and trace-driven simulation using a trace of V file-server recompilation on Ethernet-connected MicroVAX II workstations; one client in the trace, so shared-file writes not observed. Table 2: read rate 0.864/s, write rate 0.039/s, propagation 1 ms, processing 0.25 ms, clock allowance 100 ms. Figure 1 and discussion: modeled S=1 and 10-second term cuts consistency traffic to about 10% of zero-term traffic; total server traffic falls by 27% in the stated setting, since consistency originally contributes 30%. Different sharing levels modeled, not measured from a multiclient trace. Not a modern mobile benchmark or a recommended PDC lease duration. No code/license adopted; not reproduced.

## 2. P174 — ZooKeeper (USENIX ATC 2010)
https://www.usenix.org/conference/usenix-atc-10/zookeeper-wait-free-coordination-internet-scale-systems
https://www.usenix.org/legacy/event/atc10/tech/full_papers/Hunt.pdf
https://dblp.org/rec/conf/usenix/HuntKJR10.html

Sections 2, locking recipes, session timeout discussion and 5.1; PDF indices 5 and 9 visually inspected. Ordered state-changing operations and per-client ordering support client-built locks, including session-scoped sequential nodes. Watching the immediate predecessor reduces contention notifications. The server determines session expiry; session cleanup does not cancel already issued external requests. Local reads are not generally linearizable. The coordination service's ordering does not by itself enforce external resource mutation order (PDC interpretation, not a measured result).

Evaluation: 50-machine cluster, dual-core 2.1 GHz Xeon, 4 GB RAM, gigabit Ethernet, two SATA disks; 35 machines emulate 250 clients, each with >=100 asynchronous requests outstanding, 1 KB per operation. Table 1 saturation endpoints: 3-server ensemble 87k reads/s or 21k writes/s; 13-server ensemble 460k reads/s or 8k writes/s, under all-read/all-write conditions respectively. These are not lock-handoff rates or phone-to-edge latency. No software/version/license adoption or reproduction.

## Boundary comparison and unexecuted example

P106 already establishes receiver-side sequencer checking; P173 explains clock assumptions and lease renewal traffic, P174 explains coordination-session expiry. A delayed operation from an expired owner may still reach an independently accessible resource. If a receiver only remembers the last generation it has seen (e.g., 7), a new generation (8) being granted elsewhere does not make that receiver reject generation 7 before it learns of 8. For an exclusive mutation, define the cutoff at a cooperating authoritative resource that atomically advances the generation and validates it with each mutation, or specify equivalent coordination. Stable operation IDs and outcome retention are separate from fencing. A receiver that cannot participate may require a different guarantee or explicitly unresolved external outcomes. This scenario is logical reasoning, not a simulation or a claim of novelty.

Provisional comparison observations: lease-renewal traffic, time until authority is installed at the effect receiver, delayed old-holder effects after that installation, outage duration, and time to useful continuation including reauthorization and reconciliation. Do not equate the coordinator grant timestamp with receiver cutoff or use the 1989 lease duration as a threshold. Existing lease/coordination/fencing combinations are strong prior art and may defeat novelty. H2/H3 relevance only; no change to hypotheses, baseline, evaluation criteria or milestone. No new experiment or formal proof.
