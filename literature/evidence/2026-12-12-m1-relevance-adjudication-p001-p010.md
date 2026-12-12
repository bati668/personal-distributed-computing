# M1 bounded relevance adjudication — P001–P010

Date: 2026-12-12 JST. Milestone ID: 1 (open). Starting revision: 3d0d03e0ad170da4f3bd3c89fc300c12c8ab1427. Additional spending: JPY 0.

## Method and decision semantics

Follow the previous [closure packet](2026-12-12-m1-closure-decision-packet.md). Select consecutive initial IDs P001–P010 to avoid choosing only favorable records. Read the complete canonical index, all ten paper cards and their five distinct current evidence paths. Apply the existing broad mission and relevance requirement, not a new eligibility threshold: include when the documented source identity and inspected evidence identify a substantive connection to the approved PDC questions or feasibility; exclude if irrelevant or duplicate; uncertain if the available record cannot resolve identity or relevance. This is a provisional researcher adjudication of existing records, not independent review or proof of exhaustive retrieval. Relevance does not require a positive effect, DOI, modern hardware, or direct confirmation of H1–H3. Historical discovery strings and access dates are in the linked evidence; missing retrieval totals and historical exclusion ledger remain unknown. No new work or index modification.

| ID / DOI (as recorded) | Decision and substantive reason | Method / boundary |
|---|---|---|
| [P001](../papers/p001-amoeba-experiences-1990.md) / 10.1145/96267.96281 | Include — shared processor pool and diskless terminals establish resource separation relevant to RQ2 and the mission. | Author manuscript plus publication metadata; architecture/retrospective, historical LAN benchmarks, not modern adoption. |
| [P002](../papers/p002-amoeba-performance-1989.md) / 10.1002/spe.4380190303 | Include — measures communication cost of resource-separated distributed OS. | Published relevant sections; RPC microbenchmarks on 10 Mbit LAN, unequal hardware/stacks; distinct publication on same system as P001, not independent replication. |
| [P003](../papers/p003-vm-cloudlets-2009.md) / 10.1109/MPRV.2009.82 | Include — nearby compute and VM synthesis directly constrain RQ2 preparation/transfer accounting. | Published relevant sections, six application overlays; compatible prepositioned base and trusted infrastructure, no host crash recovery. |
| [P004](../papers/p004-maui-2010.md) / 10.1145/1814433.1814441 | Include — adaptive code offload and local retry inform RQ3 resource costs and feasible fallbacks. | Published relevant sections; handset/server energy/time tests and network variation; unsafe external-effect methods excluded, not general recovery. |
| [P005](../papers/p005-sprite-os-1988.md) / 10.1109/2.16 | Include — migration to reclaimed idle workstations and shared namespace are central resource-sharing prior art. | Author manuscript plus publication metadata; architecture and LAN workloads, home-host dependencies; not an abrupt departure test. |
| [P006](../papers/p006-sprite-migration-1991.md) / 10.1002/spe.4380210802 | Include — migration costs and planned eviction give an explicit RQ2 comparator boundary. | Published relevant sections; same-architecture migration and compilation workloads, residual home-machine dependencies. Related to P005, distinct paper. |
| [P007](../papers/p007-plan9-1995.md) / DOI not located | Include — remote processes and reconstructed namespaces directly inform state versus resource location. | Published relevant sections, local kernel comparisons; server/client failure recovery incomplete, not live task transfer or adoption proof. |
| [P008](../papers/p008-internet-suspend-resume-2002.md) / 10.1109/MCSA.2002.1017484 | Include — interchangeable machines and saved VM state directly predate the mission and RQ2. | Published relevant sections; same-architecture NFS/VMware proof of concept, planned suspend/resume, three repetitions per condition; see [prior detailed follow-up](2026-12-11-p008-suspend-resume-overlap-and-release.md). |
| [P009](../papers/p009-thin-client-experience-2006.md) / 10.1109/MC.2006.101 | Include — workload-dependent interactive network response is a competing explanation for RQ1. | Published relevant sections; VNC recorded traces replayed in deterministic network simulator, not independent users or end-to-end AI tasks. Fresh table image verified below. |
| [P010](../papers/p010-snowbird-2007.md) / 10.1007/978-3-540-76778-7_8 | Include — phase-aware placement directly predates the proposed interactive/compute separation. | Published relevant sections; selected application tests with capable local hardware; prior page-image retrieval failed; no general bound or AI equivalence. |

