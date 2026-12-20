# P247 — MyriadHub: requester-time and delegated-work boundary

Date: 2026-12-21 JST. Milestone ID: 1 (open). Starting revision: `4bfb2fdfaad83a72e0e1e2295e3df58c250829f1`. Additional spending JPY 0. Literature inspection and arithmetic from published summaries only.

## Search and identity

Follow the unscreened lead in [previous memory](../../research_memory/2026-12-21-m1-p246-wingit-clarification-0630.md), [P245](2026-12-21-p245-soylent-quality-and-delivery-boundary.md) and the [review-surface gap](../research_gaps/2026-12-12-rq1-review-surface-and-delegation.md). Search expressions: "MyriadHub CHI 2017 crowd workers requester time quality managing crowd work Retelny MyriadHub paper"; "MyriadHub requester time quality crowd work CHI 2017 DOI"; '"MyriadHub" "10.1145" Kokkalis'; '"MyriadHub" "potluck" time errors experiment'; '"MyriadHub" source code github Kokkalis Fan Roith'. The unrelated Retelny search term did not determine authorship. Search the entire pinned index for title/DOI/related phrase; no match. No exhaustive historical-content audit.

[UCSD proceedings-format PDF](https://d.ucsd.edu/srk/papers/2017/MyriadHub-CHI2017.pdf) (12 pages), relevant text and zero-based pages 5–7 visually checked. [Stanford publication](https://hci.stanford.edu/publications/paper.php?id=336), [CHI proceedings](https://chi2017.acm.org/proceedings.html) and [DBLP](https://dblp.uni-trier.de/rec/conf/chi/KokkalisFRBK17.html) establish identity. DOI printed in PDF and DBLP: 10.1145/3025453.3025954. DOI redirect inaccessible; publisher-byte identity not established.

## Evidence entry 1: controlled sender comparison

Source: Evaluation, PDF pp. 6–7 (printed pp. 78–79). Within-subjects, 12 people, each condition organizing a simulated meal with ten invitees. Common scripted invitations and near-instant replies; extraction supplied by script in MyriadHub. Participants themselves created templates and rules. Clock ran from initial invitation to final sent response; it excludes real reply waiting and real assistant extraction effort.

| Published outcome | Gmail control | MyriadHub |
|---|---:|---:|
| Mean duration (minutes) | 8.50 | 5.75 |
| SD (minutes) | 2.94 | 1.82 |
| Participants making at least one assessed error | 7/12 | 0/12 |

Authors report paired t(11)=5.56, p<0.001 for time. The measured task emphasized repeated communication; error rubric includes missing/wrong replies and required name personalization. Richer individual responses sometimes lost nuance, so equivalent quality beyond the measured rubric is not established. Small convenience sample, simulated immediate responses, no manipulated WAN.

## Secondary arithmetic, not raw-data reanalysis

Mean difference = 8.50-5.75=2.75 min; relative reduction = 2.75/8.50=32.35%. A simple serial sensitivity model with all other costs equal has net saving 2.75-(additional omitted cost difference) minutes. At 2.75 minutes of extra nonoverlapping work the modeled saving vanishes. This is an illustrative break-even on source means, not a PDC estimate or threshold; labor and elapsed time cannot be added if they overlap or belong to distinct stakeholders.

The reported error counts and within-subject design uniquely imply seven control-only error cases, zero MyriadHub-only and five neither. Exact two-sided McNemar/binomial calculation under equal discordant probabilities and independent participants: 2*(1/2)^7 = 0.015625. This is a post hoc arithmetic check from reported counts (not the authors' two-proportion z-test, not preregistered, no multiplicity correction or raw-data access). It supports the direction of the reported rubric-specific result, not error-free operation or generalization.

## Separate field study and limits

PDF pp. 7–9: 172 students randomized between survey and conversational email; initial responses 13/87 versus 27/85. Two paid assistants separately spent 100 and 60 minutes extracting fields in that second setting. These are different workloads and participants from the controlled comparison: do not amortize their times onto the 2.75-minute difference. The second study measures initial engagement and response length, not equal task completion; some respondents did not reach all questions. The source discusses pending user-editable replies. No isolated final-review/correction-time distribution, physical latency sweep or measured phone/AR review cost established.

## PDC boundary

Template/rule reuse, grouping and delegation may explain benefits attributed to AI; compare equivalent task semantics and report requester active time, assistant/compute cost, actual wait, and review/correction separately. A future comparator might reuse known structured extraction and rule-based templates without an LLM; no baseline selection, new gate or H1 change. This source does not validate or reject H1. No H3 prerequisite added.

[Official project](https://hci.stanford.edu/research/myriad/) and [product listing](https://workspace.google.com/marketplace/app/myriadhub/54620616301) found; original executable revision, source/data license and zero-cost reproducibility unverified. No installation, account access, worker recruitment, code execution, or adoption.
