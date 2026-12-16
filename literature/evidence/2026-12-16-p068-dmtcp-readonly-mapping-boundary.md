# P068 — DMTCP published-copy access and read-only mapping boundary

Date: 2026-12-16 JST. Milestone ID: 1 (open). Starting revision: `c6af625e8d92906e21be3f5c77def48fd379a3da`. Additional spending JPY 0. Targeted known-item review; no execution or new paper.

## Selection and provenance

The first-100 closure audit identifies P068 as a remaining manuscript-depth comparator. The current index confirms this. The existing [card](../papers/p068-dmtcp-2009.md) and [December 4 review](2026-12-04-checkpoint-and-disaggregated-os.md) already discuss foreground fork timing and omitted sync; do not treat those as new findings. This follow-up checks final-copy access and a specific resource-binding boundary not detailed in that card.

Search, 2026-12-16: "DMTCP Transparent Checkpointing for Cluster Computations and the Desktop 10.1109/IPDPS.2009.5161063 MIT published version checkpoint restart external sockets"; parallel known-item lead for P075 ("Self-Hosted WebAssembly Runtime for Runtime-Neutral Checkpoint Restore Edge Cloud Continuum 10.1145/3774898.3778040 Nakata Matsubara"), not pursued beyond discovery or counted. Include only existing distinct primary work with identifiable relevant methods; not a new systematic retrieval denominator.

P068: Ansel, Arya, Cooperman, IPDPS 2009, DOI https://doi.org/10.1109/IPDPS.2009.5161063. [MIT institutional record](https://dspace.mit.edu/entities/publication/4139cf19-6475-4d72-be17-2fef3984a682) explicitly identifies its PDF as the final published version (repository-listed MD5 e485c84cebabb6ba8230fa1c80586783; not independently computed). The linked bitstream and an alternate legacy handle PDF URL could not be fetched. [MIT CSAIL-hosted paper](https://commit.csail.mit.edu/papers/2009/ansel-ipdps09.pdf) was retrieved; PDF pages 6 and 8 (one-based) visually inspected. No byte comparison to institutional copy; retain existing access-depth label and index.

## Specific resource-binding evidence

Section 4.5, PDF p. 6: restoring a shared memory mapping may recreate a missing backing file where permission permits; writable shared contents may be restored from the image. Without write access, the implementation maps the file's **current** contents instead of the checkpoint data. This is a documented boundary, not a newly reproduced bug. Section 4.4 and Fig. 2 restore cooperating peers' sockets through a discovery service. Section 5.1, PDF p. 8, demonstrates a headless TightVNC server with window manager and applications checkpointed; viewers can reconnect outside the checkpoint group. These statements concern the historical implementation, not current releases.

Section 5.2 conditions: 32 four-core Linux nodes, 8/16 GB per node, gigabit Ethernet; local disk except one SAN/NFS configuration. The existing evidence retains Table 1 timing details (NAS/MG on eight nodes) and separate durability limits. Neither these timings nor the viewer arrangement measure cross-provider mobile host loss, a changed external backing file, or security on borrowed infrastructure.

## Implication and counterexample (unexecuted)

For a hypothetical task whose required read-only shared reference file changes from version V1 before checkpoint to V2 before restore, a correct process-level restart need not imply equivalent task semantics. A proposed future public fixture could compare unchanged V1, changed V2, and missing/unavailable reference, with identical user task and documented permission assumptions. Record checkpointed state, actual dependency version and application output; count a detected incompatibility separately from silent semantic divergence and verified success. This is a conceptual control, not an approved protocol, a PDC experiment, or a claim that DMTCP silently fails every changed-file case. The application may revalidate or reject changed input. External authorization, file versioning, and availability need separate evidence.

This refines the existing [namespace reconstruction](../research_gaps/2026-12-04-namespace-reconstruction-gaps.md) and [durability](../research_gaps/2026-12-04-durability-and-resource-granularity-gaps.md) gaps; no duplicate gap record, no adopted comparator, new threshold or architecture. P068 remains provisionally relevant to RQ2/RQ3, with publisher-copy access unresolved. No new work count, no formal proof, no reproduction, no major claim.
