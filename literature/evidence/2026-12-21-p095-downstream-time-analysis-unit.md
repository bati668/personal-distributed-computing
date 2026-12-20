# P095 — Downstream manual evolution: completion-time analysis unit and artifact boundary

Date: 2026-12-21 JST. Milestone ID: 1 (open). Starting revision: `d45120441a76f84586746d741e7349a35fe26d3f`. Additional spending JPY 0. Bounded existing-work artifact inspection and descriptive reaggregation, not a PDC application experiment or independent reproduction.

## Question and provenance

The prior [P095 screening](2026-12-04-agent-work-and-ar-permissions.md) and [relevance adjudication](2026-12-13-m1-relevance-adjudication-p091-p100.md) already describe the two-phase study and its inconclusive downstream effects. New question: can the published completion-time point summaries be reconstructed from the public artifact, and how does the unit of aggregation affect those summaries? This matters for RQ1 when several human reviewers or continuation attempts share one AI-produced artifact.

Search date 2026-12-21 JST. Queries: "Borg Echoes of AI investigating downstream effects software maintainability 10.1007/s10664-026-10889-1 replication package data phase 2 equivalence"; "Echoes of AI software maintainability Borg replication package Zenodo 2026". Followed publisher HTML sections 3.4.2, 4.1, 4.2.1, 5.1, 6.4 and Data Availability, author repository and dataset metadata. Include only original study and its supporting artifacts; same work, no new indexed paper. DOI 10.1007/s10664-026-10889-1; published online 2026-06-09, Empirical Software Engineering 31:161.

- Publisher: https://link.springer.com/article/10.1007/s10664-026-10889-1
- Dataset record (not another paper), DOI 10.5281/zenodo.17977295, dated 2025-12-18: https://zenodo.org/records/17977295
- Upstream GitHub main pinned at 472ebca6d20af5d6de4264897ba98220ce521fd0 (2025-12-11): https://github.com/codescene-research/echoes-of-ai-emse-2025/tree/472ebca6d20af5d6de4264897ba98220ce521fd0
- Root MIT license for software: https://github.com/codescene-research/echoes-of-ai-emse-2025/blob/472ebca6d20af5d6de4264897ba98220ce521fd0/LICENSE . Publisher identifies the dataset package as CC BY 4.0; the exact Zenodo ZIP bytes were not obtained or matched to GitHub. No transitive license audit. README describes an earlier manuscript; do not assume final-paper artifact equivalence solely from the link.
- Data dictionary: https://github.com/codescene-research/echoes-of-ai-emse-2025/blob/472ebca6d20af5d6de4264897ba98220ce521fd0/data/README.md
- CSV: https://github.com/codescene-research/echoes-of-ai-emse-2025/blob/472ebca6d20af5d6de4264897ba98220ce521fd0/data/task2_preprocessed.csv (Git blob 13c0c42c21f81c6520ac3909f14d3e21610d64b9)
- Notebook: https://github.com/codescene-research/echoes-of-ai-emse-2025/blob/472ebca6d20af5d6de4264897ba98220ce521fd0/frequentist/completion_time.ipynb (Git blob f1d77efc4fda590fdeb4b2214b446e3d51acb170). Inspected source cells only, did not execute notebook.

## Author design and selection

Task 1: volunteers produced Java/Spring Boot feature implementations; AI use was not randomized. Task 2: new developers randomly assigned prior solutions to extend manually without AI. Of 225 assigned in Task 2, 75 valid submissions and 72 cleaned time observations are reported. Some predecessor implementations were used by multiple people. The paper reports 51 evolved predecessor solutions for the 75 valid submissions. Task 2 measures subsequent development, not mere review, not RTT, and not fully autonomous agent delegation. Learning/setup and varying completion expectations affect time; attrition limits inference about all assigned participants. The authors report an inconclusive rank-sum comparison (p=0.56) and conditional Bayesian uncertainty for habitual AI-user predecessors (95% credible interval -45.77% to +32.68%). No equivalence conclusion.

