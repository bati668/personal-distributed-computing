# P245 — Soylent: asynchronous delegation, quality and delivery boundary

Date: 2026-12-21 JST. Milestone ID: 1 (open). Starting revision: `4e67d5cdf8c3182b9373beeae204f0ac141caf3d`. Additional spending JPY 0. Literature and arithmetic only.

## Search and source identity

Queries: "asynchronous non AI crowd powered writing workflow human review correction latency Soylent Find Fix Verify word processor time user study"; "non AI asynchronous remote task delegation human review correction latency mobile email crowd assistant email task completion human time paper"; "Soylent a word processor with a crowd inside Bernstein UIST 2010 DOI author pdf MIT Stanford"; "Soylent word processor crowd inside source code github license Bernstein soylent". Targeted follow-up to [P244](2026-12-21-p244-batchactive-non-ai-comparator.md), [P198](2026-12-12-p198-wearwrite-device-review.md) and the [review-surface gap](../research_gaps/2026-12-12-rq1-review-surface-and-delegation.md). No matching title, DOI (including CACM highlight DOI), or Soylent name in the pinned 244-work index or filenames inspected. EmailValet surfaced but not screened or counted. Search is not exhaustive.

[MIT proceedings-format PDF](https://people.csail.mit.edu/msbernst/papers/soylent-uist2010.pdf), [Stanford record](https://hci.cs.stanford.edu/publications/paper.php?id=224), [DBLP](https://dblp.uni-trier.de/rec/conf/uist/BernsteinLMHAKCP10.html). DOI 10.1145/1866029.1866078; direct resolver failed. Inspected system/evaluation/discussion text and rendered PDF indices 5–7 including Fig. 4 and Tables I–II. The 2015 CACM highlight (10.1145/2791285) is an alternate presentation, not another independent study here.

## Source-reported evidence and arithmetic

The Word add-in delegates edits to paid humans, filters candidate edits in three stages and lets authors choose returned edits. Shortn evaluation uses five selected texts (1–7 paragraphs), 20-minute stage timeout, 6–10 initial workers and 3–5 in later stages. Reported worker-stage median summaries: 118 s work and 18.5 min waiting; Table I per-paragraph turnaround ranges span 44–489 min. They are distinct estimands: summing medians does not reconstruct the end-to-end median. The 20-minute timeout is not an end-to-end deadline.

Crowdproof: five selected inputs, 49 labeled errors, 33 flagged, 29 corrected (Table II sums agree). Conditional correction 29/33 = 87.9%; unconditional correction 29/49 = 59.2%; 20/49 = 40.8% original errors remain uncorrected, not a measure of new errors or overall document quality. Median worker-stage work 2.8 min and wait 17.6 min; table per-paragraph turnaround spans 42–96 min. No final author active-time or correction-time distribution. The Human Macro experiment separately distinguishes intention (88%) from accuracy (70.8%); 10 participants plus 5 author-written prompts, five requested worker responses per command. This is not a matched network-latency study.

Secondary arithmetic discrepancy in Shortn results (PDF index 6): 126 suggestions, 37 ungrammatical; the stated 33/137 = 26.1% is inconsistent (33/137 = 24.09%; 33/126 = 26.19%). Do not assume the intended denominator or author correction. No raw data inspected.

## Interpretation for PDC

A conditional quality rate can be high even when many required fixes remain. A candidate RQ1 diagnostic is to keep the complete original task denominator and distinguish submission, result readiness, client delivery, human review, correction and quality-checked completion. Report failed/abandoned tasks and new errors as separate outcomes rather than counting reviewed suggestions as completed tasks. For AI and deterministic asynchronous controls, keep output obligations and review resources comparable. Human crowdsourcing is a historical competing explanation for delegation/verification, not an adopted deterministic baseline or a zero-cost runnable comparator. P198 already demonstrates review-device escalation; this source adds conditional-versus-unconditional error coverage and timing boundaries. No independent evidence that requester productivity improves; no randomized equal-quality author comparison, WAN manipulation, or carried-device restriction. No novel gap established or H1 amendment.

## Artifact and cost

Stanford's software link resolves to [Google Code Archive](https://code.google.com/archive/p/soylent); project metadata endpoint was inaccessible. Original prototype depends on Word/VSTO/WPF and TurKit/Mechanical Turk. Source archive, exact revision, licenses, dependency closure and runtime not verified. Historical study used paid workers; no worker recruitment, paid service, code acquisition/execution or adoption in this run. No new H3 prerequisite.
