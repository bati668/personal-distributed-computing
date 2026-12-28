# P313: Swift: Expedited Failure Recovery for Large-Scale DNN Training

- Authors: Yuchen Zhong, Guangming Sheng, Juncheng Liu, Jinhui Yuan, Chuan Wu
- Publication: IEEE Transactions on Parallel and Distributed Systems 35(9), 1644–1656 (September 2024).
- DOI: 10.1109/TPDS.2024.3429625
- Evidence depth: `preprint_full_text_relevant_sections_published_metadata` (author-hosted manuscript plus official publication metadata; exact publisher version not verified).
- Screened: 2026-12-28
- Independently reproduced: no
- [Evidence](../evidence/2026-12-28-p313-swift-log-capacity-cascading-failure.md)

RQ2/RQ3 analog: selective replay logging and global checkpoints trade retention storage for recovery scope. Cascading recovery is described; the reviewed macrobenchmark injects one machine failure. Training infrastructure assumptions do not imply equivalent behavior on borrowed heterogeneous PDC hosts. No comparator adoption.

## Sources
- https://doi.org/10.1109/TPDS.2024.3429625
- https://www.computer.org/csdl/journal/td/2024/09/10601499/1YGs8fX32Cc
- https://hub.hku.hk/handle/10722/359567
- https://i2.cs.hku.hk/~cwu/papers/yczhong-tpds24.pdf
