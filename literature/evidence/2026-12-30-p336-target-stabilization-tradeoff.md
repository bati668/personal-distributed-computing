# RQ1 — target stabilization can have opposite timing effects

Date: 2026-12-30 JST. Milestone ID: 1 (open). Starting revision: 06242291519f55da3e7007147753e16df5f56e29. Additional expenditure: JPY 0.

## Search and identity
Follow-up to [P335](2026-12-30-p335-interaction-inhibition.md) and [Loizeau author summary](2026-12-30-loizeau-author-method-summary.md). Queries: `pointing interaction interference task performance`; `HCI moving targets interface selection error time target stabilization moving targets mouse study`; `GUI moving targets selection freeze target acquisition error time motion pointing ACM`; `Moving Target Selection in 2D Graphical User Interfaces Hajri Fels DOI`. Targeted search, not an exhaustive review. The initial query mainly returned unrelated motor/cognitive work; exclude it for this task. Include one distinct conference paper with both timing and error measures, not because it establishes PDC efficacy.

Al Hajri, Fels, Miller and Ilich, INTERACT 2011, LNCS 6947 part 2, pp. 141–161, DOI 10.1007/978-3-642-23771-3_12. Institutional publication record confirms identity and year. Sources:
- https://opendl.ifip-tc6.org/db/conf/interact/interact2011-2/HajriFMI11.pdf
- https://squ.elsevierpure.com/en/publications/moving-target-selection-in-2d-graphical-user-interfaces/
- https://www.researchgate.net/publication/221054162_Moving_Target_Selection_in_2D_Graphical_User_Interfaces
- https://doi.org/10.1007/978-3-642-23771-3_12
IFIP proceedings PDF indexed text accessed through a page-fragment search result, including Sections 5.2–5.6; bare PDF URL open and screenshot requests (zero-based pages 11, 13, 14) failed. First-author-uploaded HTML text independently provided another access route to the same work, not another study. No publisher-byte equivalence, raw data, peer-review procedure or figure-image inspection verified. Pinned index: no matching DOI/title or Al Hajri string among 335 entries. No full semantic duplicate audit.

## Methods and source-reported observations
Local desktop mouse game with three choices: pursue a moving target (Chase), hold button to stop the motion then release over the target (Hold), or choose dynamically (Hybrid). Fifteen university students were split into one-dimensional (6) and two-dimensional (9) experiments. Within each, 288 Chase and 288 Hold trials per participant, followed by 72 Hybrid trials. Target radii 10/18/30 pixels and speeds 100/175/250 pixels/s. Authors report mixed-model analyses with participant and trial random factors. Time was from activation to capture; missed click/release events were counted, not wrong-object semantic actions. Five-attempt failures and extreme times excluded (0.45% 1D, 0.90% 2D data collectively).

Section 5.6, phase 1 (reported means, rounded):
| Condition | Chase time (ms) | Hold time (ms) | Chase mean errors | Hold mean errors |
|---|---:|---:|---:|---:|
| 1D | 835.525 | 981.838 | 0.073 | 0.015 |
| 2D | 1450.053 | 1239.874 | 0.083 | 0.009 |

Technique effects on time and error counts are reported at p < 0.001 in each experiment. Descriptive contrasts from published means: Hold time +17.51% in 1D, -14.49% in 2D. These are not pooled causal effect estimates or new measurements; independent groups across dimensions and no uncertainty interval for these ratios. The error values are reported mean counts, not percentages of failed tasks. Hybrid was always tested later, so practice/order may confound comparisons. Small groups, highly constrained single moving target and exclusion of complete failures limit generalization. No remote network, AR, AI or irreversible effect was tested.

## Provisional implication and unresolved gap
A local interface can stabilize a target without accelerating the server, but time benefit is workload dependent. Holding a visual snapshot cannot itself guarantee the intended logical object remains valid or authorized remotely. Compare local stabilization and explicit intent/target validation as competing explanations for any H1 benefit; record stale-version rejection, rework and authoritative task completion if a later approved protocol calls for them. Falsifier of a blanket speed benefit: the published 1D condition is slower despite fewer misses. Do not infer a safe timeout or adopt Hold as a baseline. A potential gap is evidence on equal-quality task completion under variable network delays with changing logical targets, distinct from local motor acquisition. No H1–H3 validation, protocol change, candidate execution or novelty claim.
