# Multi-tier AI, resource placement, and speculative correction — 2026-12-03

Milestone ID: 1

Status: literature screening; no project experiment or independent reproduction. Starting revision: `ba7f810a89b32c9356193ccefa89b5fb6a1a12da`. Additional spending: JPY 0.

## Search and inclusion

Targeted searches: "The Duality of Carry and Find Satyanarayanan 2026 paper"; "10.1109/MPRV.2026.3676231 Satyanarayanan full text"; "Real-Time Fusion of Device, Cloudlet Dong Xu Pillai 2026"; "edge cloud mobile device LLM inference collaborative systems EdgeShard"; "CE-CoLLM Jin Wu DOI conference"; "Does Accurate Real-Time AI Need Edge Offload Dong Satyanarayanan 2025". Search date: 2026-12-03. Primary author/proceedings text or author preprint with publisher identity preferred; alternate versions counted once. The search is targeted, not exhaustive.

Three distinct works added; 24 cumulative screened records. One final workshop paper and two author preprints of identified published works inspected in relevant sections. The latter are not assertions that final published experimental details match the preprints.

## 1. P022 — Real-Time Fusion of Device, Cloudlet & Cloud AI

Dong, Xu, Pillai, Klatzky and Satyanarayanan (June 2026), EdgeSys/MobiSys Workshops, DOI [10.1145/3812836.3814780](https://doi.org/10.1145/3812836.3814780). [Author PDF](https://www.cs.cmu.edu/~satya/docdir/edgesys26-final62.pdf), sections 5–6; page images 1, 4 and 5 inspected.

The Correctable Operation (C-Op) pattern starts provisional action using a quick local prediction and lets a later remote result correct it. The authors use a robot observing replayed bus videos: 70 clips (35 matching and 35 nonmatching target routes), local YOLO/Tesseract on Tachyon versus cloud GPT-4o. Three runs produce the reported means and standard deviations (Figure 10): local 51% ±2%, remote 74% ±5%, combined 83% ±1%. Figure 11 shows 3% ±2% overall cases where remote correction misled the action. Mean per-frame delays were 360 ms local and 1420 ms remote (Figure 9). This is a two-tier case study of a three-tier concept, with selected clips and reversible motion, not human knowledge work. Repeated runs are not independent deployments or users; no inferential test was performed here. Remote corrections may be stale and some physical effort cannot be recovered. PDC implication: investigate deadlines, version/freshness and reversibility when merging asynchronous results; do not claim generic multi-tier inference is novel.

## 2. P023 — EdgeShard

Zhang et al., IEEE IoT Journal 12(10), 13119–13131 (2025), online 2024-12-31. [Publisher](https://doi.org/10.1109/JIOT.2024.3524255); [author preprint v1, 2024](https://arxiv.org/html/2405.14371v1), sections IV–V, Tables III–IV. The authors optimize device selection and partitioning of model layers, targeting latency and throughput.

Preprint experiment uses 12 Jetson AGX Orin units, two Orin NX units and one RTX 3090 server, 32 input tokens and 96 generated tokens from WikiText-2, Llama2 7B/13B/70B in full precision, with traffic shaping. In the overall comparison the source-to-cloud link is 1 Mbps and other compute links are 50 Mbps with 20% variance. Table IV reports 7B latency 75.88 ms/token versus 140.34 for Edge-Solo; throughput 52.45 versus 24.36 tokens/s. These throughput runs use the maximum supported batch size for each configuration. The authors omit cloud-only in this preprint comparison, citing privacy motivation; this is not proof of privacy or a comparison with equally provisioned cloud-only inference. No actual smartphone or WAN mobility evidence was extracted. Publisher abstract reports best-case improvements, not general effects. PDC implication: resource selection and sharding are prior art; measure aggregate resources, communication, and useful task quality, not just token throughput.

## 3. P024 — CE-CoLLM

Jin and Wu, IEEE ICWS (July 2025), pp. 316–323. DOI 10.1109/ICWS67624.2025.00046, [publisher abstract](https://ieeexplore.ieee.org/abstract/document/11169709); [author preprint v1, 2024](https://arxiv.org/html/2411.02829v1), sections 4–5.

The method uses confidence-driven early exits and a cloud context manager to limit repeated intermediate-state transfers, with edge-only and collaborative modes. Preprint tests an early-exit 7B model on separate NVIDIA A100 GPUs for edge and cloud, with five repetitions; 100 randomly selected prompts each from Alpaca and XSum in the single-edge experiment, plus quality datasets. The publisher reports up to 13.81% lower total inference time and over 84.53% cloud workload displacement. Do not interpret the latter as total system cost reduction; the preprint abstract uses cost wording, but the final publisher abstract describes shifted workload. Neither A100 edge hardware nor confidence-based exits establish feasible phone operation, disconnected work preservation, or unbiased quality across real tasks. PDC implication: record local cost and context transfer; evaluate task-level quality and recovery separately.

## Carry/Find lead — not counted

The exact 2026 paper is now identified more precisely: M. Satyanarayanan, IEEE Pervasive Computing 25(2), 18–28, DOI 10.1109/MPRV.2026.3676231. [CMU publication record](https://www.csd.cs.cmu.edu/publications-by-person/15396), [author list](https://www.cs.cmu.edu/~satya/satyapubs.html), [publisher](https://ieeexplore.ieee.org/document/11474699). The DOI endpoint failed and publisher access returned a minimal page. The abstract indexed by [Scilit](https://www.scilit.com/scholars/019f26d1b81d717bbb80676752f5a36f) describes deciding what must be carried from anticipated worst-case availability rather than average access. This remains abstract/metadata only; no method or result from the article is inferred and it is not added to the counted set. The framing is especially relevant to the mission and should be revisited via accessible original full text.

## Interpretation and next work

H1–H3 remain proposed, untested. The studies concern inference placement or a particular perception/action task, not equivalent end-to-end human work. Their counterexamples constrain novelty and suggest a distinction between speculative, reversible actions and irreversible externally committed ones. A stale result can be worse than a timely weaker result; the C-Op case illustrates this risk empirically in its own setting. No PDC effect size or threshold is adopted. See [provisional gaps](../research_gaps/2026-12-03-multitier-ai-gaps.md).

Next: screen "Does Accurate Real-Time AI Need Edge Offload?" (SEC 2025, DOI 10.1145/3769102.3770616), then execution continuation and external-effect recovery (Beldi and Flux) and seek original Carry/Find full text again. Adoption and total-cost evidence remain missing. No protected files or holdout data accessed for modification; no holdout contents read.
