# P057: Exo-Leasing: Escrow Synchronization for Mobile Clients of Commodity Storage Servers

- Authors: Liuba Shrira, Hong Tian, Doug Terry
- Year: 2008
- Publication: Middleware 2008, LNCS 5346, pp. 42–61
- DOI: 10.1007/978-3-540-89856-6_3
- Evidence depth: `full_text_relevant_sections`
- Screened: 2026-12-04
- Independently reproduced: no
- Provenance: [review record, entry 4](../evidence/2026-12-04-delegation-and-escrow.md)

Sections 2, 5–6: mobile clients can reserve divisible resources before disconnecting, share some reservations with a nearby disconnected collaborator, and validate tentative operations; permanent commit still involves the storage system and lease expiry matters. MobileBuddy evaluation used one server and two clients, 850 MHz Pentium III PCs, 256 MB RAM, Red Hat 9, three warm-cache trials per reported average. The modified OO7 workload accessed 72,182 objects per transaction. Authors report 9% tentative-check penalty in an insufficient-lease case, with a worst-case 62 ms extra for a full scan; reconciliation also has costs. No arbitrary operation, adversarial-host resistance, or modern smartphone performance is established.

## Sources

- [Source 1](https://doi.org/10.1007/978-3-540-89856-6_3)
- [Source 2](https://scholarworks.brandeis.edu/esploro/outputs/conferencePaper/Exo-Leasing-Escrow-Synchronization-for-Mobile-Clients/9924140717501921)
- [Source 3](https://opendl.ifip-tc6.org/db/conf/middleware/middleware2008/ShriraTT08.pdf)
