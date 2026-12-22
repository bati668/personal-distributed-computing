# P266 — Local recovery and partial snapshot in distributed stateful stream processing

Takdir, Hiroyuki Kitagawa, Toshiyuki Amagasa. Knowledge and Information Systems 67, 9407–9435 (2025), published 2025-06-30. DOI: 10.1007/s10115-025-02509-z. [Publisher full-text HTML](https://link.springer.com/article/10.1007/s10115-025-02509-z). Accessed 2026-12-23 JST. Publication-format relevant sections inspected; PDF and figure images not retrieved. 

RQ2: partial checkpoints and selective recovery already have implemented prior art. The study measures recovery on Flink 1.14, not cross-device task migration. Different recovery layouts use different numbers of task managers and retain in-flight messages; timing gains alone do not identify equal-resource cost improvements. See [evidence](../evidence/2026-12-23-p266-recovery-placement-cost-boundary.md) for conditions, counterevidence and limitations. Provisional inclusion; no PDC reproduction or adoption.

The article explicitly extends the 2022 RegSnap workshop work (DOI 10.1109/BigData55660.2022.10020607). Neither identity appeared in the pinned index by title/DOI/RegSnap string; count the journal work once, not its predecessor as a separate new entry in this pass.
