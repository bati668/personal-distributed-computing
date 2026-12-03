# Cross-provider mobility and offline authority — 2026-12-04

Milestone ID: 1. Starting revision: `ba8fb501919d2d08d1832a616baa15a7d70395be`. Three newly screened distinct works; 53 cumulative. Access date 2026-12-04 JST. Bounded search, not exhaustive.

## Search and selection

Queries: "Supercloud live migration across clouds Jia Cornell supercloud paper evaluation"; "mobile computing checkpoint migration smartphone process state cross device mobile checkpointing paper MobiSys"; "offline authentication decentralized authorization disconnected operation mobile capability credentials paper distributed systems"; "smartphone mobile application migration checkpoint user device systems MobiSys Flux Capacitor Cells application state migration mobile". Included peer-reviewed work directly relevant to RQ2/RQ3 with accessible method and results. Deduplicated title, DOI and work identity against the 50-entry index. The extended Supercloud journal version was not counted separately. The offline mobile SSI paper (10.1016/j.comnet.2022.109434) was a lead but the DOI landing page failed to open; not counted in this pass. No full inspection of other leads.

## 1. P051 — Follow the Sun through the Clouds: Application Migration for Geographically Shifting Workloads

SoCC 2016; DOI 10.1145/2987550.2987561. [Paper record](../papers/p051-supercloud-follow-sun-2016.md).

Sections 4–5 and Figures 4–6: nested VMs, overlay networking and coordinated storage enable inter-provider live migration. A three-node ZooKeeper experiment used Virginia/Taiwan cloud regions and a week-long MSN workload trace replayed 30 times faster than real time; a Cassandra cluster moved from Amazon Virginia to Google Taiwan with roughly five seconds of service interruption. Migration costs are not accelerated in the trace, and nested virtualization imposes overhead. The original host and storage/network infrastructure cooperate; this is not recovery after simultaneous loss of the source and its control plane.

Primary sources: [1](https://doi.org/10.1145/2987550.2987561), [2](https://www.cs.cornell.edu/~weijia/papers/p141-shen.pdf).

## 2. P052 — Flux: Multi-Surface Computing in Android

EuroSys 2015; DOI 10.1145/2741948.2741955. [Paper record](../papers/p052-flux-android-migration-2015.md).

Sections 3–4: selective recording and adaptive replay reconstruct device-dependent services around a CRIU-based Android checkpoint. On AOSP 4.4.2, four paired Nexus devices over campus Wi-Fi supported 16 of 18 chosen apps across four device pairings. Multiprocess Facebook and persistent-EGL Subway Surfers failed. Successful migrations averaged 7.88 s including preparation and transfer; transfer accounted for more than half on average. APK pairing/preparation, old Android modifications and source availability limit generalization. Distinct work from the 2023 serverless Flux already indexed as P026.

Primary sources: [1](https://doi.org/10.1145/2741948.2741955), [2](https://people.cs.vt.edu/djwillia/papers/eurosys15-flux.pdf), [3](https://research.ibm.com/publications/flux-multi-surface-computing-in-android).

## 3. P053 — Authorization That Survives Disconnection: Capability-Based Security and Portable Evidence for the Cloud-Fog-Edge Continuum

Future Internet 18(11), 598 (2 November 2026); DOI 10.3390/fi18110598. [Paper record](../papers/p053-offline-capability-authority-2026.md).

Sections 5–7, Tables 5–7: local verification of attenuated capability chains and hash-linked decision evidence. Three Raspberry Pi boards ran 10,000 verification iterations per depth after warmup; depth-six medians ranged from 1.96 to 3.84 ms. A separate simulation (10,000 trials/grid point; uniform independent remaining token lifetime and revocation time) reports, for a 66-minute outage and eight-hour credential lifetime, availability 0.934 and 32.3 minutes mean exposure conditional on still-valid revocation; a 15-minute epoch raises that exposure to 39.2 minutes in the modeled variant. Cached credentials of the same lifetime share the basic availability/exposure tradeoff. Device verifier and attested fog verifier were specified rather than implemented; no end-to-end personal-task or compromised-host recovery result.

Primary sources: [1](https://doi.org/10.3390/fi18110598), [2](https://www.mdpi.com/1999-5903/18/11/598).

Supercloud figures and Flux migration plots were visually inspected alongside extracted text; the 2026 authorization article was read as publisher HTML. No PDC experiment, reproduction or proof execution. See [provisional gap](../research_gaps/2026-12-04-mobility-and-offline-authority-gaps.md).
