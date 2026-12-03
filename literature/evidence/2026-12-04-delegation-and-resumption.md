# Delegation and human task resumption — 2026-12-04

Milestone ID: 1. Starting revision: `459de5915a8b3869692ede177c852ccc016bbcec`. Search date: 2026-12-04. Targeted search, not systematic exhaustion. Queries: "METR early 2025 AI experienced open source developer productivity randomized trial publication 2507.09089 2026"; "human AI asynchronous delegation versus interactive agent experiment human review time CHI 2025 2026"; "CHI human AI delegation interaction asynchronous agent user study delegation direct manipulation 2025 2024"; "task interruption resumption programming task context recovery Parnin Rugaber 2011 empirical study DOI"; "AR Cue Reliability for Interrupted Task Resumption pdf"; publication-status followup for METR. Include distinct peer-reviewed primary studies with relevant methods inspected; prefer final versions; exclude overlapping conference version, organizational updates, and unverified peer-review status from new count in this pass.

## 1. P064 — Resumption strategies for interrupted programming tasks

Software Quality Journal 19, 5–34 (2011). DOI: 10.1007/s11219-010-9104-9. Evidence depth: `full_text_relevant_sections`. Author-hosted published PDFs inspected, including title-page images.

Sections 4–5, Table 3 and Figure 3: IDE logs from 86 programmers, 9,899 sessions, of which 5,175 retained sessions contain edits; survey of 414 programmers, with the internal survey results reported. Session boundaries use at least 15 minutes without an IDE event. In editing sessions, 10% have first edit within one minute; roughly 30% take over 30 minutes. In Visual Studio 91/1,213 editing sessions have no navigation to other methods before the first edit. This observational proxy includes debugging, comprehension and potentially other productive work; an IDE activity gap does not identify a causal interruption. The 2009 ICPC conference version (10.1109/ICPC.2009.5090030) overlaps and must not be counted separately.

- https://doi.org/10.1007/s11219-010-9104-9
- https://chrisparnin.me/pdf/parnin-sqj11.pdf

## 2. P065 — Conversational Agents on Your Behalf: Opportunities and Challenges of Shared Autonomy in Voice Communication for Multitasking

CHI 2025, 18 pages. DOI: 10.1145/3706598.3714017. Evidence depth: `full_text_relevant_sections`. Author-hosted published PDFs inspected, including title-page images.

Sections 5.5–6.2 and 8.3, Figures 1 and 5: 18 dyads (36 participants) compare no, shared and full conversational autonomy while the local user performs arithmetic. Relative to full autonomy, correct-answer counts are 33% lower without autonomy and 36% lower with shared autonomy (both p < .001); accuracy does not differ significantly. Users rated their own conversation quality/success lower with full autonomy, even though partner ratings remained high. Low-stakes structured fictional-character conversation; outcome correctness of the conversation was not evaluated. No manipulated RTT, no VDI, no general knowledge-work equivalence.

- https://doi.org/10.1145/3706598.3714017
- https://ycheng14799.github.io/files/publications/cheng2025surrogates.pdf

## Supplemental counterevidence — not counted

Becker et al., arXiv:2507.09089v2 (25 July 2025), DOI 10.48550/arXiv.2507.09089. Primary HTML sections 2–4 and appendices C.1.4, D and E inspected. Randomized AI permission per issue; 16 experienced OSS contributors completed 246 issues in familiar mature repositories using early-2025 tools. Author-estimated time increase 19%, 95% CI +2% to +39% (also stated in official February 2026 update). In 44 AI-allowed issues with labeled recordings, about 9% of time was attributed to reviewing/cleaning AI outputs. Active work and quality thresholds differ across settings; no RTT or isolated asynchronous treatment. Peer-reviewed venue not established in this search, so retain as supplemental, not a new index entry. Official 24 February 2026 update reports strong recruitment selection and unreliable time attribution for concurrent agents; later estimates are weak evidence and cannot be interpreted as a reliable longitudinal change. Do not generalize the early-2025 effect to current tools.

- https://arxiv.org/html/2507.09089v2
- https://metr.org/blog/2026-02-24-uplift-update/

Deferred lead: Bahnsen et al., CHI 2025, DOI 10.1145/3706598.3713685; publisher search extracts available but direct full-page fetch failed. Not counted this pass. No direct RTT-controlled deferred AI versus interactive VDI comparison established. No PDC experiment or independent reproduction. [Gap](../research_gaps/2026-12-04-delegation-and-resumption-gaps.md).
