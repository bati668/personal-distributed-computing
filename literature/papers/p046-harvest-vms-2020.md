# P046: Providing SLOs for Resource-Harvesting VMs in Cloud Platforms

- Authors: Pradeep Ambati, Inigo Goiri, Felipe Frujeri, Alper Gun, Ke Wang, Brian Dolan, Brian Corell, Sekhar Pasupuleti, Thomas Moscibroda, Sameh Elnikety, Marcus Fontoura, Ricardo Bianchini
- Year: 2020
- Publication: OSDI 2020
- DOI: Not located in publisher record; use canonical USENIX work URL (not_found_in_publisher_record)
- Evidence depth: `full_text_relevant_sections`
- Screened: 2026-12-03
- Independently reproduced: no
- Provenance: [review record, entry 3](../evidence/2026-12-03-dynamic-resource-acquisition.md)

Sections 7.4–7.5 study elastic CPU capacity on Azure, including a 100-VM Hadoop canary running TeraGen/TeraSort for over one week; cost estimates across 25 clusters assume 5.5 minutes recovery per eviction and discounted extra cores. The estimated cost per useful core-hour is 91% lower than regular VMs on average at extra-core price ratio 0.5 relative to evictable minimum cores; 34–47% below standard evictable VMs. These are modeled costs, not a current retail price. SLOs are population-level predictions rather than per-VM guarantees. CPU-only harvesting, fixed memory and workload parallelism constrain benefit; interactive quality, cross-provider failures and credential portability are not tested. Cheap borrowed capacity may disappear precisely when it is needed; recovery and deadlines must be costed.

## Sources

- [Source 1](https://www.usenix.org/conference/osdi20/presentation/ambati)
- [Source 2](https://files.usenix.org/s3fs-public/cdn/osdi20-paper-ambati.pdf)
