# P048: SkyPilot: An Intercloud Broker for Sky Computing

- Authors: Zongheng Yang, Zhanghao Wu, Michael Luo, Wei-Lin Chiang, Romil Bhardwaj, Woosuk Kwon, Siyuan Zhuang, Frank Sifei Luan, Gautam Mittal, Scott Shenker, Ion Stoica
- Year: 2023
- Publication: NSDI 2023
- DOI: Not located in publisher record; use canonical USENIX URL
- Evidence depth: `full_text_relevant_sections`
- Screened: 2026-12-03
- Independently reproduced: no
- Provenance: [review record, entry 1](../evidence/2026-12-03-intercloud-recovery.md)

Appendix A.2 and Table 5 compare simultaneous V100 BERT training runs (30 epochs, 0.5 GB input, 1.5 GB checkpoints in persistent storage): AWS on-demand $61.2/20 h, single AWS spot region $21.8/34 h, AWS/GCP broker $18.4/21 h, including checkpoint and transfer costs. Broker resumes using a checkpoint in another cloud. This particular run is not a population estimate. Section 6 reports multi-minute provisioning frustrating interactive debugging; cluster reuse mitigates it. PDC needs interactive work and failures that deny checkpoint access, not only loss of compute.

## Sources

- [Source 1](https://www.usenix.org/conference/nsdi23/presentation/yang-zongheng)
- [Source 2](https://www.usenix.org/system/files/nsdi23-yang-zongheng.pdf)