Tranche decision: 10 provisional includes, 0 excludes, 0 uncertain relevance decisions under the existing broad mission; 8 published-section records and 2 manuscript-plus-metadata records. Nine populated DOI fields, one unpopulated. These are ten specifically reasoned decisions, not a global verified-relevance count or ten independent systems. Final version equivalence of P001/P005 and some historical peer-review procedures remain unverified. No extrapolation to remaining 192 indexed works.

Prior extraction links: [Amoeba/Sprite](2026-12-04-amoeba-sprite-method-review.md), [Cloudlet](2026-12-04-cloudlet-and-edge-migration-review.md), [MAUI](2026-12-04-offload-method-review.md), [Plan 9](2026-12-04-plan9-method-review.md), [ISR/thin client/Snowbird](2026-12-03-state-and-interactivity.md).

## Fresh source verification

Access 2026-12-12. Direct known-item retrieval of [P009 PDF](https://www.cs.cmu.edu/~dga/papers/tolia06-ieee.pdf) and [P008 PDF](https://www.cs.cmu.edu/~satya/docdir/kozuch-wmcsa-2002.pdf); targeted query "Tolia Andersen Satyanarayanan Quantifying Interactive User Experience on Thin Clients IEEE 2006 table 1 10.1109/MC.2006.101" returned author/institution publication pages and PDF copies. No new discovery count; duplicate versions not added. P008 §§3.1–3.4 and rendered PDF pages 3–4 confirm the already documented results (125 s versus 73 s cold resume with compression, 114 s versus 158 s warm suspend); do not duplicate the earlier timing analysis or count it as a new finding.

P009 methods and rendered PDF page 4 (printed p.49, Tables 1–2) successfully inspected, resolving the earlier image retrieval failure. Three captured input traces (GIMP, Impress, Writer; Writer split into typing and review); VNC hextile, 1600x1200 16-bit display; 3.2 GHz Pentium 4, 2 GB RAM, Fedora Core 2. Trace collection at submillisecond RTT, 100 Mbps; subsequent deterministic ns-2 replay under varied networks. Table 1, 100 Mbps, RTT 100 ms, operations in the authors' under-150-ms response bin:

| Task | Count / total | Descriptive share |
|---|---:|---:|
| GIMP | 2296 / 3318 | 69.2% |
| Impress | 5520 / 5895 | 93.6% |
| Writer change review | 182 / 285 | 63.9% |
| Writer typing | 2887 / 2967 | 97.3% |

The new within-application contrast is approximately 33.4 percentage points between typing and change review, despite the same nominal network. This is arithmetic on author-reported operation counts, not a causal estimate of task type, independent samples, or a fresh experiment. Trace lengths and action mixes differ; no uncertainty estimate or modern XR/AI extrapolation. RQ1 should not treat application name alone as a sufficient workload stratum: task phase and interaction pattern matter even within a word processor. This is a tentative interpretation, not a new protocol or numerical criterion. Source results are not PDC measurements.

## Accounting and limits

Index unchanged: 202 distinct IDs and normalized titles, 162 populated distinct normalized DOI strings, 157 published-section and 45 manuscript-plus-metadata records. Zero new registered papers, scientific experiments, proof checks or independent reproductions. No hypotheses promoted. No candidate, comparator, workload, criteria, license or major publication decision. Next tranche: P011–P020 explicit decisions, with targeted source checks only where the historical evidence is insufficient; do not treat provisional inclusion as human closure approval.
