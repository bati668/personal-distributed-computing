# P023/P024 — version and resource-boundary audit

Date: 2026-12-13 JST. Milestone ID: 1 (open). Starting revision: `0c94100a2eeaed04eee34e349c93e94055997c8d`. Additional spending: JPY 0. Targeted source remediation, not independent reproduction.

## Search and access

Queries: "EdgeShard" "13119" "13131" pdf Zhang IEEE; "CE-CoLLM" "316" "323" pdf Jin Wu ICWS 2025; "EdgeShard" "3524255" full text published; "CE-CoLLM" "00046" full text published; "CE-CoLLM" Hongpeng Jin pdf FIU ICWS; site:github.com/mlsysx/CE-CoLLM license edge cloud inference. Known-item search; retrieval denominator unknown. Same works as [original review](2026-12-03-multitier-ai.md) and [card audit](2026-12-05-card-audit-multitier-latency.md); no new registration.

- P023 DOI [10.1109/JIOT.2024.3524255](https://doi.org/10.1109/JIOT.2024.3524255): [PolyU archive](https://ira.lib.polyu.edu.hk/handle/10397/118711) identifies a final accepted manuscript (3.84 MB). PDF link failed retrieval; IEEE document 10818760 returned a browser verification page. [arXiv history](https://arxiv.org/abs/2405.14371) has only May 2024 v1, four authors versus five on the journal record. Treat the versions as one work, not interchangeable methods. No final methods newly verified. Archive rights restrict redistribution; no PDF copied to this repository.
- P024 DOI [10.1109/ICWS67624.2025.00046](https://doi.org/10.1109/ICWS67624.2025.00046): IEEE document 11169709 returned a verification page. [arXiv version history](https://arxiv.org/abs/2411.02829) identifies a June 8, 2025 v2 marked forthcoming at ICWS. Newly inspected [v2 HTML](https://arxiv.org/html/2411.02829v2), sections III-B–D and IV, Tables I–II. This is a later author manuscript, not verified publisher text. Earlier v1 remains recorded. No PDF contents retrieved this iteration.

## P024 method and interpretation

V2 describes proactively uploading intermediate activations during edge computation and retaining cloud KV state. Its main timing evaluation uses a 7B early-exit model, one A100 GPU at each tier, 100 prompts per dataset, up to 100 generated tokens per prompt, five repetitions. Table I totals are cumulative times for 100 prompts. The collaborative mode uses confidence threshold 0.8.

The Alpaca cloud-only and collaborative mean totals are 370.166 and 319.057 s; XSum totals are 392.466 and 375.999 s. The cloud-only comparator has no edge GPU computation. These are timing comparisons under the authors' configurations, not matched total resource budgets. Cloud compute time displacement does not demonstrate total monetary or energy savings. Proactive uploading is itself prior art for H1/H2; do not assert novelty for overlapping context transfer and computation.

Table II measures different downstream quality metrics. BoolQ exact-match scores are 0.490 standalone, 0.658 collaborative, 0.646 cloud-only. Thus standalone is 15.6 percentage points below cloud-only (24.1% relative reduction, descriptive arithmetic). The other standalone scores are also lower than cloud-only in the table. No equivalence margin or interval for that contrast is established here; do not interpret the manuscript's qualitative description of a small loss as a general guarantee. V2 accuracy tasks differ from the v1 quality evaluation; do not pool their scores or count them as independent studies.

PDC implication (provisional, not a new hypothesis or acceptance rule): test useful quality-checked task completion and distinguish offline inference availability from recoverable task state or authoritative external effects. Pre-uploading state could also transfer data that will never be needed by the cloud; bytes, wasted preparation, security and invalidation need accounting. The authors' latency numbers do not establish recovery after borrowed-host departure, real phone resource use, or human review/correction cost. Existing [gap record](../research_gaps/2026-12-03-multitier-ai-gaps.md) already captures task-level placement versus completion; no claim of a new research gap is made.

## Artifact feasibility

V2 links [CE-CoLLM code](https://github.com/mlsysx/CE-CoLLM); direct web retrieval and GitHub connector lookup failed (404 on connector, not proof of nonexistence). Author-linked model repositories are accessible: [edge file listing](https://huggingface.co/hopenjin/CE-CoLLM_Edge_LLM_Partition/tree/main) reports 15.2 GB; [cloud listing](https://huggingface.co/hopenjin/CE-CoLLM_Cloud_LLM_Partition/tree/main) reports 20.3 GB. Sum 35.5 GB of displayed repository sizes, not runtime RAM or download measurement. Model and code license compatibility remains unverified; no weights/code downloaded or executed and no adoption. No paid resources.

## Disposition

Retain P023 and P024 with their existing author-manuscript evidence category. P024 has a new version-specific methodological note; P023 has an inaccessible accepted-manuscript lead. No index change, scientific experiment, proof, independent reproduction, milestone closure, comparator adoption or validated claim.
