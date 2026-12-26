# P303 — conditional eta-squared bound and data-access follow-up

Date: 2026-12-27 JST. Milestone ID: 1 (open). Starting revision: `41bb5e473886efd1e3d55e98ce642f87b4d6ad32`. Additional spending: JPY 0. Targeted methods review, not a PDC experiment or author correction.

## Sources and access

Follow-up to [P303's preceding audit](2026-12-27-p303-burst-contrasts-and-effect-size-audit.md). Searches on 2026-12-27: "Milef collaborative VR OSF pmr4t"; "Disruptions to shared mental models" Milef data eta squared; exact title with 18.496 and 0.90, 9.7 and 0.83; exact title with effect size and ANOVA; Lakens 2013 calculating reporting effect sizes eta squared partial generalized repeated measures.

- Milef et al., Scientific Reports 11, 23556 (2021), DOI [10.1038/s41598-021-02567-7](https://doi.org/10.1038/s41598-021-02567-7). Publisher [HTML indexed Results](https://www.nature.com/articles/s41598-021-02567-7) confirmed the five F/eta pairs from the preceding audit. Direct HTML open failed; PMC direct HTML returned a browser challenge. No new full-text or PDF visual-verification claim.
- Lakens, D. (2013), Calculating and reporting effect sizes to facilitate cumulative science: a practical primer for t-tests and ANOVAs, Frontiers in Psychology 4:863, DOI [10.3389/fpsyg.2013.00863](https://doi.org/10.3389/fpsyg.2013.00863). [Publisher](https://www.frontiersin.org/journals/psychology/articles/10.3389/fpsyg.2013.00863/full) and [PMC indexed relevant sections](https://pmc.ncbi.nlm.nih.gov/articles/PMC3840331/) verify equations 11–13 and the caution on repeated-measures power software conventions. This methodological reference is outside the substantive PDC corpus for this bounded follow-up; do not increment the index.
- The paper cites [OSF project pmr4t](https://osf.io/pmr4t/) in ref. 48. Web open of the project, its cited view-only URL, and API node/files endpoints failed; a local urllib request to https://api.osf.io/v2/nodes/pmr4t/ failed with DNS resolution error. No data files, license, participant identifiers or scripts retrieved. No inference that the dataset has been deleted or is private.

## New conditional consistency check

For a conventional fixed-factor ANOVA with a common nonnegative sum-of-squares decomposition, eta^2 = SS_effect/SS_total and partial eta^2 = SS_effect/(SS_effect+SS_error). If SS_total >= SS_effect+SS_error, conventional eta^2 cannot exceed partial eta^2 for the SAME effect and decomposition. Under these assumptions the latter equals F*df1/(F*df1+df2), as in Lakens eq. 13. Merely interpreting an unqualified eta^2 label as ordinary rather than partial therefore cannot explain a reported value above this bound. Alternative analyses or definitions remain possible. The authors' exact calculation was not established.

Computed in local tool JavaScript with fixed reported inputs, assuming nearest rounding of F at its last printed decimal and reported eta to two decimals (0.9 treated as 0.90 here; even rounding to one decimal leaves its lower bound 0.85 above the upper bound). Formula: upper_partial = df1*(F+half_last_decimal)/(df1*(F+half_last_decimal)+df2); lower_printed = eta-0.005. No raw observations or candidate code used.

| F (df1,df2) | printed eta^2 | upper conventional partial eta^2 | lower printed eta^2 | minimum gap |
|---|---:|---:|---:|---:|
| 18.496 (2,38) | .90 | .493286 | .895 | .401714 |
| 9.7 (1,19) | .83 | .339130 | .825 | .485870 |
| 12.3 (1,19) | .88 | .393939 | .875 | .481061 |
| 4.77 (1,19) | .55 | .200841 | .545 | .344159 |
| 4.53 (1,19) | .52 | .192692 | .515 | .322308 |

All five selected contrasts exceed the conditional bound even allowing this rounding. This is an algebraic reporting-consistency screen, NOT a correction, reproduced analysis, exhaustive effect-size audit or inference of misconduct. The preceding p-value check is not a new result here. No further statistical result can be verified without the relevant ANOVA tables, effect-size definitions, observation grouping and raw data.

## PDC decision relevance

Do not use these printed values or the conditional partial values as transferable H1 effect sizes or direct inputs to PDC sample-size planning. Even a fully reconciled effect size for repeated collaborative VR error counts would not automatically apply to latency-by-architecture comparisons with quality-checked AI work and review costs. For a future approved protocol distinguish the estimand, unit of randomization/analysis, repeated-task dependence, effect size definition, and software conventions; report raw-unit differences and uncertainty. These are methodological cautions, not new acceptance criteria, a selected test, or a numerical threshold. H1–H3 remain unvalidated; no promotion. Defer further retries for this particular dataset unless a new accessible source is identified.
