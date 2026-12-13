# P058 — Mobisnap version and local-outcome audit

Date: 2026-12-13 JST. Milestone ID: 1 (open). Starting revision: `6b236a38264ba31d2d8acea02cbefeef64f66ccb`. Additional spending: JPY 0. Targeted source remediation, not an exhaustive search or experiment.

## Provenance and access

Search strings: '"Mobile Transaction Management in Mobisnap" pdf 379 386 Springer'; exact DOI 10.1007/3-540-44472-6_33 and publisher/ACM archive URLs. Selected this existing first-100 entry from the preceding P078 memory; P073 remains queued. The publisher lists LNCS 1884, pp. 379–386, first online 2001-01-01, conference 2000. Body remains subscription-gated. The newly located ACM DiSC'02 archival entry links to a copyright-removal notice, not the paper. Two accessible eight-page university/author copies differ in author order and pagination/layout from each other and neither shows publisher page numbers 379–386. The NOVA copy has a Springer proceedings publication footer. Visual inspection: NOVA PDF pages 1, 5, 6; Minho PDF pages 5, 6 (one-based). Both agree on the outcome classification in Section 3. No binary identity or publisher-version equivalence established. Retain existing evidence_depth and count once; the alternate copies and archival entry are not additional studies. P059 is a distinct later paper on the same system, not independent replication.

- https://link.springer.com/chapter/10.1007/3-540-44472-6_33
- https://asc.di.fct.unl.pt/~nmp/pubs/adbis-2000.pdf
- https://gsd.di.uminho.pt/publications/gsd-2000-04/file/abdis-msnap3a.pdf
- https://archive.sigmod.org/publications/discs/2002/out/p_mobiletransactinucaf.htm
- https://archive.sigmod.org/publications/discs/2002/out/contentRemovedForCopyright.htm

## Method and additional extraction

Section 3 distinguishes four offline outcomes: reservation commit (locally successful, conditional on complete dependency coverage and timely delivery), tentative commit (no such guarantee), tentative abort (based on cached state), and unknown (insufficient cached data). Tentative aborts are excluded from forwarding by default, but the application can opt to forward them. The authority records final transaction outcomes separately. Section 2.3 describes leased reservations; expiry releases resources even when a client never returns. These are design descriptions and illustrative sales/calendar examples, not measured performance experiments. No sample size, runtime comparison, or empirical uncertainty estimate reported in the inspected work.

## PDC interpretation and limits (provisional)

A future RQ3 comparison should retain all originally submitted task intents in its accounting, including locally aborted or unevaluable ones; measuring only forwarded transactions could hide selection effects. Record the default filtering policy and distinguish local evaluation, durable custody, conditional assurance, and authoritative outcome. As a non-executed scenario, an offline calendar client tentatively rejects an appointment based on stale cached occupancy; the slot becomes free before reconnection. Suppressing the intent might omit a feasible server-side operation. Whether resubmission is desirable depends on user authorization and task semantics; do not silently retry rejected work. A lease-backed local prediction is not actual acceptance, and a missing cached field is not evidence of semantic failure. This supplements the existing [gap assessment](../research_gaps/2026-12-04-invariant-confluence-and-mobisnap-gaps.md) without changing it or adopting a comparator. No evidence here establishes crash durability, exactly-once external notification, malicious-host resistance, or PDC novelty. No new hypothesis, formal proof, scientific experiment or independent reproduction.

Existing [paper card](../papers/p058-mobisnap-transactions-2000.md), [prior review](2026-12-04-invariant-confluence-and-mobisnap.md), and [adjudication](2026-12-13-m1-relevance-adjudication-p051-p060.md) remain intact.
