# P089: Distributed Speculative Execution for Resilient Cloud Applications

- Authors: Li, Chandramouli, Bernstein, Madden
- Year: 2026
- Publication: USENIX OSDI 2026, pp. 2027–2045
- DOI: Not confirmed
- Evidence depth: `full_text_relevant_sections`
- Screened: 2026-12-04
- Independently reproduced: no
- Provenance: [review record](../evidence/2026-12-04-speculation-and-interaction.md)

libDSE overlaps persistence and communication using tracked speculative dependencies and recovery. Azure experiments compare against speculation-disabled implementation and established workflow systems; long persistence-bound workflows can achieve order-of-magnitude latency gains. Irreversible external effects require a commit barrier. No device or human-workflow experiment; exact cloud reproduction not authorized.

## Sources

- https://www.usenix.org/conference/osdi26/presentation/li-tianyu
- https://www.usenix.org/system/files/osdi26-li-tianyu.pdf
