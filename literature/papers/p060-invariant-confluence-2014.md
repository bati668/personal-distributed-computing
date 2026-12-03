# P060: Coordination Avoidance in Database Systems

- Authors: Peter Bailis, Alan Fekete, Michael J. Franklin, Ali Ghodsi, Joseph M. Hellerstein, Ion Stoica
- Year: 2014
- Publication: PVLDB 8(3), 185–196, 2014 (VLDB 2015 conference)
- DOI: 10.14778/2735508.2735509
- Evidence depth: `full_text_relevant_sections`
- Screened: 2026-12-04
- Independently reproduced: no
- Provenance: [review record, entry 3](../evidence/2026-12-04-invariant-confluence-and-mobisnap.md)

Sections 4–6: under the stated database model, coordination-free, available, convergent, invariant-preserving execution is possible exactly when valid states reachable from a common ancestor remain valid when merged. The prototype separates locally coordinated order-ID allocation from distributed execution. TPC-C New-Order tests default to eight EC2 cr1.8xlarge servers, three 120-second runs; authors report 12.74M transactions/s at 200 servers, without running their 2PL comparator at that scale. The result is not a full mixed TPC-C workload or a mobile experiment; no adversarial replicas, external effects or independent proof check here.

## Sources

- [Source 1](https://doi.org/10.14778/2735508.2735509)
- [Source 2](https://www.vldb.org/pvldb/vol8/p185-bailis.pdf)
- [Source 3](https://dblp.org/rec/journals/pvldb/BailisFFGHS14.html)
