# P158 — Delta state replicated data types

- Authors: Paulo Sérgio Almeida, Ali Shoker, Carlos Baquero.
- DOI: [10.1016/j.jpdc.2017.08.003](https://doi.org/10.1016/j.jpdc.2017.08.003).
- Access: publication PDF hosted outside publisher; institutional metadata matched; DOI landing page unavailable. Reviewed 2026-12-08.
- Venue: Journal of Parallel and Distributed Computing 111 (2018), 162–173; online 2017.
- Method: join-semilattice delta decomposition and anti-entropy; section 2, section 6.1, Algorithm 2 and Proposition 6.6 inspected. Published PDF p. 167 image inspected.
- Conditions: asynchronous lossy/duplicating/reordering but uncorrupted network; eventual healing and crash recovery with atomic durable state; unique replica IDs. Causal delta merging requires a sufficient receiver state.
- Result: delta intervals can match standard state-based semantics under specified conditions. The algorithm stores state and sequence number durably, retains volatile delta and acknowledgment maps, and sends full state if the needed interval is unavailable. Old deltas acknowledged by neighbors are reclaimed.
- Experiment: theoretical development and datatype examples, not a measured device comparison in the inspected sections.
- Limits: full-state fallback requires access to surviving state. Permanent destruction of the sole copy of a pending operation is not covered by the recovery assumption. Delta-buffer reclamation does not imply removal of all replica metadata.
- Relevance: RQ2/RQ3; compaction and catch-up are prior art.
- Reproduction and artifact license: not verified or executed.

Sources: [metadata](https://repositorio.inesctec.pt/items/8334cb3f-6ae8-4baa-b119-dc5b28945e7c), [publication PDF](https://members.loria.fr/CIgnat/files/replication/Delta-CRDT.pdf), [evidence](../evidence/2026-12-08-rq3-delta-state-rejoin.md).
