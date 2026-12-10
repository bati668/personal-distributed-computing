# P184: ExoFlow: A Universal Workflow System for Exactly-Once DAGs

- Authors: Siyuan Zhuang, Stephanie Wang, Eric Liang, Yi Cheng, Ion Stoica
- Publication: USENIX OSDI 2023, pp. 269–286
- DOI: unknown; neither proceedings BibTeX nor DBLP supplies one.
- Screened: 2026-12-11 JST
- Evidence depth: `full_text_relevant_sections`
- Independently reproduced: no
- Provenance: [method review](../evidence/2026-12-11-p184-recovery-dependency-boundary.md)

Recovery and execution are separated. Task dependency and semantic information enables selective checkpointing and rollback after execution-cluster loss, assuming surviving accessible durable storage and appropriate application semantics. This is a strong competing approach for RQ2/RQ3, not evidence of offline phone-side recovery.

## Sources
- https://www.usenix.org/conference/osdi23/presentation/zhuang
- https://www.usenix.org/system/files/osdi23-zhuang.pdf
- https://dblp.org/rec/conf/osdi/ZhuangWLCS23.html
- https://github.com/suquark/ExoFlow
