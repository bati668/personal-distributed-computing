# P324 — Predictive pre-warming versus resource and semantic readiness

Date: 2026-12-30 JST. Milestone ID: 1 (open). Starting revision: 97a042f9d07db815e2132e95c8e102c850bedd6e. Additional spending: JPY 0.

## Search and selection

Queries: "cloudlet cold warm provisioning latency"; "Serverless in the Wild Shahrad Azure Functions cold start keep alive USENIX 2020". Targeted follow-up, not systematic recall assessment. P236's December 19 record explicitly listed this work as a lead, not an indexed work. Checked all 323 index objects for title, Shahrad, arXiv:2003.03423 and ATC20 PDF identity; no matches. Reviewed P236 and P237 evidence and relevant filenames in research_memory and literature/evidence. Include for empirical prior art on runtime availability and resource accounting (RQ2, indirect RQ1), not for a PDC efficacy claim. Other search hits were not enrolled.

## Entry 1 — P324

Shahrad et al., USENIX ATC 2020, pp. 205–218, July 15–17, 2020. [Official proceedings](https://www.usenix.org/conference/atc20/presentation/shahrad); official PDF direct open failed, search excerpts available. [University-hosted proceedings-format copy](https://cs.uwaterloo.ca/~brecht/courses/Perf-Eval-Shared/readings/f22/Serverless-in-wild-atc20.pdf) opened; Sections 2, 3.5–3.6, 5.1–5.2 and 6 reviewed, including rendered PDF pages 9, 10, 12 (zero-based). No publisher-byte equivalence asserted. DOI not listed in official proceedings metadata; unknown, not asserted absent. [Preprint](https://arxiv.org/abs/2003.03423) is the same work.

Section 5.1: simulation replays first week of Azure invocation trace. Initial invocation is cold, duration of each function set to zero, equal memory demand assumed because full memory measurements unavailable. The reported idle-memory-time proxy is therefore not measured heterogeneous physical memory consumption or joules. Separate OpenWhisk experiment: 19 VMs, controller 8 cores/8 GB and 18 invokers 2 cores/4 GB each, scaled trace of randomly selected mid-popularity applications, 8 hours per execution. Neither was run here. Section 2 excludes load-spike cold starts under the authors' workload assumptions (<1% of apps affected); this may not transfer to a small edge pool.

Figure 14 and text: across applications, 75th-percentile cold-start fraction 50.3% at fixed 10-minute retention versus 25% at 60 minutes. Figure 15: authors describe roughly 2.5 times the cold fraction for fixed 10-minute versus 4-hour histogram at matched memory-proxy cost; fixed 2-hour retention roughly 1.5 times resource proxy at similar cold fraction. These comparisons refer to an application-level quantile and simulated waste, not the mean per-request probability, latency, or total dollars. Figure 17 describes fewer wasted resources from pre-warming with some unexpected cold starts. Section 6 describes scheduling 90 seconds ahead of a predicted event, warming dependencies, but deferring user-code execution and some JIT to actual invocation to preserve semantics. No uncertainty or raw-trace reanalysis established here.

## PDC implications and limits

Distinguish available borrowed host, cached immutable dependencies, initialized runtime, version-matched mutable task state, and verified usable output. A pre-warmed runtime does not ensure that current credentials and task inputs are ready, and speculative execution of an external effect cannot be treated as harmless pre-warming. The paper is strong counterevidence to novelty based solely on adaptive warm-resource retention. Its single-provider FaaS assumptions do not establish performance under host departure or disconnection.

An illustrative accounting relation (not a protocol change): with resource-specific reserved memory m_h(t), idle occupancy cost in byte-seconds is sum_h integral over the idle intervals of m_h(t) dt. Equal idle durations need not imply equal occupancy across heterogeneous hosts; energy and financial costs need separate data. Report app-level quantiles and request-weighted cold fraction separately, alongside end-to-end usable continuation and preparation. An apparent H2 benefit may vanish if resource reservation or task-state retrieval is unequal. This is a measurement caveat, not a new acceptance criterion.

No adoption of OpenWhisk, workload traces or license; dataset/code not fetched or executed; source results not independently reproduced; no new proof, scientific experiment, promotion or major claim.
