# P250: RRC: Responsive Replicated Containers

- Authors: Diyu Zhou, Yuval Tamir.
- Venue: USENIX ATC, July 11–13, 2022, pp. 85–100.
- DOI: not located in USENIX or DBLP publication metadata; canonical DBLP identity conf/usenix/ZhouT22.
- Screened: 2026-12-22 JST.
- Evidence depth: full_text_relevant_sections; proceedings PDF and rendered pages inspected.
- Independently reproduced: no.
- Evidence: [replay latency and recovery rate](../evidence/2026-12-22-p250-rrc-replay-latency-and-recovery-rate.md).

Provisional inclusion for RQ2/RQ3: periodic container checkpoints plus nondeterminism logs and a preprovisioned backup enable live continuation after primary fail-stop faults, not merely historical replay. Race mitigation increases replay duration; a small checkpoint interval does not guarantee short wall-clock replay. Hardware, network, runtime, fault, and output-oracle assumptions constrain applicability. No implementation adopted or reproduced.

## Sources
- https://www.usenix.org/conference/atc22/presentation/zhou-diyu
- https://www.usenix.org/system/files/atc22-zhou-diyu.pdf
- https://dblp.org/rec/conf/usenix/ZhouT22.html
- https://zhou-diyu.github.io/publications/
