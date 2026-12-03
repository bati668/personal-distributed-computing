# Disconnected work, replicated data, and phone-assisted resources — 2026-12-03

Milestone ID: 1

Status: primary-literature screening; relevant full-text sections inspected. No new experiment, implementation validation, formal verification, or independent reproduction.

Additional spending: JPY 0. No paid APIs or compute provisioning.

## Scope and accounting

The constitution, milestones, acceptance criteria, research-loop protocol, and both existing literature records were read at repository commit `49bba502d69c35bb2d573b937c4b1acc0c1c5343` before this iteration. The bounded task follows the previous record's next step: disconnected operation, local-first software, and phone-assisted use of distributed resources.

Nine distinct papers are added to the existing twelve records: **21 screened records in total**. Relevant original full-text sections were available for all nine additions. This is not a claim that all 21 papers have undergone exhaustive methodological verification, nor that the target of 100 verified relevant papers has been met. Milestone 1 remains open. No acceptance criteria, baselines, or numerical thresholds were changed. No holdout was accessed or modified.

## Search and inclusion record

Search date: 2026-12-03. Method: targeted scholarly web searches, author/institution/proceedings full-text retrieval, and backward/forward reference discovery. This is a bounded screening pass, not an exhaustive systematic review. Three parallel reviews were synthesized, with the primary coordinator reopening the nine source texts and checking key passages; this is source review, not independent experimental replication.

Include a distinct original research paper or design essay with verifiable bibliographic identity and direct relevance to disconnected work, data convergence, or mobile access to execution resources. Prefer publisher, proceedings, author, or university copies. Do not count alternate publication versions or metadata-only leads twice. Existing records were checked by title and DOI where available.

Queries included:

- `Kistler Satyanarayanan Disconnected operation Coda file system 1992 TOCS pdf`
- `"Experience with Disconnected Operation" "1993" pdf`
- `Terry Theimer Petersen Demers Spreitzer Hauser Managing update conflicts Bayou weakly connected replicated storage system 1995 pdf`
- `"Managing Update Conflicts in Bayou" "primary" "commit"`
- `Local-first software you own your data in spite of the cloud 2019 Kleppmann Wiggins van Hardenberg McGranaghan paper`
- `Shapiro Preguica Baquero Zawirski Conflict-free Replicated Data Types 2011 SSS paper PDF`
- `Kleppmann Beresford A conflict-free replicated JSON datatype 2017 IEEE TPDS paper`
- `Kimberley transient customization mobile computing infrastructure paper`
- `"Transient Customization of Mobile Computing Infrastructure" Wolbach Harkes Satyanarayanan DOI`
- `Slingshot smartphone mobile computing virtual machine personal computing paper`
- `"Slingshot: Deploying Stateful Services in Wireless Hotspots" DOI`
- `FemtoClouds leveraging mobile devices provide cloud service edge paper 2015`
- `"The Duality of" "Carry" "Find" Satyanarayanan`
- `"The Duality of" "Mobile and Pervasive Systems" DOI`
- `"The Duality of" "Carry" "Find" filetype:pdf`

## Nine additional records

### 1. Disconnected Operation in the Coda File System

