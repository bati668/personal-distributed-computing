# P347 — CausalSim: A Causal Framework for Unbiased Trace-Driven Simulation

- Authors: Abdullah Alomar, Pouya Hamadanian, Arash Nasr-Esfahany, Anish Agarwal, Mohammad Alizadeh, Devavrat Shah.
- Venue: USENIX NSDI 2023, pp. 1115–1147; Best Paper Award.
- DOI: not located in publisher or DBLP metadata. Canonical identity: proceedings URL. arXiv:2201.01811 is the same work, not an additional paper.
- Access: 2026-12-31 JST; publisher proceedings text (sections 3–5, 6.3–6.4, 7–8, Appendix D) and page images 1119, 1126–1127, publisher metadata and DBLP.
- Relevance: RQ1/RQ3 evaluation methodology; heterogeneous execution placement and action-dependent measurements. Not a PDC application experiment.
- Method: use randomized policy trajectories to infer policy-invariant latent conditions and model how actions affect observed traces. In a synthetic eight-server setup, 5,000 trajectories of 1,000 steps, 16 policies, known queue model; evaluate 120 source/target pairs over eight target policies.
- Reported median MAPE across pairs: CausalSim 24.4% processing time and 27.0% latency; supervised-learning simulator 124.3% and 467.8%, respectively (section 6.4, Figure 8). These are prediction errors, not scheduler performance gains.
- Limits: exogenous latent factors, randomized training data, theoretical rank/measurement assumptions, no universal guarantee for the practical neural estimator; server experiment synthetic with known queue dynamics. Neither real PDC recoverability nor energy measured.
- Sources:
  - https://www.usenix.org/conference/nsdi23/presentation/alomar
  - https://www.usenix.org/system/files/nsdi23-alomar.pdf
  - https://dblp.org/rec/conf/nsdi/AlomarHNAAS23
  - https://arxiv.org/abs/2201.01811
  - https://github.com/CausalSim/Unbiased-Trace-Driven-Simulation
- Evidence: [causal trace assumptions](../evidence/2026-12-31-p347-causal-trace-assumptions.md).
