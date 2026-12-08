# RQ3 — Delta-state synchronization and rejoin — 2026-12-08

Starting revision: ccd753ea825c152bc83a4a39ebf5c93027dbb709. Search strings: "CRDT dynamic membership replica retirement rejoin garbage collection delta state CRDT Almeida causal stability replica removal"; "CRDT replica retirement permanently disconnected replica garbage collection causal context delta state replicated data types Almeida paper"; "Efficient synchronization of state-based CRDTs 2019 Goncalves Duarte Almeida Leitao Baquero PDF"; "replica retirement CRDT dynamic membership peer garbage collection CRDT replica retirement 2025 elastic replicated data types paper".

Inclusion: published journal/conference works directly relevant to RQ3; DOI/title checked against all 157 starting index entries. No matching work or earlier delta-mutation version found in the index; the arXiv version of P158 was not separately counted. A 2025 thesis lead on elastic replicated data types surfaced but was not included or analyzed this iteration; peer-reviewed counterpart not verified. Search not exhaustive.

## 1. P158

[Paper record](../papers/p158-delta-state-crdts-2018.md). Institutional metadata and published PDF agree on DOI; DOI resolution failed in the web environment. Section 2 assumes recovery with durable state and eventual reconnection. Section 6.1 Algorithm 2 (p. 167 image verified) uses durable state/counter and volatile transmission metadata, with full-state transfer when a needed interval is missing. Proposition 6.6 gives correspondence within its model, not a PDC proof. No physical performance evaluation extracted. Permanent unique-state loss is outside the assumed recovery model.

## 2. P159

[Paper record](../papers/p159-efficient-state-crdt-sync-2019.md). Institutional metadata and IEEE-formatted publication PDF agree on DOI; DOI landing unavailable. Figure 1 (p. 148 image verified), Algorithm 1 and evaluation setup (p. 152 image verified), section V-B and conclusion inspected. The reported CPU ratio for a growing set in a 15-node partial mesh is 1 : 3.9 : 0.1 for whole-state, classic delta, and improved sync, respectively (rounded plot labels). This is not a universal speedup or evidence of energy savings. No PDC experiment or independent reproduction. Artifact licenses and executability not audited.

See [provisional gap](../research_gaps/2026-12-08-rq3-delta-buffer-vs-custody.md). No source-code adoption, scientific baseline selection, or acceptance changes.
