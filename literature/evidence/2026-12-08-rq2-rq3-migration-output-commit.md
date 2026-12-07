# RQ2/RQ3 literature evidence: migration commitment and output commitment

2026-12-08 JST. Milestone 1. Search strings: "virtual machine migration source remains until destination acknowledges commit live migration Clark 2005 USENIX"; "Remus high availability asynchronous virtual machine replication output commit checkpoint USENIX 2008"; "Clark Live Migration of Virtual Machines 2005 DOI Cully Remus 2008 DOI ACM"; exact-title DOI follow-ups. Include peer-reviewed primary work with directly relevant state-transfer/failure semantics and inspect published HTML. Match title and author/year against all 149 indexed works; neither title was indexed. Conference landing pages and alternative copies are not separate works. No systematic database-wide completeness claim.

## 1. P150

[USENIX metadata](https://www.usenix.org/conference/nsdi-05/live-migration-virtual-machines), [full text](https://www.usenix.org/legacy/event/nsdi05/tech/full_papers/clark/clark_html/). Section 3 stages 0–5 explain the transactional migration and explicitly assume a stable source until commitment. Section 6.1 describes identical Dell PE-2650 hosts (2 GB, gigabit, network storage), and 6.3–6.5 report the workload-specific durations recorded in [P150](../papers/p150-live-vm-migration-2005.md). Section 7 discusses WAN and local-disk limitations. DOI absent from publisher BibTeX; a secondary bibliographic record lists 10.5555/1251203.1251223 but primary confirmation unavailable, so leave null.

## 2. P151

[USENIX metadata](https://www.usenix.org/conference/nsdi-08/remus-high-availability-asynchronous-virtual-machine-replication), [full text](https://static.usenix.org/event/nsdi08/tech/full_papers/cully/cully_html/). Sections 2.1–2.2 describe the checkpoint/output protocol; 2.5 distinguishes receipt in RAM from disk application; 2.6 explicitly lacks partition fencing if both protection paths fail. Sections 3.1–3.3 describe commodity server hardware, fault injection, compilation and networking costs. See [P151](../papers/p151-remus-2008.md). DOI unconfirmed. Reported data are source results, not a reproduction; two repeats per phase are not evidence of general failure probabilities. Both papers' original software availability, license and modern build feasibility remain unverified.

## Interpretation

A handoff ACK is not necessarily a durable storage ACK; an ACK that is sufficient under a single-host failure model may be insufficient for reboot or partition. Remus establishes strong counterevidence against novelty claims based only on checkpoint-before-output; Clark establishes counterevidence against novelty claims based only on keeping the source until migration commitment. Compare recovery semantics and equivalent costs against these families before selecting a scientific baseline. See [provisional gap](../research_gaps/2026-12-08-rq3-acknowledgement-boundaries.md). No experiment, formal verification, or implementation adoption.
