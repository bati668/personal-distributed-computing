# RQ1 — NBER 35275 release attribution and outcome denominators

Date: 2026-12-30 JST. Milestone ID: 1 (open). Starting revision: c04d9ad8a7ad81ebbfb201be093c1761f8b912e2. Additional expenditure JPY 0. Supplemental source inspection, not PDC experimentation.

## Search and disposition

Queries on 2026-12-30: "AI coding productivity METR randomized trial"; "Writing Code vs Shipping Code Demirer Musolff Yang September 2026 NBER 35275 releases matched event study selection"; "10.3386/w35275 published journal writing code shipping code"; "Demirer Musolff Yang writing code shipping code September 2026 pdf author website". The [December 4 review](2026-12-04-agent-work-and-ar-permissions.md) explicitly deferred this working paper. The existing P094 audits already address PR count, uptake, and review; the [METR review](2026-12-12-rq1-metr-time-and-selection.md) already addresses selection and concurrency. This follow-up targets a distinct release-attribution and outcome-specific denominator question. No title/DOI/SSRN identity match in the 323-entry index; relevant evidence and memory filenames inspected, not a full semantic audit. Include as supplemental primary evidence only; no peer-reviewed journal publication verified, no index addition. Earlier May and later September versions are one work.

Demirer, Musolff, Yang, Writing Code vs. Shipping Code: Productivity Effects Across Generations of AI Coding Tools, NBER WP 35275, May 2026, revised September 2026, DOI 10.3386/w35275. NBER cover identifies the work as not peer-reviewed. Official abstract retrieved; direct DOI/PDF routes failed, but author's 133-page manuscript dated September 6, 2026 retrieved. Figure 1, Table 6, Appendix C.4.8, Tables OA-6 and OA-8 visually inspected (zero-based PDF pages 2, 33, 81, 96, 127). Byte equality with publisher version not verified. Official disclosure: two authors have paid Microsoft research consulting relationships; this is a provenance caveat, not evidence of misconduct.

Sources:
- https://www.nber.org/papers/w35275
- https://doi.org/10.3386/w35275
- https://www.mertdemirer.com/Papers/Demirer_Writing_vs_shipping_code.pdf

## Measurement boundary

Observational public GitHub activity plus Microsoft telemetry, over 500,000 developers, 2022 to mid-2026. Match similarly active comparison developers from the same calendar week one year earlier using 11 pre-adoption weeks. Reported robustness checks include pretrends, placebos and alternate matching. These do not establish random assignment, fixed human effort, or absence of secular changes. Table 6 uses normalized, 1% winsorized event-study estimates for weeks 21–30; the async component has an interrupted-series construction for agent-authored activity (Figure 4). Figure 1 combines generations; the aggregate headline is not an isolated async-vs-sync causal effect. Selected source values:

| Outcome | Pooled sync component (%) | Async component (%) | Sync matched pairs (OA-6) |
|---|---:|---:|---:|
| Weekly commits | 153.2 | 60.7 | 140118 |
| PRs created | 86.0 | 68.5 | 55220 |
| Repositories touched | 47.3 | 19.2 | 138693 |
| Repositories with release | 19.8 | not estimated | 8912 |

The release column in Table 6 lacks a separate async estimate because repository-level releases cannot be attributed to human versus agent authors. Missing is not zero. Appendix C.4.8 counts distinct repositories with at least one release created that week among repositories a developer committed to in the trailing 12 weeks, not individual agent-generated artifacts accepted by users. Shared repository events can enter multiple developer records; multiple releases within the same repository-week collapse to one in this outcome. The release count is not deployed artifact quality or actual user adoption. PR creation is not merging. The outcome-specific positive pre-period mean rule yields different samples; pooled units are developer-by-tool matched pairs, not independent unique persons. Ratio of release to commit pair counts is approximately 6.36%, not a measured release conversion or attrition probability. OA-8 Panel A common-sample sync estimates: commits +103.0%, releases +35.0%; attenuation remains but magnitude changes. This is a robustness result from the same source, not independent reproduction. No cross-estimate significance test or causal mediation inferred.

## Implication for RQ1

An async worker producing more candidate artifacts may increase review burden without increasing useful, accepted task completion. Conversely useful experimentation can be discarded for reasons unrelated to quality. A fair future comparison should track externally assigned task identities from issuance through quality checks, review/correction, acceptance and recoverability, record failures and unresolved work even if no artifact was produced, and separate actor attribution from repository-level events. Do not estimate a conversion probability by dividing percentage effects for heterogeneous outcomes. Network RTT, endpoint modality, user-blocked time, and dedicated PC ownership were not experimentally manipulated in this work. No new protocol or evaluation threshold, no new hypothesis or validated novelty claim. See [existing review-surface gap](../research_gaps/2026-12-12-rq1-review-surface-and-delegation.md) and [P094 output-granularity audit](2026-12-15-p094-task-granularity-review-bound.md).

No raw data, code execution, license adoption, formal proof or independent reproduction. No new indexed work.