## Executed descriptive reaggregation of public CSV

Used a self-authored JavaScript CSV parser in the connector execution environment (quoted commas/newlines and doubled quotes supported; all 1001 parsed data records had header-width fields). Did not execute upstream candidate code, notebooks, models or application. No individual IDs, responses or rows are republished. The notebook selects treatment labels exactly 'ai' and 'human' (the data dictionary's Boolean description differs from actual labels) and uses clean_time in seconds, then divides by 60 for minutes. Retained the 75 records with these labels; 926 records without either label were not treated as observations (one has a numeric clean_time; no explanation established). Excluded three missing/non-numeric clean_time values from the two named arms, not from valid-submission counts. No new imputation.

| Quantity | Prior AI-assisted code (ai) | Prior manual code (human) |
|---|---:|---:|
| Valid-submission rows | 40 | 35 |
| Finite nonblank cleaned times | 39 | 33 |
| Distinct predecessors among valid submissions | 25 | 26 |
| Distinct predecessors among timed rows | 25 | 25 |
| Timed predecessor cluster sizes (size: count) | 1:13, 2:11, 4:1 | 1:19, 2:5, 4:1 |
| Participant-row median, minutes | 136.066667 | 172.633333 |
| Participant-row mean, minutes | 175.877778 | 219.472727 |
| Equal-predecessor median of within-predecessor medians, minutes | 142.558333 | 179.458333 |

The participant-row medians round to the published 136 and 173 minutes. Pairwise comparisons of cleaned times gave 587 treatment>control, 689 treatment<control, and 11 ties among 39×33=1287 pairs; Cliff delta = (587-689)/1287 = -0.079254, matching the reported rounded -0.079. These are descriptive point-summary checks, not a rerun of the authors' inferential analyses. No rank-sum p-value, bootstrap, Bayesian model or new confidence interval calculated here.

For the alternative analysis unit, group finite cleaned times by treatment and predecessor, take a median within each predecessor, then take a median over predecessor medians within the arm. This changes the estimand from a typical completed participant task to a typical represented predecessor's median time. There are 50 distinct predecessors among the 72 timed rows (25+25), not 72 distinct code artifacts. Descriptive median difference is -36.57 min at participant level versus -36.90 min at predecessor level; direction similar here. This is not a correction to the paper, a cluster-adjusted inferential test, evidence of independence, or a conclusion about an underlying population. Correlation of outcomes within artifacts was not estimated. Missing and repeated predecessors, allocation and completion selection, and the finite set of initial solutions remain important. The paper's assignment unit may appropriately be the participant for its own estimand.

To reconstruct these point summaries: parse the pinned CSV with a standard CSV reader; select rows with treatment in {'ai','human'}; for each arm count rows and distinct predecessor strings before time exclusion; convert nonblank finite clean_time to numeric seconds; calculate n, median, mean and distinct predecessor counts, then group by predecessor and calculate median of group medians. Divide time summaries by 60; compare all cross-arm timed pairs for Cliff delta. No data or third-party source copied into this repository. Git blob SHA is a source identity, not a freshly calculated SHA-256 of a downloaded archive.

## PDC interpretation and limits

Where multiple reviewers, repetitions, or network traces reuse the same generated output, count the underlying output identity separately from review episodes. A comparison across latency conditions should not count repeated observations of one output as independently generated outputs. Distinguish successful-completer time, end-to-end task success, human review/repair and actual network blocking; a fixed-output design isolates interaction effects but does not by itself establish quality equivalence across AI workflows. These are methodological notes consistent with H1, not new criteria or a proposed numerical threshold. No inference about PC nonownership, H1-H3 validation or novelty. No application, candidate, formal checker or model execution. The proprietary CodeScene metric is not regenerated; exact package execution, dependency closure and source equivalence remain unverified. No license adoption.
