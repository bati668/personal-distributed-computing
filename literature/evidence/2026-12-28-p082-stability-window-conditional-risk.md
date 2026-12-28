# P082 — Stability window versus conditional measurement risk

Date: 2026-12-28 JST. Milestone ID: 1 (open). Starting revision: `a289ab163a05c2aa83db7ed4e5bab5a72be882c1`. Additional spending JPY 0. Targeted source-quality review and analytic illustration only.

## Search and provenance

Queries: `remote desktop interactive performance measurement`; `"Protocol-agnostic method" "interactivity" "screen" "stability" TeCLA`; `"Protocol-agnostic method" "interactivity" "multiple" "screen"`. Existing P082: Arellano-Uson et al., Multimedia Tools and Applications 80 (2021), DOI [10.1007/s11042-021-10708-3](https://doi.org/10.1007/s11042-021-10708-3), published 2021-02-24. Publisher search excerpts were accessible but direct find failed. Read [German National Library publication-format PDF](https://d-nb.info/1231230215/34#page=1), sections 3.2–3.4; inspected page images 8–10 (zero-based 7–9), equations 1–11. Page-image requests for pages 11 and 14 failed; section 3.3 text accessible. Publisher-byte identity not checked. No data or original tool acquired. Prior [denominator](2026-12-16-p082-p220-interaction-denominator.md), [artifact](2026-12-16-p082-tecla-artifact-availability.md), [RTT ratio](2026-12-21-p082-p220-rtt-ratio-and-region-confounding.md), and [initial review](2026-12-04-remote-interaction-measurement.md) already discuss coverage, overhead and quality. Scoped filename review and these records did not reveal the conditional-risk example below; not exhaustive semantic deduplication. P220 remains existing corroborating observational context, not newly reviewed or reproduced. No index addition.

## Distinguish a quiet window from a known instability rate

P082 models false early screen-response attribution when X, time to next unrelated screen change, is shorter than true response Y. Section 3.2 assumes independence. For exponential instability intervals with true mean T and shifted exponential response Y = r + Exp(mu), equation (11)'s closed form is

P(X < Y) = 1 - (mu*T/(1+mu*T))*exp(-r/T).

Section 3.3 uses a preceding quiet interval of at least T_s as an indicator of stability; the same symbol is used for a representative mean inter-instability time in the model. Those are not identical quantities. The paper explicitly conditions the use of the threshold on representativeness. The source's extreme WAN scenario has r=0.5 s, mu=10/s, expected Y=0.6 s; it describes error below 5% for inter-instability times greater than 15 s under the modeled scenarios. That is a model result, not a measured universal error guarantee.

For a stationary Poisson process of known rate 1/T and an independent observation epoch, the previous 15 s containing no event does not change the future waiting-time distribution. Thus the conditional P(X<Y | previous 15 s quiet) is the same as the expression above, assuming Y remains independent of the process and quiet window. Analytic substitution with the source's extreme WAN response parameters:

| True mean T (s) | P(previous 15 s quiet) | Conditional risk (%) |
|---:|---:|---:|
| 1 | 0.0000003059 | 44.86085 |
| 5 | 0.0497871 | 11.29045 |
| 15 | 0.3678794 | 3.91893 |

Values calculated from exp(-15/T) and the closed form, not observed samples. A quiet interval is rare for T=1 and can provide information about an unknown rate; the example does not establish that the source's field classifications are wrong. Under a known fixed rate the memoryless property holds; under unknown heterogeneous rates, selection, dependence or nonstationary screen updates, conditional risk can differ and must be assessed rather than assumed. The paper's flag may persist after the quiet window, so this simplified one-epoch calculation is not a reimplementation of the actual flag logic. Also, screen changes caused by the requested operation itself (e.g. a progress indicator) are not modeled as independent instabilities and need semantic endpoint definitions.

## RQ1 implications

For an eventual approved comparison, a quiet-window flag is diagnostic metadata, not ground truth. Preserve independently identified semantic responses, validity labels, coverage and failures per arm, with matched measurement settings. If feasible, assess attribution against public synthetic scripted responses with known event identities, including asynchronous background updates; do not count such a fixture as a human productivity trial. Do not use the paper's 5% illustrative value as a PDC acceptance threshold. Existing [interaction gap](../research_gaps/2026-12-04-interaction-observation-gaps.md) already covers measurement confounding; no new gap file, baseline, protocol or hypothesis revision. No scientific experiment, independent reproduction, formal verification or novelty claim.
