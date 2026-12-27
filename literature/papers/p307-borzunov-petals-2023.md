# P307: Distributed Inference and Fine-tuning of Large Language Models Over The Internet

- Authors: Alexander Borzunov, Max Ryabinin, Artem Chumachenko, Dmitry Baranchuk, Tim Dettmers, Younes Belkada, Pavel Samygin, Colin Raffel
- Publication: NeurIPS 2023, main conference track
- DOI: [10.52202/075280-0540](https://doi.org/10.52202/075280-0540)
- Evidence depth: `full_text_relevant_sections`
- Screened: 2026-12-27
- Independently reproduced: no
- [Evidence](../evidence/2026-12-27-p307-petals-client-state-recovery.md)

Official proceedings and publication PDF sections 3.2, 4.1–4.2, conclusion and Appendix H inspected; page images 5, 8 and 9 checked. Relevant to RQ2/RQ3: client-retained intermediate activations support reconstruction of lost server-side attention state at an available replacement. Not a demonstration of durable task custody, offline operation, or secure execution on arbitrary borrowed hosts. The quantitative fault test resets pipeline stages on one physical machine, with qualitative random-server shutdown checks reported separately. Code and MIT license identified on current upstream main; historical revision, dependencies, model terms and actual execution remain unverified.

## Sources
- https://proceedings.neurips.cc/paper_files/paper/2023/hash/28bf1419b9a1f908c15f6195f58cb865-Abstract.html
- https://proceedings.neurips.cc/paper_files/paper/2023/file/28bf1419b9a1f908c15f6195f58cb865-Paper-Conference.pdf
- https://arxiv.org/abs/2312.08361
- https://github.com/bigscience-workshop/petals
