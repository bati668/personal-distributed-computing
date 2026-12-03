# P051: Follow the Sun through the Clouds: Application Migration for Geographically Shifting Workloads

- Authors: Zhiming Shen, Qin Jia, Gur-Eyal Sela, Ben Rainero, Weijia Song, Robbert van Renesse, Hakim Weatherspoon
- Year: 2016
- Publication: SoCC 2016
- DOI: 10.1145/2987550.2987561
- Evidence depth: `full_text_relevant_sections`
- Screened: 2026-12-04
- Independently reproduced: no
- Provenance: [review record, entry 1](../evidence/2026-12-04-mobility-and-offline-authority.md)

Sections 4–5 and Figures 4–6: nested VMs, overlay networking and coordinated storage enable inter-provider live migration. A three-node ZooKeeper experiment used Virginia/Taiwan cloud regions and a week-long MSN workload trace replayed 30 times faster than real time; a Cassandra cluster moved from Amazon Virginia to Google Taiwan with roughly five seconds of service interruption. Migration costs are not accelerated in the trace, and nested virtualization imposes overhead. The original host and storage/network infrastructure cooperate; this is not recovery after simultaneous loss of the source and its control plane.

## Sources

- [Source 1](https://doi.org/10.1145/2987550.2987561)
- [Source 2](https://www.cs.cornell.edu/~weijia/papers/p141-shen.pdf)
