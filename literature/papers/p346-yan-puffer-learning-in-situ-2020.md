# P346 — Learning in situ: a randomized experiment in video streaming

- Authors: Francis Y. Yan, Hudson Ayers, Chenzhi Zhu, Sadjad Fouladi, James Hong, Keyi Zhang, Philip Levis, Keith Winstein.
- Venue: USENIX NSDI 2020, pp. 495–511, February 25–27, 2020.
- DOI: not located in publisher or institutional metadata; canonical identity is the USENIX proceedings URL. arXiv:1906.01113 is an earlier version of the same work, not another paper.
- Access: 2026-12-31 JST; Stanford-hosted proceedings text relevant sections and page images (Figure 1 and Appendix B), publisher record, official dataset description.
- Relevance: RQ1/RQ3 adjacent methodology (real-world network adaptation and telemetry availability), not a direct PDC task or comparator.
- Method: blinded session-level randomized assignment among ABR algorithms; principal 2019 analysis includes 637,189 eligible streams, 13.1 client-years. Fugu combines deployment-trained probabilistic chunk-time prediction with model predictive control.
- Reported results: Fugu stall time 0.13%, mean SSIM 16.64 dB; BBA 0.19%, 16.56 dB; RobustMPC-HM 0.12%, 16.01 dB (Figure 1). Fugu does not dominate every outcome.
- Limits: live video, selection/exclusions and contact-loss truncation, heavy-tailed uncertainty, action-dependent traffic; neither user task equivalence nor recoverability after host loss is tested. No raw data, code execution or independent reproduction by PDC.
- Sources: 
  - https://www.usenix.org/conference/nsdi20/presentation/yan
  - https://sing.stanford.edu/site/assets/publications/puffer-nsdi20.pdf
  - https://puffer.stanford.edu/data-description/
  - https://arxiv.org/abs/1906.01113
  - https://github.com/StanfordSNR/puffer/wiki/Documentation
- Evidence: [arrival and replay audit](../evidence/2026-12-31-p346-puffer-arrival-and-policy-replay.md).
