# Bounded deferral and correlated human availability — evidence

Date: 2026-12-06 JST. Milestone ID: 1. Starting revision: `d260acc245e0769615d2142b66822e8579d4842d`.

## Search and screening

Queries: "Horvitz attention sensitive alerting bounded deferral notification scheduling interruption availability time Markov empirical paper"; "Horvitz notification platform architecture conveyance alerts context bounded deferral forecasting time availability Microsoft research DOI"; "Balancing Awareness and Interruption Horvitz DOI deferral 2005". Targeted search, not an exhaustive review or search-result count. Include published work with an explicit timing policy or trace evidence relevant to H1. Deduplicate by title and DOI against 109 indexed works. Exclude already indexed P092/P093, treat the 2017/2018 Okoshi reports as a possible overlapping study series until checked, and do not count technical report or author landing pages as additional works.

## 1. P110 — Horvitz et al., User Modeling 2005

Primary proceedings text (five pages) accessible at https://www.interruptions.net/literature/Horvitz-UM05b.pdf; author publication page https://erichorvitz.com/bdef_studies.htm; CNRS metadata https://pascal-francis.inist.fr/vibad/index.php?action=getRecordDetail&idt=17096552&lang=en. DOI 10.1007/11527886_59; direct DOI resolver failed. PDF page images for pp. 434–436 checked, including Figs. 1–3. Sections 1 and 2.1–2.3 inspected. The proposed policy delays a busy-time alert until a free interval or a configured upper time bound. In the Busy Context study, 113 office users contributed 4,803 rule-defined busy episodes during three business days (10:00–16:00); reported duration mean 43.12 s, SD 51.79 s. A separate two-person email case retrospectively aligned one business week's messages with state logs. With a four-minute deferral, calculated busy-time alerts declined from 20 to 4 and 80 to 0 (Sec. 2.3; Fig. 3). These are author calculations, not live measured productivity gains. Fig. 2 participant-label interpretation is not needed here. No participant traces, runnable software, or software license verified. Office rules are proxies for interruption cost; small email case, no AI task quality or network outage test, no inference about PDC users.

## Related leads (not counted)

Microsoft technical report MSR-TR-2005-87 (Achlioptas and Horvitz), official abstract: https://www.microsoft.com/en-us/research/publication/principles-of-bounded-deferral-for-balancing-information-awareness-with-interruption/ — decision-theoretic bounded deferral; methods not inspected. Okoshi et al. PerCom 2017, https://doi.org/10.1109/PERCOM.2017.7917856 and 2018 journal https://doi.org/10.1016/j.pmcj.2018.07.005 — metadata/abstract only, overlapping reported sample and result; no double count. PCP remains an uncounted preprint; see [previous extraction](2026-12-06-pcp-fixture-extraction.md).

No experiment or independent reproduction. [Provisional fixture](../research_gaps/2026-12-06-bounded-deferral-transport-fixture.md).
