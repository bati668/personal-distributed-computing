# Agent-mediated work and AR sensor authority — 2026-12-04

Milestone ID: 1. Starting revision: `32cd313fb6b46b65aacca69a32f873109337ed3c`. Search date: 2026-12-04. Targeted queries: "AI agents field experiment software developers autonomous coding agent randomized study peer reviewed 2025 2026 productivity"; "augmented reality sensor permissions security privacy world driven access control USENIX paper"; "Securing augmented reality output Arya USENIX security 2015 paper"; publisher and full-text followups. Inclusion: distinct primary published work relevant to RQ1 or endpoint security, with relevant methods/results accessible. The ESEM emerging-results track is labeled explicitly; not equivalent to mature confirmatory evidence. Exclude abstract-only leads and duplicate versions. Not exhaustive.

## 1. P094 — The Effects of Generative AI on High-Skilled Work: Evidence from Three Field Experiments with Software Developers

Management Science 72(11), 9408–9420; online 2026-02-27. DOI: 10.1287/mnsc.2025.00535. Evidence depth: `preprint_full_text_relevant_sections_published_metadata`.

Three company field RCTs, 4,867 developers. February 2025 author manuscript, sections 3–4 and Table 2: pooled precision-weighted IV estimate for weekly completed PRs +26.08% (SE 10.3 percentage points); commits and builds are intermediate proxies. Build success is a limited quality measure; another Accenture experiment was relegated to an appendix after a layoff affected 42% of participants. Final methods not inspected. Code completion rather than autonomous delegation; no network or PC-ownership intervention.

- https://doi.org/10.1287/mnsc.2025.00535
- https://economics.mit.edu/sites/default/files/inline-files/draft_copilot_experiments.pdf

## 2. P095 — Echoes of AI: Investigating the downstream effects of AI assistants on software maintainability

Empirical Software Engineering 31, article 161; 2026-06-09. DOI: 10.1007/s10664-026-10889-1. Evidence depth: `full_text_relevant_sections`.

Two-phase controlled Java/Spring Boot feature-extension study, 151 participants (95.4% professionals); Phase 2 randomized 75 participants to manually extend another developer's solution. Phase 1 AI use was not randomized: 30.7% shorter median completion time, observational. Phase 2 detected no clear downstream time or code-quality difference; uncertainty does not establish equivalence. Small application, varied learning/setup time, late-2024 tools; sections 3, 4.4, 5–7. No RTT or device manipulation.

- https://doi.org/10.1007/s10664-026-10889-1
- https://link.springer.com/article/10.1007/s10664-026-10889-1

## 3. P096 — Does Working with AI Agents Change How Developers Code, Test, and Review?

ESEM 2026, Emerging Results, Vision & Reflection track, LIPIcs article 67; 2026-10-05. DOI: 10.4230/LIPIcs.ESEM.2026.67. Evidence depth: `full_text_relevant_sections`.

Observational AIDev study, 669 developer–repository pairs in 103 agent-active repositories, 228 pairs in 148 controls. Sections 3–5, Tables 1, 2, 4 and 5: median PR description length 304 to 537.5 characters (+76.8%); comparison suggests an association with documentation and testing. None of four review metrics remained significant in DiD after multiplicity adjustment. Controls split at median PR date; first visible agent PR is not first AI use. Selection on sustained agent activity and merged PRs, heuristic test filenames, short observation window and unobserved workflow changes limit inference. Emerging-results paper, not randomized, no direct human time/quality/network outcomes.

- https://doi.org/10.4230/LIPIcs.ESEM.2026.67
- https://drops.dagstuhl.de/storage/00lipics/lipics-vol394-esem2026/LIPIcs.ESEM.2026.67/LIPIcs.ESEM.2026.67.pdf

## 4. P097 — Erebus: Access Control for Augmented Reality Systems

USENIX Security 2023, pp. 929–946. DOI: not confirmed. Evidence depth: `full_text_relevant_sections`.

Survey of 17 AR systems and 45 apps; contextual least-privilege sensor access prototype using ARCore/Unity. Sections 4–6, Appendix B: five prototype apps, over 2,000 frames on Galaxy S22 Android 13. Table 10 face filter latency 62.74 vs 38.46 ms without background readback; Appendix B.4 remote maintenance delivers 21 vs 29 viewable images/s at buffer size 2. Raw image filtering costs and recognition errors matter; not a proof of privacy, borrowed-host isolation, or offline authorization. No DOI in official BibTeX; canonical publisher URL used.

- https://www.usenix.org/conference/usenixsecurity23/presentation/kim-yoonsang
- https://www.usenix.org/system/files/usenixsecurity23-kim-yoonsang.pdf

PDF visual inspection: author manuscript p. 11 (weighted IV and excluded experiment), ESEM p. 67:8 (review comparison), Erebus p. 946 (Tables 10–11 and Appendix B). The final Management Science methods were not accessed. Deferred leads: NBER working paper 35275 (publication status and methods not reviewed), Recognizers (USENIX Security 2013), Arya (IEEE S&P 2017), LensCap (primary methods not inspected here); none counted. No code/artifact/license evaluation or reproduction. All four results are from original authors, not PDC measurements. [Gap](../research_gaps/2026-12-04-agent-output-and-sensor-authority-gaps.md).