James J. Kistler and M. Satyanarayanan (1992). ACM Transactions on Computer Systems 10(1), 3–25. [Original paper](https://www.cs.cmu.edu/~satya/docdir/kistler-tocs-coda-1992.pdf). Journal DOI reported by bibliographic search: `10.1145/146941.146942`; its publisher endpoint was not verified in this pass. The 1991 conference version is the same work and is not separately counted.

**Evidence:** Full text, §§2–5. Venus prepares cached working sets, records disconnected mutations, and reintegrates changes. Evaluation combines deployment, trace analysis, and task measurements; Table I uses a Toshiba T5200/100 and IBM RT-APC over Ethernet, averaging three trials.

**Limits:** Missing cached data can cause failure or blocking (§4.4); optimistic sharing can require manual conflict recovery. Local file access does not supply missing compute or remote services.

**PDC relevance:** H3 must account for working-set coverage and reconciliation, beyond simply enabling a fallback mode.

### 2. Experience with Disconnected Operation in a Mobile Computing Environment

M. Satyanarayanan, James J. Kistler, Lily B. Mummert, Maria R. Ebling, Puneet Kumar, and Qi Lu (1993). USENIX Symposium on Mobile & Location-Independent Computing. [Official full text](https://www.usenix.org/legacy/publications/library/proceedings/mobile93/full_papers/satyanarayanan.txt); [proceedings record](https://www.usenix.org/conference/usenix-mobile-location-independent-computing-symposium/experience-disconnected-operation). DOI not located. A distinct experience study, not a duplicate of record 1.

**Evidence:** About two years of deployment experience; §6.1 selects ten active workstation traces for cache/reintegration analysis.

**Limits:** §5.4.3 identifies public-workstation problems: pending changes obstruct departure-time cleaning, retained credentials create exposure, later cleaning may lose updates, and repeated cache preparation costs time. The academic deployment and users' adapted sharing behavior limit generalization.

**PDC relevance:** Durable custody of pending work and clean departure are separate requirements from offline editing. This historical finding is not an impossibility result for modern shared hosts.

### 3. Managing Update Conflicts in Bayou, a Weakly Connected Replicated Storage System

Douglas B. Terry, Marvin M. Theimer, Karin Petersen, Alan J. Demers, Mike J. Spreitzer, and Carl H. Hauser (1995). SOSP, 172–182. [Original university-hosted preprint](https://people.eecs.berkeley.edu/~brewer/cs262b/update-conflicts.pdf). [Proceedings DOI](https://doi.org/10.1145/224056.224070); [SIGOPS publication DOI](https://doi.org/10.1145/224057.224070). These identify one work.

**Evidence:** Full text, §§3–7 and 9. Dependency checks, deterministic merge procedures, anti-entropy, and undo/redo reconcile tentative writes; a primary commits their order. Evaluation includes a bibliography workload on SPARC/20 and Gateway Liberty hardware.

**Limits:** Applications must handle tentative results. Nonprimary writes remain tentative until they reach the primary; locally accepted work is not necessarily committed work. Fully replicated, memory-resident prototype collections constrain generalization.

**PDC relevance:** Distinguish local progress, durable preservation, and authoritative completion in future task outcomes.

### 4. Local-first Software: You Own Your Data, in spite of the Cloud

Martin Kleppmann, Adam Wiggins, Peter van Hardenberg, and Mark McGranaghan (2019). Onward!, 154–178. [DOI](https://doi.org/10.1145/3359591.3359737); [author/lab full text](https://www.inkandswitch.com/essay/local-first/).

**Evidence:** Design essay and exploratory prototypes: Trellis, Pixelpusher, and PushPin. The Findings section describes internal use by five team members and approximately ten external usability participants, explicitly without formal evaluation methodology.

**Limits:** Qualitative experience is not a controlled productivity estimate. Access control, schema evolution, and synchronization visibility remain design questions. The article focuses on documents and personal data, explicitly excluding several centrally coordinated service categories.

**PDC relevance:** A baseline for offline document work; no evidence here establishes removal of dedicated PCs. Generic offline editing and synchronization are established prior art.

### 5. Conflict-free Replicated Data Types

Marc Shapiro, Nuno Preguiça, Carlos Baquero, and Marek Zawirski (2011). SSS, LNCS 6976, 386–400. [DOI](https://doi.org/10.1007/978-3-642-24550-3_29); [author-hosted full text](https://www.lip6.fr/Marc.Shapiro/papers/2011/CRDTs_SSS-2011.pdf). Do not separately count its technical-report version.

**Evidence:** §2 develops sufficient convergence conditions, not hardware benchmarks. State-based objects use monotonic semilattice states and least-upper-bound merge. The operation-based model assumes reliable causal delivery exactly once per recipient and commuting concurrent operations; processes are non-Byzantine.

**Limits:** These are datatype/model guarantees with communication assumptions. Exactly-once operation delivery inside that model is not a guarantee for arbitrary external-service effects. §7 leaves further performance and invariant work.

**PDC relevance:** Useful for replicated task data; not a complete protocol for computation continuation or hostile execution hosts.

### 6. A Conflict-Free Replicated JSON Datatype

Martin Kleppmann and Alastair R. Beresford (2017). IEEE Transactions on Parallel and Distributed Systems 28(10), 2733–2746. [DOI](https://doi.org/10.1109/TPDS.2017.2697382); [author-hosted full text](https://www.cl.cam.ac.uk/~arb33/papers/KleppmannBeresford-CRDT-JSON-TPDS2017.pdf).

**Evidence:** Formal semantics and a convergence theorem for nested maps, lists, and registers. §1.2 permits delayed, reordered, and duplicated messages with eventual delivery. §4.4, Definition 3 (PDF p.13), excludes replica-local variables from document state.

**Limits:** The theorem concerns document convergence; liveness is not formalized there. §5 defers performance evaluation. No proof was independently checked during this iteration; this historical paper is not evidence about current library capabilities.

**PDC relevance:** Data convergence does not establish arbitrary process/VM continuation or once-only external actions.

### 7. Transient Customization of Mobile Computing Infrastructure (Kimberley)

Adam Wolbach, Jan Harkes, Srinivas Chellappa, and M. Satyanarayanan (2008). MobiVirt, 37–41. [DOI](https://doi.org/10.1145/1622103.1622108); [CMU original](https://elijah.cs.cmu.edu/DOCS/wolbach-mobivirt2008.pdf).

**Evidence:** §§1 and 3–5. A mobile device supplies or locates a private overlay; nearby infrastructure combines it with a prepositioned base VM. The prototype uses a Nokia N810, Pentium 4 desktop, and VirtualBox. Startup experiments cover six applications plus an empty baseline.

**Limits:** A compatible base is required. Most VM state is discarded at departure, with selected residue returned. The paper does not establish arbitrary cross-ISA execution, full live-state continuity, or protection against malicious hosts. Encryption of the overlay does not by itself establish those properties.

**PDC relevance:** Separating carried personalization from borrowed computation is direct prior art and an essential comparison for H2.

### 8. Slingshot: Deploying Stateful Services in Wireless Hotspots

Ya-Yunn Su and Jason Flinn (2005). MobiSys, 79–92. [DOI](https://doi.org/10.1145/1067170.1067180); [official full text](https://static.usenix.org/events/mobisys05/tech/full_papers/su/su_html/index.html).

**Evidence:** §§2.2, 4.2, and 5. An iPAQ coordinates a home-server replica and nearby surrogate replicas. Evaluation uses ViaVoice and a scripted Word/VNC session, desktop servers, 802.11b, and emulated backhaul. Replicas require deterministic behavior or wrappers handling nondeterminism.

**Limits:** The introduction explicitly leaves privacy, secure replica management, load management, and automatic lifecycle decisions unresolved. Recovery from surrogate failure uses home-server/client state and connectivity. Two applications do not establish general desktop replacement or economic viability.

**PDC relevance:** Replication and recovery belong among potential comparators; migration alone is not the complete prior-art landscape.

### 9. FemtoClouds: Leveraging Mobile Devices to Provide Cloud Service at the Edge

Karim Habak, Mostafa Ammar, Khaled A. Harras, and Ellen Zegura (2015). IEEE CLOUD, 9–16. [DOI](https://doi.org/10.1109/CLOUD.2015.12); [original university-hosted PDF](https://cse.buffalo.edu/faculty/tkosar/cse710_spring20/habak-cloud15.pdf).

**Evidence:** §§II–IV. A controller schedules computation and result return across participating devices, accounting for shared wireless capacity and departure estimates. Evaluation includes simulations and an Android prototype with Galaxy S5, Nexus 10, and Nexus 7; §IV.C compares full presence and emulated churn with a retrospective oracle.

**Limits:** A result must return before its worker disappears or work may need restarting. §VI leaves energy-aware assignment, incentives, and broader deployment to future work. It does not establish adversarial-peer security or arbitrary desktop compatibility.

**PDC relevance:** Discoverable computation must become recoverable useful work; throughput alone is insufficient evidence for PC nonownership.

## Synthesis and hypothesis status

The following are research inferences from the records, not demonstrated properties of a PDC implementation.

### Separate three obligations

| Obligation | Question to investigate | Distinct failure to retain |
|---|---|---|
| Data availability and convergence | Is required data local, and will replicas agree after exchanging updates? | Missing input, unresolved semantic conflict, or lost sole copy |
| Execution continuation | Can an equivalent computation resume elsewhere with its required runtime and state? | Lost volatile context, incompatible runtime, or replay discrepancy |
| External effects and authority | Are operations issued, acknowledged, and finalized without unsafe duplication? | Duplicate action or local success reported before remote acceptance |

A constructed reasoning example, **not an executed experiment**: two workers may each submit the same intended action to an external service and later merge their replicated task record. Convergence of that record does not undo duplicate effects. Whether a particular design prevents this depends on its execution and external-service protocol, beyond a replicated document theorem.

Likewise, if the only durable copy of pending work remains on a borrowed host, erasing that copy at departure loses the work. Moving a durable copy to a carried device could address that specific failure, but adds local storage, energy, transfer, and trust obligations. This is a proposed mechanism to examine, not an adopted architecture or a novelty claim. An honest crash-only host model must be distinguished from a malicious host model; local state transfer alone is not evidence of secrecy or erasure on a hostile host.

| Existing hypothesis | Status after this pass | Implication for later investigation |
|---|---|---|
| H1: asynchronous AI work reduces sensitivity to interactive latency | Still untested; no new AI-workflow measurement | Preserve equal task quality and human review costs in comparisons |
| H2: portable task state reduces migration overhead relative to whole VMs | Still untested; direct personalization and replication precedents added | State equivalence, reconstruction, external effects, and prepositioned base costs require explicit treatment |
| H3: local fallback improves completion under intermittent connectivity | Still untested as a PDC claim; generic offline availability has substantial prior art | Account for working-set coverage, pending-state custody, conflict recovery, and resource costs |

No candidate above changes protected evaluation criteria. No favorable effect size, universal superiority, economic advantage, or novel contribution is established by this pass. The observations narrow what would need to be shown to support those claims.

## New lead outside the counted set

**The Duality of “Carry” and “Find” in Mobile and Pervasive Systems**, M. Satyanarayanan, IEEE Pervasive Computing 25(2), 2026, was found in the [author publication list](https://www.cs.cmu.edu/~satya/satyapubs.html) and [CMU lab list](https://www.cmu.edu/scs/edgecomputing/resources/publications.html). The [publisher record](https://ieeexplore.ieee.org/document/11474699) presented a JavaScript/robot check, so its paper text was not inspected. An [official September 2026 lecture abstract](https://engineering.osu.edu/events/2026/09/cse-distinguished-lecture-mahadev-satya-satyanarayanan), explicitly based on the paper, discusses when resources can reliably be found versus needing to be carried. This is a high-priority lead for the exact PDC framing. **Not counted among the nine additions or 21 screened paper records.** No experimental conclusion is inferred from the lecture abstract.

## Access limitations and next bounded task

- The nine technical records rely on original texts, not secondary summaries. Publisher access was incomplete for some DOI landing pages; original author/proceedings/university copies remained readable. Coda's journal DOI and the exact publisher metadata of some records should be rechecked in a later bibliographic audit.
- The source review does not amount to independent reproduction or validation of published proofs. Earlier abstract-only records still need fuller method extraction. No empirical adoption or contemporary total-cost evidence was added.
- Next: obtain and inspect the 2026 Carry/Find paper through a legitimate accessible source, then screen recent device/cloudlet/cloud AI work for direct comparisons with phone-local execution. Review execution-continuation and external-effect recovery literature before treating a synchronized task document as a sufficient state representation.
- Human decision required now: none. Scope, budget, criteria, licensing, and major-publication policy remain unchanged.
