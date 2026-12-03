# P056: Extending Eventually Consistent Cloud Databases for Enforcing Numeric Invariants

- Authors: Valter Balegas, Diogo Serra, Sérgio Duarte, Carla Ferreira, Marc Shapiro, Rodrigo Rodrigues, Nuno M. Preguiça
- Year: 2015
- Publication: SRDS 2015, pp. 31–36 (conference year)
- DOI: 10.1109/SRDS.2015.32
- Evidence depth: `preprint_full_text_relevant_sections_published_metadata`
- Screened: 2026-12-04
- Independently reproduced: no
- Provenance: [review record, entry 3](../evidence/2026-12-04-delegation-and-escrow.md)

Author technical report, Sections III–V: bounded counter CRDT partitions decrement rights, permitting local updates within the allocation. A network partition prevents transfer of rights across the partition. Evaluation used three AWS regions with three m1.large server and three client machines per region; Riak 2.0; single-counter runs lasted two minutes with 20% increments and 80% decrements. Client middleware throughput was approximately threefold the particular single-site strong-consistency comparison; batching and topology affect results. The report includes one additional author, Mahsa Najafzadeh, relative to the six-page published version; the published version was not inspected, and only one work is counted. Numeric bounds under cooperative replicas do not imply authorization freshness, resistance to a malicious host, or arbitrary external-effect semantics.

## Sources

- [Source 1](https://doi.org/10.1109/SRDS.2015.32)
- [Source 2](https://novaresearch.unl.pt/en/publications/extending-eventually-consistent-cloud-databases-for-enforcing-num/)
- [Source 3](https://arxiv.org/abs/1503.09052)
- [Source 4](https://asc.di.fct.unl.pt/~nmp/pubs/tr-corr-1-2015.pdf)
