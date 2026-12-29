# P323: An Analysis of QUIC Connection Migration in the Wild

- Authors: Aurélien Buchet and Cristel Pelsser.
- Venue: ACM SIGCOMM Computer Communication Review 55(1), 3–9, 2025.
- DOI: 10.1145/3727063.3727066; verified against institutional publication metadata, not a fresh DOI resolver test.
- Evidence depth: full_text_relevant_sections (author-hosted published-format PDF, sections 3.3–6 and Table 1, pages 4–5 visually checked; institutional copy located, byte identity not established).
- Screened: 2026-12-29 JST; not independently reproduced.
- Sources: [article DOI](https://doi.org/10.1145/3727063.3727066), [PDF](https://cristel.pelsser.eu/pdf/buchet-2025.pdf), [institutional record](https://research.dial.uclouvain.be/entities/publication/242cfe11-45dc-44c0-8e8f-cf2002fb5c59). The 2024 [preprint](https://arxiv.org/abs/2410.06066) is the same work, not another entry.

May 2024 Internet measurements from two vantage points test client-side QUIC migration by changing the source port on one interface. Table 1, VP1: with SNI, 119,779/230,889 successful IPv4 handshakes and 693,461/887,330 successful IPv6 handshakes also yielded valid path responses (52% and 78%, rounded). These are conditional scan results, not application recovery probabilities, and are not a controlled IPv4/IPv6 comparison. See [method, caveats and PDC interpretation](../evidence/2026-12-29-quic-migration-reachability-boundary.md). No scanner execution or adoption.
