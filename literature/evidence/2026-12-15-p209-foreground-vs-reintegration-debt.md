# P209 — Foreground continuity versus reintegration debt

Date: 2026-12-15 JST. Milestone ID: 1 (open). Starting revision: `64f3b02059f1f39a5c57e07fee28e3e8e921612c`. Additional spending: JPY 0. Targeted counterevidence follow-up to [P086 reconnect pause](2026-12-15-p086-reconnect-pause-boundary.md) and [P014 estimands](2026-12-10-p014-task-substitution-and-reintegration-estimands.md).

## 1. Search, identity and inclusion

Queries: `Coda "Experience with Disconnected Operation in a Mobile Computing Environment" reintegration reconnect hoard cache preparation`; `Coda weak connectivity trickle reintegration paper disconnected operation repeated reconnection bandwidth`; `Mummert Ebling Satyanarayanan Exploiting Weak Connectivity for Mobile File Access 1995 DOI cache validation trickle reintegration measurements`; `site:cs.cmu.edu coda weak connectivity mobile file access 1995 pdf Mummert`; `"10.1145/224056.224068" Mummert ACM Crossref`; `DBLP Mummert Ebling Satyanarayanan exploiting weak connectivity mobile file access 1995 224068`. Access date 2026-12-15. Include primary research addressing the concrete repeated-reconnection cost question, not a new general count-expansion pass; exclude secondary summaries, alternate copies and earlier Coda papers from new-work counting. Complete retrieval/exclusion denominator unknown.

Mummert, Ebling and Satyanarayanan, SOSP 1995, pp. 143–155. [CMU publication listing](https://www.cs.cmu.edu/~coda/docs-coda.html) and [13-page proceedings-format PDF](https://www.cs.cmu.edu/~coda/docdir/s15.pdf). Inspected text and rendered printed pages 146–147 and 150–154. DOI 10.1145/224056.224068 is reported in [a later article's reference list](https://pmc.ncbi.nlm.nih.gov/articles/PMC4916333/) and [Lacuna metadata](https://lacuna.tiptreesystems.com/work/exploiting-weak-connectivity-for-mobile-file-access-s5gs). [INIST bibliographic metadata](https://pascal-francis.inist.fr/vibad/index.php?action=getRecordDetail&idt=2996538) includes alternate 10.1145/224057.224068 for the same title; do not count it separately. ACM, Crossref and direct DBLP lookup were unavailable. DOI not publisher-verified. The pinned index had no normalized title, either DOI or P209 match; P013/P014 are distinct earlier work on the same system. P209 is a provisional inclusion, not independent verification. No copied PDF or raw trace redistribution.

## 2. Source extraction and limits

Sections 4.2–4.3: volume-level validation can avoid object-by-object revalidation when volume state has not changed; otherwise object validation is needed. Background update propagation trades immediate consistency for foreground responsiveness. An aging window permits cancellation of redundant pending operations; earlier transmission reduces opportunities for cancellation. Section 6.1/Fig. 9 reports roughly four weeks of deployment data from 16 desktops and 10 laptops. Mean per-client successful volume validation fractions were 97% and 98% respectively; missing-stamp frequencies 3% and 4%. These are conditional and historical, not probabilities of safe task completion or reconnection success.

Section 6.2/Figs. 11–14: live trace replay, four deliberately selected 45-minute traces spanning log compressibility 8%, 32%, 69%, 94%; four bandwidths (10 Mb/s, 2 Mb/s, 64 Kb/s, 9.6 Kb/s), two think thresholds (1, 10 s), two aging windows (300, 600 s). 64 parameter cells, each reported timing mean of five trials. Isolated DEC pc425SL client and DECstation 5000/200 server, each 32 MB, Mach 2.6; ISDN emulated, other links real; 10-minute warming period omitted from timing; write-disconnected at all bandwidths. Single-process replay; selected traces are not independent random user workloads. Raw traces not retrieved.

## 3. Matched endpoint counterexample

Holst, think threshold 1 s, aging window 600 s (Fig. 12b and 14b):

| Network | Foreground elapsed mean (s) | Ending pending CML (KB) |
|---|---:|---:|
| Ethernet | 2004 | 70 |
| Modem | 2009 | 2289 |

Source values, not our measurement. Relative foreground difference = (2009-2004)/2004 = 0.2495%; ending pending CML ratio = 2289/70 = 32.7. This is a descriptive contrast of source means, not a statistical test or confidence interval; no equivalence claim. Fig. 14 warns that transmitted fragments can overlap pending log accounting and transmitted log records differ in size; do not treat these bytes as exact missing authoritative bytes or infer drain time directly.

For RQ3, distinguish foreground completion, durable local custody, remote authoritative acceptance, and pending reconciliation after the observation cutoff. A method may reduce foreground latency while shifting work or risk past the cutoff. For repeated reconnects, inspect whether validation consumes short windows, whether previously transferred fragments survive a cut, and how pending work accumulates. A prospective negative control is an existing asynchronous log/replication mechanism under equivalent task, local storage, initial preparation and fault conditions. If it yields equivalent recoverability without a new OS, PDC novelty is not supported by continuity alone. This is a candidate observation, not a changed criterion or protocol, not a new experiment or proof.

The source does not measure modern AR/AI workloads, arbitrary borrowed-host loss, complete post-cutoff drain times in the selected contrast, or modern energy/cost; no causal generalization from the small replay suite. No implementation/license adoption, raw trace acquisition, execution, hypothesis promotion, or independent reproduction.
