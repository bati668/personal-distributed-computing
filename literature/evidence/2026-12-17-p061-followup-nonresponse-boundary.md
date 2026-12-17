# P061 — Workplace uptake versus retention and missing follow-up outcomes

Date: 2026-12-17 JST. Milestone ID: 1 (open). Starting revision: `c06eb68287f3e5afc64416a0d456c88d18919970`. Additional spending: JPY 0. Documentary follow-up and algebra, not an experiment.

## Search and identity

Queries: "Noy Zhang 2023 Science generative AI productivity experiment supplementary materials attrition Lee bounds 10882 preregistration"; "Noy Zhang 2023 experimental evidence productivity effects generative artificial intelligence OSF xd7qw data code preregistration". Selected existing P061 to separate workplace uptake from sustained PC substitution; no new work counted. Compared the paper card, [original review](2026-12-04-ai-workflow-quality.md), [prior estimand audit](2026-12-13-p061-estimand-and-artifact-audit.md), and targeted memory/evidence/gap filenames. Not an exhaustive semantic duplicate search.

Noy and Zhang, Science 381(6654), 187–192 (2023-07-14), DOI https://doi.org/10.1126/science.adh2586; official bibliographic abstract https://pubmed.ncbi.nlm.nih.gov/37440646/. Author-hosted main text https://shakkednoy.com/Noy%20Zhang%20NBER%20SI.pdf, printed pp. 3, 6–7 (PDF zero-based 2,5,6) visually checked. Also inspected the follow-up section in the previously documented issue-formatted third-party copy https://panorama-lab.com/papers/p_2LGmiEaqzNlBOO/paper.pdf (PDF page index 3, visually checked); agrees with the manuscript on these figures. Hosting authorization and publisher byte identity unverified; no redistribution or depth upgrade. OSF metadata endpoint https://api.osf.io/v2/nodes/xd7qw/ and registry https://www.socialscienceregistry.org/trials/10882 inaccessible. No raw participant data obtained.

## What the study measures

Randomized encouragement to use GPT-3.5 on the second of two short professional writing tasks, January 27–February 21, 2023, 453 analyzed professionals. Follow-up surveys elicited self-reported use in the preceding week rather than actual usage logs or measured productivity.

| Follow-up | Overall response rate | Treatment respondents | Control respondents | Observed difference |
|---|---:|---:|---:|---:|
| 2 weeks | 92% | 34% | 18% | 16 percentage points |
| 2 months | 83% | 42% | 27% | 15 percentage points |

Authors report no response-rate imbalance by assignment and p<0.001 and p<0.01 respectively for observed differences. Marginal rates do not identify individual retention or adoption transitions. Workplace nonuse reasons include insufficient context-specific knowledge, lack of access/awareness, organizational restrictions or service availability. No PC ownership, device substitution, latency intervention, or autonomous delegation outcome was measured.

## Illustrative missing-outcome sensitivity (not a reanalysis)

If both groups have the same follow-up response probability r (set to the rounded pooled rate solely for illustration), observed respondent use is p_g and missing use probability is q_g in [0,1], then full follow-up cohort use is r*p_g+(1-r)*q_g. The difference lies between r*(p_T-p_C)-(1-r) and r*(p_T-p_C)+(1-r).

Two weeks: 0.92*0.16 +/- 0.08 = [0.0672,0.2272]. Two months: 0.83*0.15 +/- 0.17 = [-0.0455,0.2945]. These are algebraic sensitivity ranges under an assumed equal response rate, not confidence intervals, exact study bounds, Lee bounds, or a replication. Actual group-specific response denominators and joint outcomes are unavailable; earlier experiment attrition is not included. No claim that the published significance tests are invalid. Even equal response rates do not guarantee equal behavior among missing participants.

## PDC interpretation

In a future approved evaluation, distinguish initial trial, repeated use by the same individual, quality-checked workload coverage, and actual removal of a dedicated PC dependency. A user who adopts AI for a narrow task may still need a PC for other work. Follow-up self-reports do not establish H1 or nonownership. Alternative explanations include restricted task scope and ordinary improvements in access, familiarity and contextual data. An actual longitudinal comparison would require a defined cohort, task denominators, missing-outcome reporting and device/resource dependency observations. This is an evidence-quality observation, not a new protocol, threshold, baseline, hypothesis or novelty claim.
