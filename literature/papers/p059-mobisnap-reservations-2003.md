# P059: Reservations for Conflict Avoidance in a Mobile Database System

- Authors: Nuno Preguiça, J. Legatheaux Martins, Miguel Cunha, Henrique Domingos
- Year: 2003
- Publication: MobiSys 2003, pp. 43–56
- DOI: 10.1145/1066116.1189038
- Evidence depth: `full_text_relevant_sections`
- Screened: 2026-12-04
- Independently reproduced: no
- Provenance: [review record, entry 2](../evidence/2026-12-04-invariant-confluence-and-mobisnap.md)

Sections 4–6 distinguish guaranteed preconditions from exact results, and evaluate static/dynamic reservations in a simulated sales workload: 8 or 50 clients, 12 hours, 10 runs averaged, 30% end-to-end unavailability, same request events for comparison. With inaccurate demand predictions (55% average deviation), dynamic allocation without initial reservations reportedly exceeded 80% locally guaranteed and 95% immediately guaranteed relative to the failure-free maximum, not all submitted orders. Immediate includes connected server requests; the paper does not measure real phone performance. Leases last through the experiment; one server grants rights; security and server overhead remain open. Java/Oracle prototype exists but these results are simulation.

## Sources

- [Source 1](https://doi.org/10.1145/1066116.1189038)
- [Source 2](https://www.usenix.org/conference/mobisys2003/reservations-conflict-avoidance-mobile-database-system)
- [Source 3](https://www.usenix.org/legacy/events/mobisys03/tech/full_papers/preguica/preguica_html/index.html)
- [Source 4](https://novaresearch.unl.pt/en/publications/reservations-for-conflict-avoidance-in-a-mobile-database-system-2/)
