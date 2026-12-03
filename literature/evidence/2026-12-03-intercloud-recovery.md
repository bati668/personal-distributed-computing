# Intercloud recovery and revocable capacity — 2026-12-03

Milestone ID: 1. Starting revision: `6bb49807697e8af88cdf8d440a1eafd43b26fb8f`. Selected the previous iteration's cross-provider procurement and interruption-aware recovery leads. Three newly screened distinct peer-reviewed works; 50 cumulative. No experiment executed here.

## Search and screening

Queries: "SkyPilot intercloud broker cloud computing NSDI 2023 SkyPilot paper"; "SkyServe serving across regions clouds spot instances NSDI paper"; "SpotCheck designing derivative IaaS clouds spot instances NSDI paper"; "SkyPilot managed spot jobs checkpoint recovery cloud intercloud scheduling spot instances paper SkyPilot NSDI 2023 evaluation"; "multi cloud spot instances checkpointing scheduling jobs cloud paper spot instance cross cloud ExoSphere". Accessed 2026-12-03. Included directly relevant peer-reviewed systems with inspectable methods. Compared titles and DOI against the 47-work index; preprints/technical reports of the same work and software docs are not additional works. This bounded search is not exhaustive. No current market prices inferred.

## 1. P048 — SkyPilot: An Intercloud Broker for Sky Computing

NSDI 2023; DOI not located in publisher record. Depth: full_text_relevant_sections. [Paper record](../papers/p048-skypilot-2023.md).

Appendix A.2 and Table 5 compare simultaneous V100 BERT training runs (30 epochs, 0.5 GB input, 1.5 GB checkpoints in persistent storage): AWS on-demand $61.2/20 h, single AWS spot region $21.8/34 h, AWS/GCP broker $18.4/21 h, including checkpoint and transfer costs. Broker resumes using a checkpoint in another cloud. This particular run is not a population estimate. Section 6 reports multi-minute provisioning frustrating interactive debugging; cluster reuse mitigates it. PDC needs interactive work and failures that deny checkpoint access, not only loss of compute.

Primary sources: [1](https://www.usenix.org/conference/nsdi23/presentation/yang-zongheng), [2](https://www.usenix.org/system/files/nsdi23-yang-zongheng.pdf).

## 2. P049 — SpotCheck: Designing a Derivative IaaS Cloud on the Spot Market

EuroSys 2015; DOI 10.1145/2741948.2741953. Depth: full_text_relevant_sections. [Paper record](../papers/p049-spotcheck-2015.md).

Sections 5–6 use nested VMs, backup servers and bounded migration with a 30 s bound under the historical EC2 warning model. Real EC2/local microbenchmarks use TPC-W and SPECjbb2005; historical April–October 2014 spot-price replay uses measured overhead and assumed 23 s downtime per migration. The stable single-pool case estimates $0.015 versus $0.07 per VM-hour and 99.9989% availability. Not a six-month continuous measurement or universal guarantee. Backup dependence, correlated revocations, historical pricing and warning assumptions limit transfer to PDC.

Primary sources: [1](https://doi.org/10.1145/2741948.2741953), [2](https://people.cs.pitt.edu/~stl86/papers/eurosys15.pdf).

## 3. P050 — SkyServe: Serving AI Models across Regions and Clouds with Spot Instances

EuroSys 2025; DOI 10.1145/3689031.3717459. Depth: preprint_full_text_relevant_sections_published_metadata. [Paper record](../papers/p050-skyserve-2025.md).

Author manuscript v2, section 5: simultaneous AWS experiments compare Llama-2-70B/vLLM and OPT-6.7B/SpotServe setups against serving alternatives using Chatbot Arena prompts. Failed requests retry with failure time included. Four experiments span 91–100% and 45–46% spot obtainability in the baseline region. Published abstract reports 43% average cost reduction versus on-demand and P99 latency improvement 2.1x versus other systems (different comparisons). Trace replay includes AWS/GCP and synthetic/real workloads; real end-to-end runs were AWS, not a simultaneous multi-provider deployment. Serving retry is not equivalent to preserving arbitrary user workflow state or externally committed effects; final publisher full text not inspected.

Primary sources: [1](https://doi.org/10.1145/3689031.3717459), [2](https://arxiv.org/html/2411.01438v2), [3](https://arxiv.org/abs/2411.01438).

The SkyPilot PDF Appendix A.2/Table 5 and SpotCheck PDF Figures 10–11 and surrounding text were visually inspected. SkyServe author v2 HTML was inspected in sections 3/5 as accessible (not the final publisher full text). [SkyPilot managed jobs documentation](https://docs.skypilot.ai/en/stable/examples/managed-jobs.html) additionally distinguishes restart from user-supplied persistent checkpoints; it is supporting documentation, not a counted paper. No software installation, cloud deployment, independent reproduction or proof check.

## Interpretation

Cross-cloud placement, checkpoint migration and hedged capacity already exist; the prior joint procurement/state-management gap must be narrowed. The remaining candidate concerns carried user state and authority discontinuity; see [gap record](../research_gaps/2026-12-03-intercloud-recovery-gaps.md). No novelty established, no new hypothesis or baseline adopted. H1–H3 stay proposed.
