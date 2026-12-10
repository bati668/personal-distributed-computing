# P181 — Session state and device handoff — 2026-12-10 JST

Milestone ID: 1 (open). Starting revision: 242ecac747afa19719cb52a6541b7af17f761813. Targeted primary-source screening, not a systematic-review completion claim.

## Search and identity
Queries: "Terry Demers Petersen Spreitzer Theimer Welch Session Guarantees for Weakly Consistent Replicated Data 1994 PDF read your writes Bayou DOI"; "Session Guarantees for Weakly Consistent Replicated Data 1994 paper experimental measurements session guarantees Bayou". Include a distinct peer-reviewed work with directly relevant methods and accessible original text; exclude mirrors as separate works, secondary summaries and same-work versions. All 180 existing titles and DOI fields checked: no matching identity. P015 (Bayou SOSP 1995) is a distinct later contribution, not independent validation of this one. Prior P015 acceptance/commit review, P173 lease/session boundaries and P157 causal-stability review consulted.

## 1. Session Guarantees for Weakly Consistent Replicated Data
Terry et al., PDIS 1994, pp. 140–149. IEEE metadata confirms DOI 10.1109/PDIS.1994.331722; DBLP agrees. Sources:
- https://doi.org/10.1109/PDIS.1994.331722
- https://ieeexplore.ieee.org/document/331722/
- https://dblp.org/rec/conf/pdis/TerryDPSTW94.html
- https://pages.cs.wisc.edu/~remzi/Classes/739/Papers/bayou-sessions94.pdf
- https://www.cs.cornell.edu/courses/cs734/2000FA/cached%20papers/SessionGuaranteesPDIS_1.html

Accessed 2026-12-10. University-hosted original author text/PDF, sections 1–2, 4–8; PDF page images 6–9 (one-based), Table 1 and Figure 1 inspected. IEEE publisher metadata/abstract checked; publisher full-text equivalence unverified, conservative manuscript-depth label.

Method and conditions: weakly consistent replicas, single-server operations, lazy propagation, session manager serializes client operations. Two version vectors summarize session read and write dependencies under ordered anti-entropy and per-origin prefix coverage. For read-your-writes, the server must include the session's preceding writes; for monotonic reads, previously observed relevant dependencies must be included. The other two guarantees constrain subsequent writes. No suitable server means an explicit inability to satisfy the requested guarantee. A server-wide vector can overapproximate dependencies and exclude otherwise usable servers; the paper describes client-cache cases and file-versus-volume granularity (sections 5–6). The guarantees do not establish multi-update atomicity or serializable concurrent activity.

Evaluation: definitions, algorithm, examples and discussion of adapting Coda. No measured device-handoff latency, sample sizes, availability rates or failure distributions found in inspected sections. The expected small availability penalty in section 8 is a qualitative expectation, not a measured result; Bayou implementation is described as underway. No executable artifact, license, raw data or independent reproduction verified.

## PDC interpretation (unexecuted reasoning)
A handoff has two logically distinct requirements: carry the dependency frontier and retain/retrieve the referenced data. Let W be prior session writes and K the writes known by a reachable replica. W subset K is the RYW eligibility condition under the source assumptions; a version-vector comparison represents this only with valid per-origin prefix coverage. The frontier is not the payload. Illustrative example: borrowed host acknowledges write w; phone carries the frontier including w but its only reachable replica lacks w. A compliant read cannot silently return the pre-write view as a successful RYW read. If the sole copy of w disappears, metadata cannot reconstruct the payload. Conversely a cached payload without the correct frontier cannot establish full session continuity. This is a conditional design observation, not a formal proof, experiment or novel claim.

For RQ2/RQ3, distinguish frontier transfer bytes, payload custody, eligibility rejection/wait, correct intended-task completion and device/host loss. Compare a well-configured existing session-aware replication/local-first approach before claiming PDC advantage. Do not equate any successful read with useful continuation; do not count a correctly refused read as completion. Counterevidence: session continuity and selectable consistency guarantees are established prior art; existing approaches might suffice. Actual persistent device handoff, revocation, churn and resource costs are not evaluated by P181. No new hypothesis, baseline, threshold or license adopted.
