# Review context and interrupted service — targeted evidence

Date: 2026-12-06 JST. Milestone ID: 1. Starting revision: `6784dba0f5e83c0d29a5515e212fb57856c11ee5`.
Search strings: "task resumption interruption cues computing user activity context task switching restoring context Iqbal Horvitz 2007 disruption recovery"; "queueing interrupted server correlated availability service interruptions Markov modulated queue preemptive resume paper"; "Federgruen Green queueing systems with service interruptions 1986 full text pdf Columbia"; "RFC 9110 If-Match lost update strong comparison conditional request 412".
Inclusion: distinct peer-reviewed work directly relevant to interruption/recovery or availability, with relevant methods/results accessible; deduplicate DOI and normalized title against 112 starting entries. This is targeted screening, not a systematic search of all databases.

## 1. P113 — Iqbal and Horvitz (CHI 2007)
DOI 10.1145/1240624.1240730; pp. 677–686. Source PDF hosted by Microsoft Research; read lifecycle, data collection, lessons and summary, and visually inspected PDF pages 3, 8, 9. Publication identity cross-checked with Microsoft Research and DBLP.
The DART observational deployment covered 27 employees over two weeks, collecting 2,267 hours in 974 sessions; 14 participants were interviewed. The authors' summary reports 27% of suspensions with over two hours before resumption. Their window/activity-based return definition is a proxy, not a measure of correct completed work; observational design and one organization limit causal inference and transport to AR/AI use. Their proposed recovery features already include saving broader task context, restoring access, and action playback; those suggestions are not randomized efficacy results.
Sources: https://doi.org/10.1145/1240624.1240730 ; https://www.microsoft.com/en-us/research/wp-content/uploads/2016/11/CHI_2007_Iqbal_Horvitz-1.pdf ; https://www.microsoft.com/en-us/research/publication/disruption-recovery-computing-tasks-field-study-analysis-directions/ ; https://dblp.org/rec/conf/chi/IqbalH07.html.
Code, raw traces, redistribution license and executable reproduction not verified; no source copied into repository.

## 2. Interrupted service (lead, not added)
Federgruen and Green, Operations Research 34(5), 752–768 (1986), DOI 10.1287/opre.34.5.752. Publisher abstract https://pubsonline.informs.org/doi/10.1287/opre.34.5.752 describes FCFS single server, Poisson arrivals, alternating service availability and general distributions; exact results for exponential on-times. Full text/methods not verified, no numerical extraction. Relevant follow-up for correlated outages; not counted. Related 1988 sequel surfaced in search but not inspected or counted.

## 3. Existing conditional update control (standard, not a paper)
RFC 9110 (2022), sections 13.1.1 and 13.2.2, https://www.rfc-editor.org/rfc/rfc9110.html#name-if-match : strong entity-tag comparison before state-changing operations; failed condition prevents requested modification, ordinarily 412 or already-applied success where applicable. This is existing version checking, not a guarantee of informed approval, multi-resource atomicity or external-effect deduplication. No implementation adopted.
