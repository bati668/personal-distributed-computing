# Mobile transaction reservations and invariant confluence — 2026-12-04

Milestone ID: 1. Starting revision: `307bc29ae7758c330a75314b4d8885d70ecc6896`. Search date: 2026-12-04. Queries: "Mobisnap mobile transactions reservations Preguica paper"; "Bailis coordination avoidance database systems invariant confluence VLDB paper"; "mobile disconnected operations reservations conflict avoidance mobile databases Mobisnap reservations paper"; DOI/title queries for each record. Include separately published primary works with identifiable metadata and directly relevant sections; exclude duplicate versions, thesis restatements and abstract-only leads. P058 and P059 are distinct publications on the same system, not independent replications. P058 conference year is 2000, publisher online date 2001. P060 journal publication year is 2014, conference 2015.

## 1. P58 — Mobile Transaction Management in Mobisnap

ADBIS-DASFAA 2000, LNCS 1884, pp. 379–386 (publisher online date 2001-01-01). DOI: 10.1007/3-540-44472-6_33. Evidence depth: preprint_full_text_relevant_sections_published_metadata.

Sections 2–3 describe cached committed and tentative views, delayed server execution of application-specific transaction programs, and notifications that can reach users after switching devices. Reservations cover divisible resources, insertion slots, exclusive changes, and use of a particular value. A local guarantee is conditional on complete dependencies and delivery before lease expiry. The paper is primarily a design description using sales/calendar examples, not a measured performance comparison. Author-hosted text inspected; publisher full text was subscription-only. Related to P059 but a separate earlier conference work; do not treat the two as independent system evaluations.

- https://doi.org/10.1007/3-540-44472-6_33
- https://link.springer.com/chapter/10.1007/3-540-44472-6_33
- https://asc.di.fct.unl.pt/~nmp/pubs/adbis-2000.pdf

## 2. P59 — Reservations for Conflict Avoidance in a Mobile Database System

MobiSys 2003, pp. 43–56. DOI: 10.1145/1066116.1189038. Evidence depth: full_text_relevant_sections.

Sections 4–6 distinguish guaranteed preconditions from exact results, and evaluate static/dynamic reservations in a simulated sales workload: 8 or 50 clients, 12 hours, 10 runs averaged, 30% end-to-end unavailability, same request events for comparison. With inaccurate demand predictions (55% average deviation), dynamic allocation without initial reservations reportedly exceeded 80% locally guaranteed and 95% immediately guaranteed relative to the failure-free maximum, not all submitted orders. Immediate includes connected server requests; the paper does not measure real phone performance. Leases last through the experiment; one server grants rights; security and server overhead remain open. Java/Oracle prototype exists but these results are simulation.

- https://doi.org/10.1145/1066116.1189038
- https://www.usenix.org/conference/mobisys2003/reservations-conflict-avoidance-mobile-database-system
- https://www.usenix.org/legacy/events/mobisys03/tech/full_papers/preguica/preguica_html/index.html
- https://novaresearch.unl.pt/en/publications/reservations-for-conflict-avoidance-in-a-mobile-database-system-2/

## 3. P60 — Coordination Avoidance in Database Systems

PVLDB 8(3), 185–196, 2014 (VLDB 2015 conference). DOI: 10.14778/2735508.2735509. Evidence depth: full_text_relevant_sections.

Sections 4–6: under the stated database model, coordination-free, available, convergent, invariant-preserving execution is possible exactly when valid states reachable from a common ancestor remain valid when merged. The prototype separates locally coordinated order-ID allocation from distributed execution. TPC-C New-Order tests default to eight EC2 cr1.8xlarge servers, three 120-second runs; authors report 12.74M transactions/s at 200 servers, without running their 2PL comparator at that scale. The result is not a full mixed TPC-C workload or a mobile experiment; no adversarial replicas, external effects or independent proof check here.

- https://doi.org/10.14778/2735508.2735509
- https://www.vldb.org/pvldb/vol8/p185-bailis.pdf
- https://dblp.org/rec/journals/pvldb/BailisFFGHS14.html

## Interpretation

A locally preserved intent, a guaranteed outcome conditional on a lease, and a committed external operation are different observations. Database merge guarantees depend on the chosen invariant and operation semantics, not simply on the availability of a carried computer. These papers are strong competing approaches for RQ2/RQ3. No PDC experiment, independent reproduction or formal proof check took place. No claim of novelty.

[Gap assessment](../research_gaps/2026-12-04-invariant-confluence-and-mobisnap-gaps.md)
