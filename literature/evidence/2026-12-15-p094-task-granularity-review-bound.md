# P094 — Output-unit granularity and review workload boundary

Date: 2026-12-15 JST. Milestone ID: 1 (open). Starting revision: `b1ffb10110a23677a9d086173e783e724f71e539`. Additional spending JPY 0.

## Targeted follow-up and provenance

Existing P094, Cui et al., Management Science 72(11), 9408–9420, DOI https://doi.org/10.1287/mnsc.2025.00535. Queries on 2026-12-15: `"The Effects of Generative AI on High-Skilled Work" "10.1287/mnsc.2025.00535" pdf final`; `"The Effects of Generative AI on High-Skilled Work" Cui Demirer 2026 full text completed pull requests quality`. Include the existing work's identifiable primary sources; no alternate version or supplement counted. Direct publisher PDF again redirects to abstract. The issue-formatted third-party copy and Appendix A–B had already been inspected in [December 13](2026-12-13-p094-issue-version-quality-audit.md) and [December 10](2026-12-10-p094-assignment-adoption-audit.md); neither is new evidence by itself. This iteration targets Appendix D.2–D.4 (especially printed page 30, PDF zero-based page 6, visually inspected) and an explicit output-granularity sensitivity calculation. No source-byte identity upgrade, raw data, or new indexed work.

Sources:
- https://pubsonline.informs.org/doi/10.1287/mnsc.2025.00535
- https://pubsonline.informs.org/doi/suppl/10.1287/mnsc.2025.00535/suppl_file/mnsc.2025.00535.sm1.pdf
- https://blueprintcdn.com/wp-content/uploads/2026/12/Gen-AI-Salz.pdf (issue-formatted copy, pp. 9415–9416 visually checked; publisher byte equivalence unverified).

## Observation

Three employer field trials of AI-assisted code completion, 4,867 developers; pooled weighted IV estimate of weekly PR output +26.08% (SE 10.3 percentage points), under the original IV assumptions, not a universal causal effect or assignment effect. Appendix D.3 describes different review pipelines and reports average weekly PR counts of 0.86 at Microsoft and 0.13 at Accenture (approximately 6.62-fold difference). The authors describe multiple review and validation steps at Accenture and automated checks plus peer approval at Microsoft; these are contextual descriptions, not a randomized comparison of review policy. D.4 does not identify the causes of the cross-firm heterogeneity. Table 4 on Microsoft quality proxies excludes developer-weeks without PRs and does not measure reviewer labor directly. No device or latency intervention.

## Illustrative sensitivity, not a source estimate

Define N as the number of completed artifact units over a common interval and w as mean additive, non-overlapping useful work per artifact, using a fixed definition. Then total useful work U=N*w. If hypothetically N1/N0=1.2608, U1/U0=1.2608*(w1/w0). Break-even w1/w0=1/1.2608=0.793147; a reduction exceeding 20.69% in mean useful work per artifact can erase the apparent count improvement. For w1/w0=0.75, U1/U0=0.9456. Likewise if each artifact requires mean reviewer labor h, total reviewer labor N*h would rise unless h fell by at least the same fraction (assuming comparable intervals and no other review work). Example: unchanged h means +26.08% reviewer labor. These are algebraic examples using the published point estimate only as a hypothetical ratio, not joint estimands from the paper, confidence limits, proof of smaller PRs, or evidence that review burden actually increased. Additivity may fail for overlapping changes, dependencies or nonlinear value. The actual change in artifact scope and total reviewer labor is not identified here.

## PDC implication

For an equal-quality H1 comparison, use fixed externally defined task identities and required outputs rather than counts of agent-generated PRs or subtask completions. Record developer and reviewer work separately, retain unsuccessful assigned tasks, distinguish wait from active labor, and account for escalations to another device. Do not claim that more artifacts necessarily mean more completed tasks or less dedicated-PC dependence. The existing [review-surface gap](../research_gaps/2026-12-12-rq1-review-surface-and-delegation.md) and H1 remain provisional; no new gap, protocol, threshold, baseline or hypothesis change. No experiment, formal proof, independent reproduction or validation.
