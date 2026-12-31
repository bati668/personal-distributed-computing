# P348 — Veritas and policy-replay identifiability

Date: 2026-12-31 JST. Milestone ID: 1 (Open). Starting revision: 3c3ccb8615b82964ec4d7fced441e2da8b6020b5. Evidence class: literature and artifact documentation, not execution.

## Search and identity
Queries: "Veritas trace driven simulation 2208.12596"; "Veritas CausalSim network simulation"; "Veritas: Answering Causal Queries from Video Streaming Traces SIGCOMM DOI"; "Veritas Bothra SIGCOMM 2023 pdf Purdue". The official SIGCOMM program confirms the paper and functional artifact badge; DBLP and author artifact agree on the conference DOI. DOI resolver and author publication-list page could not be opened directly. The arXiv v1 PDF was accessible; pages 1, 9 and 11 visually checked and relevant text inspected. The numerical evidence below is specifically from the 2022 preprint, not asserted identical to the final proceedings. No title/project/DOI/arXiv identity match in the 347-entry index. No exhaustive semantic deduplication.

## Source extraction
Preprint sections 3.3 and 4.1: use packet-transport state and chunk timing/size observations to infer a distribution over latent capacity; simulate the changed policy on sampled capacity paths. Counterfactual emulation uses FCC traces, Mahimahi, ten-minute video, 80 ms end-to-end delay, capacity 3–8 Mbps, default MPC and 5 s buffer. Five posterior capacity paths by default are not five independent network sessions. Section 4.4: the Fugu comparison trains on 100 FCC traces and evaluates on 30 separate traces with randomized chunk quality; Veritas uses only prior chunks for this interventional prediction. Thus no RCT requirement for training does not imply no intervention needed for evaluation. Section 4.3 and Figure 11: small chunks relative to bandwidth-delay product leave many capacity paths consistent with observed transfer rates, and the estimates can be optimistic. Do not infer device resource costs or general causality from video emulation.

## Artifact review
Upstream https://github.com/Purdue-ISL/Veritas and LICENSE inspected: MIT software license, copyright 2023 Purdue-ISL. README documents Ubuntu 22.04, Python/Conda setup, training and inference scripts, Mahimahi emulation, downloadable datasets and input hashes. The stated workflow fits and infers on the same sessions for latent reconstruction; this is not evidence of out-of-session predictive generalization. The official SIGCOMM program shows artifact available and functional badges, not PDC independent reproduction. Dataset licensing, dependency compatibility, exact revision, actual runtime, CPU/GPU and memory cost remain unverified. No download, setup, execution, or adoption.

## Transfer to PDC
Compare the prior [CausalSim audit](2026-12-31-p347-causal-trace-assumptions.md). A known observation mechanism can reduce data-collection burden, but its validity and identifiability must be checked. For a simplified transfer T=max(L,S/B), fixed L and S imply that if T=L then any B>=S/L gives the same observation. This is an illustrative algebraic counterexample, not Veritas's transport model or a measured result. A higher-volume counterfactual can distinguish capacities hidden by the original small transfer. For PDC, use separate timestamps and calibrated observation mechanisms for network, queue, execution and durability; retain alternative compatible states rather than presume a unique reconstruction. See [provisional gap](../research_gaps/2026-12-31-policy-replay-identifiability.md). No new evaluation criteria or accepted comparator.

Primary references: https://conferences.sigcomm.org/sigcomm/2023/program.html

https://doi.org/10.1145/3603269.3604828

https://dblp.org/rec/conf/sigcomm/Bothra0R023

https://arxiv.org/abs/2208.12596

https://arxiv.org/pdf/2208.12596

https://github.com/Purdue-ISL/Veritas

https://github.com/Purdue-ISL/Veritas/blob/main/LICENSE
