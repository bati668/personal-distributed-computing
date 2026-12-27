# P239 — Checkpoint model versus reported schedule

Date: 2026-12-28 JST. Milestone ID: 1 (open). Starting revision: `73e1c55781db7c5136f6ca9ac48424f3bf81fa02`. Additional spending JPY 0. Documentary mathematical consistency check only.

## Search and provenance
Queries: "Workrs fault tolerant offloading checkpoint"; "Workrs fault tolerant horizontal computation offloading conference pdf 2023 Droob"; "github P7-workrs worker orchestrator repositories". Accessed 2026-12-28. [DOI](https://doi.org/10.1109/EDGE60047.2023.00036), [Tampere publication metadata](https://researchportal.tuni.fi/en/publications/fault-tolerant-horizontal-computation-offloading/). [Oulu institutional PDF](https://oulurepo.oulu.fi/bitstream/handle/10024/47200/nbnfioulu-202401111185.pdf?isAllowed=y&sequence=1) is the ten-page extended arXiv:2305.18219v1 manuscript, not the six-page conference paper despite institutional metadata. Inspected text and rendered pages 6, 7, 8 and 10 (one-based), Section IV-E, Listing 1, Section V-B/C and Appendix A. The Aalborg accepted-manuscript URL and paper-linked GitHub organization page failed; no new artifact/license verified. No new work counted. The [previous figure review](2026-12-28-p239-workrs-figure-prose-consistency.md) identifies two graph/prose issues; this record instead checks the equation against its reported schedule. Prior P239 evidence and directory filenames checked; not a corpus-wide semantic duplicate audit.

## Analytical consistency check
Equation 1/3 defines expected time for N equal useful-work segments, N-1 checkpoints:
`EY(mu,T,N,C) = N * (exp(mu*T/N)-1)/mu + (N-1)*C`, N positive integer.
Section V reports T=300 s, approximate C=6 s, mu=0.003 per second; it attributes five checkpoints (N=6, 50 s interval) to Listing 1. Numerically substitute the stated quantities into the equation using JS Math.expm1, no candidate code or simulator: `n*Math.expm1(.003*300/n)/.003+(n-1)*6`. Evaluated N=1..16; selected results (seconds rounded to three decimals):

| N | Checkpoints | Useful segment seconds | Model expected seconds |
|---:|---:|---:|---:|
| 1 | 0 | 300 | 486.534 |
| 4 | 3 | 75 | 354.430 |
| 5 | 4 | 60 | 352.696 |
| 6 | 5 | 50 | 353.668 |
| 16 | 15 | 18.75 | 398.598 |

Appendix A's positive second derivative for N>0 implies strict convexity with these parameters; since N=5 is better than both adjacent integer values, it is the unique discrete minimizer of this mathematical expression. The appendix's concluding reference to N=0 is outside the formula's domain; no checkpoint corresponds to N=1. The calculated difference between the stated 50 s schedule and the 60 s minimum is only 0.973 s (~0.276% of the minimum); approximate C, alternative operational assumptions or an unreported parameter may explain it. Do not infer an implementation defect. Listing 1 was inspected, not run, and its printed variable names/braces are not a verified executable artifact. No statistical inference or raw-data comparison. This is equation evaluation, not independent reproduction, a new formal proof of PDC, or a scientific experiment.

## PDC relevance and boundary
The formula represents exponential executor failure during useful segments with additive checkpoint cost. It does not explicitly include failures during checkpoint publication, restore/detection delay, correlated failures or missing remote copies, and does not optimize energy. Consequently the reported schedule is not a general-purpose resource policy or an empirical optimum that can be transferred directly to PDC. Preserve the distinction between a model-predicted optimum and an observed workload outcome; the prior figure discrepancies remain unresolved. This is supplementary RQ2/RQ3 evidence only, not a changed criterion, baseline, protocol, license decision or major finding.