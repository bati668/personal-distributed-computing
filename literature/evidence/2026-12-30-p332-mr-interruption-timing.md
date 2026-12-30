# P332 — Deferred interruptions versus elapsed task time in MR

Date: 2026-12-30 JST. Milestone ID: 1 (open). Starting revision: 2f4a25c89478a2dadd957ebe2811f03fe3b46bc9. Additional spending JPY 0. Targeted literature review, not execution.

## Search and selection
Queries: `asynchronous AI workflow latency user study`; `"Comparing Synchronous and Asynchronous Task Delivery" Lenz full text results`; `"Comparing Synchronous and Asynchronous Task Delivery" pdf Lenz Fender Chatain`; `"10.1109/TVCG.2024.3372034" IEEE Holz`. Selected one peer-reviewed journal article for the specific unresolved RQ1 distinction between reduced disruption and objective elapsed-time improvement. Inspected all 331 index records for normalized title, DOI, ID and targeted author/title matches; no match. OSWorld-Human and AsyncTool search hits already correspond to P275 and P242, respectively, and are not recounted. Other search hits not screened exhaustively.

## Source inspection
[Author-hosted PDF](https://andreasfender.com/publications/PDFs/Sync_Async_Task_Delivery_MR.pdf) sections 4.3–6, figures 4–6; zero-based page images 4, 5, 6 inspected. [DBLP](https://dblp.uni-trier.de/rec/journals/tvcg/LenzFCH24.html) confirms four authors, journal, year, volume, pages and DOI. [PubMed](https://pubmed.ncbi.nlm.nih.gov/38437079/) confirms DOI and abstract but its retrieved author list is incomplete; use PDF title page and DBLP for identity. Publisher-version equivalence, supplementary appendices, raw data and artifact license not established. Conservative manuscript-plus-publication-metadata access label.

## Methods and results
Block 1: 26 participants, within-person comparison with counterbalanced condition order; fixed writing, arithmetic and word-search sequence. Prerecorded instructions were delivered during ongoing tasks or at task boundaries. Participants could continue acting during playback; session about one hour. Recorded block/task times and subjective ratings (NASA TLX and interruption questionnaire). Block 2 was qualitative open-ended image search, not an additional independent sample.

| Author-reported endpoint | Result |
|---|---|
| Whole-block time | No statistically significant improvement |
| Writing time | Shorter with deferral, p<.001; reported Cohen's d=.81 |
| Raw NASA TLX total | Lower with deferral, p=.009 |
| Perceived control of timing | Higher with deferral, p<.001 |
| Difficulty tracking tasks | No significant difference, p=.735 |

Section 5.1.1 and Figures 5–6. No confidence intervals or quality-equivalence bounds extracted. The paper's Shapiro–Wilk description labels p<.05 normal and p=.141 exceptional, apparently reversing the usual interpretation; cannot determine the actual distribution or test implementation without underlying data. Treat reported inferential results as author reports, not independently audited statistics. Individual-task time attribution is ambiguous because instruction playback can overlap task activity. Nonsignificance of total time is not evidence of equivalence. The source's H1–H5 labels are unrelated to PDC hypothesis IDs.

## PDC relevance and competing explanation
Existing P262 separates manual action counts from elapsed time; P275 separates agent action counts from time and failure effort. P332 adds a human attention/notification confound: deferring interruptions can change experience even when objective whole-workflow duration has not demonstrably changed. An H1 comparison should distinguish transport RTT, agent execution latency, delivery-to-review delay, interruption/resumption cost, review/correction and quality-checked completion. An optional same-workflow immediate-vs-deferred notification control could isolate presentation timing from AI delegation, subject to later protocol approval. Urgent dependent actions may lose time when deferred; recipient-only scripted lab instructions are not natural two-way agent dialogue. No manipulated network latency, AI inference, remote-desktop arm, field adoption or real-device energy comparison. H1 remains untested; no numerical criteria, baseline or research scope changes.
