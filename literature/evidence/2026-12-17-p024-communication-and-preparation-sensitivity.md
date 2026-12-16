# P024 — Communication and preparation sensitivity

Date: 2026-12-17 JST. Milestone ID: 1 (open). Starting revision: `87dd1d334ee12dcf40dd23d24afd7bea5794285b`. Additional spending: JPY 0. Targeted methodological supplement and conditional arithmetic, not a system experiment.

## Identity and search

Hongpeng Jin and Yanzhao Wu, CE-CoLLM: Efficient and Adaptive Large Language Models Through Cloud-Edge Collaboration, IEEE ICWS, 7–12 July 2025, DOI [10.1109/ICWS67624.2025.00046](https://doi.org/10.1109/ICWS67624.2025.00046). [Publisher abstract](https://ieeexplore.ieee.org/abstract/document/11169709) and [author manuscript v2, 8 June 2025](https://arxiv.org/html/2411.02829v2), sections III-A–D and IV-A/B, Tables I–II inspected as HTML. The publisher version of record methods were not retrieved. Known-item queries: "CE-CoLLM Jin Wu 2411.02829 v2 network bandwidth latency context manager cloud edge failure communication evaluation"; '"CE-CoLLM" "00046" Jin Wu ICWS 2025 pdf'. Retrieval denominator unknown. Same P024 as [December 13 review](2026-12-13-p023-p024-version-and-resource-audit.md); no index change. That review already considered quality and artifact preparation; this supplement quantifies a conditional timing boundary rather than repeating its quality analysis.

## Reported observations and boundary

Table I aggregates 100 prompts per dataset, up to 100 generated tokens each, five repetitions, A100 at each compute tier for the collaborative configuration. Alpaca inputs 13–43 tokens; XSum 200–500. Selected means (seconds):

| Dataset | Cloud total | Cloud communication | Collaborative total | Collaborative communication |
|---|---:|---:|---:|---:|
| Alpaca | 370.166 | 0.367 | 319.057 | 14.130 |
| XSum | 392.466 | 0.454 | 375.999 | 56.963 |

The comparator for the reported large reduction in transferred bytes is naive split inference, not conventional cloud-only inference. The latter has lower measured communication time in Table I. Section III describes background context uploads and cloud-side KV retention, with cleanup at session end or inactivity. Section IV does not report a controlled mid-generation disconnection/reconnection or lost-cloud-context recovery test, nor a separate measurement of cold provisioning. Standalone operation is a different mode and does not establish uninterrupted continuation of an in-flight collaborative request. This is a limit of the inspected report, not a claim of an implementation defect.

## Conditional arithmetic (not measured)

Let k multiply the reported communication time of both methods, leaving other reported timing contributions unchanged. Let P be extra nonoverlapped collaborative preparation/recovery seconds relative to cloud-only over 100 requests (P=0 at the reported reference point by construction, not a claim about actual setup). Then the modeled collaborative advantage is

`D(k,P) = (T_cloud - T_collab) - (k-1)*(C_collab - C_cloud) - P`.

At k=1, the incremental budget before the modeled advantage disappears is 51.109 s (Alpaca), 16.467 s (XSum), or 0.51109 and 0.16467 s/request if evenly allocated. At P=0 the break-even multipliers are 4.713507 and 1.291405 respectively. Local Python arithmetic executed:
```python
for name, cloud, collab, c_cloud, c_collab in [
    ("Alpaca", 370.166, 319.057, .367, 14.130),
    ("XSum", 392.466, 375.999, .454, 56.963),
]:
    d = cloud-collab
    print(name, d, d/100, 1+d/(c_collab-c_cloud))
```
Rounded values above are derived from the reported means, not independent samples or a fitted network model. k is not a bandwidth or RTT multiplier; overlap, congestion, retry, token choices, and mode selection can change the measured components. P is illustrative, not an observed deployment cost. No confidence interval, causal effect or equivalence claim. Do not treat the break-even values as PDC acceptance thresholds.

## Implication and next test candidate

For RQ1/RQ3, distinguish preloaded local mode, mid-request WAN loss, and recovery after cloud-side context eviction. Record preparation and recovery on the critical path, quality-checked output, whether generation restarts, and context needed to reproduce the result. These are candidate controls under existing [multi-tier gap](../research_gaps/2026-12-03-multitier-ai-gaps.md), not a new protocol or hypothesis. Established early-exit/local inference may be sufficient; no PDC novelty, implementation, code/weights download, comparator adoption, proof, or independent reproduction. No scientific experiment.
