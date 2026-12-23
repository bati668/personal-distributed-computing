# P269 — Llumnix: planned migration versus loss of an inference host

Date: 2026-12-23 JST. Milestone ID: 1 (open). Starting revision: 1d784a93aee2e67c76b693b146a5bbf633fca595. Additional spending: JPY 0.

## 1. Search, identity and inclusion

Search expressions: "personal distributed computing state migration"; "LLM inference live migration KV cache heterogeneous runtime peer reviewed Llumnix migration overhead"; "\"Llumnix: Dynamic Scheduling for Large Language Model Serving\" DOI". Access date 2026-12-23. Targeted follow-up rather than exhaustive search: can a specialized existing inference-state migration mechanism deliver low interruption without offering durable continuation after source loss?

Primary sources: [OSDI 2024 proceedings entry](https://www.usenix.org/conference/osdi24/presentation/sun-biao), [published PDF](https://www.usenix.org/system/files/osdi24-sun-biao.pdf), pp. 173–191, particularly §§4.2, 5 (fault tolerance), 6.1–6.2; visually checked printed pp. 178 and 182 (PDF pages 7 and 11, one-based), Figures 7 and 10. [DBLP proceedings record](https://dblp.org/rec/conf/osdi/SunHZXZL024.html) lists no DOI; publisher BibTeX likewise supplies none. [arXiv:2406.03243](https://arxiv.org/abs/2406.03243) is the same work (preprint DOI 10.48550/arXiv.2406.03243 per DBLP preprint record), not another indexed work. The 268-entry starting index contains no Llumnix title/identifier match; directory names in papers, evidence and memory contain no Llumnix/P269 match. Full historical text deduplication not performed. Include provisionally for RQ2 and RQ3; not evidence of general PDC feasibility.

## Method and source result

The authors pipeline the transfer of immutable, previously generated KV blocks with ongoing decoding; destination capacity is reserved per stage. Computation pauses at the last stage and the request is handed off. The paper distinguishes total copying duration from service interruption. The implementation uses vLLM, Ray and Gloo.

Testbed (§6.1): four cloud VMs with 16 NVIDIA A10 GPUs in total, 64 Gb/s networking per VM, LLaMA-7B (one GPU) and LLaMA-30B (four GPUs), 16-bit. §6.2 moves one request between two machines with 8k total batched tokens at each instance; comparators are recomputation and blocking KV copy. Figure 10 reports about 20–30 ms interruption with pipelining, versus 3.5 s for recomputing the 8k sequence on 30B. All tested migrations used two stages. These are author-reported measurements; not our measurements.

## Applicability and counterevidence

The §5 failure handling explicitly aborts requests on a failed model instance and aborts affected migrations; a healthy source can preserve the request in some cases. Ray actor restart restores service availability, not necessarily the failed request. Thus successful live handoff is not equivalent to surviving abrupt loss of a sole execution-state copy. The paper's low interruption cannot be interpreted as total transfer duration, WAN/phone performance or whole-workspace recovery. Destination model availability and capacity are prerequisites; the reviewed experiments do not establish arbitrary runtime portability, durable external tool effects, or client-side recovery.

RQ2: application-specific pre-copy is strong prior art for overlapping transfer and compute; small downtime alone cannot establish novelty or lower total overhead versus existing approaches. RQ3: distinguish graceful departure, destination failure with healthy source, and source loss before handoff; these are explanatory cases under existing hypotheses, not a new protocol or threshold. No baseline selected, no hypothesis status change. Uncertainty about broader workloads and other failure windows remains; no claim that recovery is impossible for extensions.

Implementation repository is linked by the authors; PyPI project page states Apache-2.0, but fixed revision, license/dependency audit and execution feasibility have not been verified. No software adopted, installed or run. No independent reproduction or PDC experiment.
