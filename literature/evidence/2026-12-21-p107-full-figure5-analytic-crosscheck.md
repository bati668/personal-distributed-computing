# P107 — full Figure 5 analytic cross-check

Date: 2026-12-21 JST. Milestone ID: 1 (open). Starting revision: `66551517618fbc447331326ed518da449fc4d63a`. Additional spending JPY 0. Documentary numerical cross-check by hand, not executed code, a scientific experiment, independent reproduction, or a claim of author error.

## Search, source and deduplication
Known-item searches: "When Should Users Check Modeling Confirmation Frequency Multi-Step Agentic AI Tasks Zhou dynamic programming code github recurrence CHI 2026"; "arxiv 2510.05307 confirmation frequency algorithm dynamic programming appendix code"; '"When Should Users Check" "github" Zhou confirmation scheduler'; '"When Should Users Check" "code" "Zhou" confirmation artifact'. DOI 10.1145/3772318.3790655, CHI 2026 (April 13–17). The [author lab](https://tail.cc.gatech.edu/publications/zhou-chi-2026/) identifies the publication. [v3 PDF](https://arxiv.org/pdf/2510.05307v3), dated May 7, pages 7 and 9 (one-based) visually inspected: Eq. (1), Figure 5 and its pseudocode. [v3 HTML](https://arxiv.org/html/2510.05307v3) and [unversioned HTML](https://arxiv.org/html/2510.05307) (header identifies v4 dated September 15) Sections 5.1–5.4 inspected. Explicit v4 HTML/PDF, unversioned PDF and direct DOI retrieval failed in this run; no publisher byte equivalence or current v4 figure verified. The v4 HTML still prints the predecessor-state continuation in Eq. (1). Paper license CC BY 4.0 is not a software license. No verified source artifact or software license located in targeted search; absence not established. No code acquired or executed. Existing index P107 counted once; no new entry, no index change.

Read [recurrence audit](2026-12-06-p107-recurrence-audit.md), [three-cell Figure 5 audit](2026-12-06-p107-figure5-repair-semantics.md), [prior analytic fixtures](../research_gaps/2026-12-06-h1-recurrence-fixtures.md), [analysis-unit audit](2026-12-17-p107-analysis-unit-and-domain-aggregation.md), and [critical-path gap](../research_gaps/2026-12-05-confirmation-critical-path.md). New bounded work is extending the earlier three-cell match to all fifteen cells, not reasserting the already-known self-reference as new.

## Full table reconstruction under an alternative arithmetic convention

Use one-based action indices i..j inclusive, p=(.7,.7,.9,.85,.85), unit confirmation, diagnosis and redo cost, no correction cost as in the displayed solver. Let Q(i,j)=product of p[k] for k=i..j; W(i,m)=product of p[k] for k=i..m-1 times (1-p[m]); G(6)=0. The earlier three-cell note suggests a distinct recurrence:

B(i,j)=1+Q(i,j)*G(j+1)+sum over m=i..j of W(i,m)*[(m-i+1)+(j-m+1)+G(m+1)]
G(i)=min over j>=i of B(i,j).

This convention charges diagnosis through first error and redo through the checkpoint, then continues from the action after the first failed action. It is an arithmetic hypothesis about the figure, NOT a physically established repair model. In particular, charging redo through j and continuing from m+1 can overlap work when m<j; do not interpret the recurrence as guaranteeing that all redone actions are accepted. The printed equation's stationary predecessor-state interpretation is different and retains the self-loop discussed previously.

All values below obtained by substitution from row 5 backward, retaining precision before rounding; no candidate program, simulation or source reproduction executed. A dash is a cell outside the feasible checkpoint range.

| i | j=1 | j=2 | j=3 | j=4 | j=5 | minimizing j |
|---|---:|---:|---:|---:|---:|---:|
| 5 | — | — | — | — | 1.3 | 5 |
| 4 | — | — | — | 2.6 | 2.0275 | 5 |
| 3 | — | — | 3.2275 | 3.07775 | 2.77775 | 5 |
| 2 | — | 4.37775 | 4.362575 | 4.65225 | 4.822225 | 3 |
| 1 | 5.962575 | 5.7831975 | 6.121575 | 6.6904975 | 7.1657075 | 2 |

Example B(3,5)=1+.1*(4+2.0275)+.135*(4+1.3)+.11475*4=2.77775. Example B(1,2)=1+.49*2.77775+.3*(3+4.362575)+.21*(3+2.77775)=5.7831975. All 15 entries round to the corresponding visually read v3 Figure 5 cells (row 1: 5.96,5.78,6.12,6.69,7.17; row 2: 4.38,4.36,4.65,4.82; row 3: 3.23,3.08,2.78; row 4: 2.60,2.03; row 5: 1.30). All 5 minimizing choices match the displayed choices; no-error path checks actions 2,3,5. Agreement is a finite table match at displayed precision, not uniquely identifying the source implementation, its repair semantics or the human-study scheduler. The one-step stationary Eq. (1) reading remains 1.30/.85=1.5294118 versus 1.30 in the displayed table. Preserve both models rather than silently substituting one for the other.

## Reproduction readiness and limits

The arithmetic schedule can in principle be computed offline with supplied probabilities and costs, without inference or paid services. A later authorized isolated implementation can use the fifteen public cells and the prior stationary analytic fixtures as separate diagnostic targets; label which recurrence is used and retain discrepancies. Ask for the authors' executable artifact, exact repair/continuation semantics, corrected-action success probabilities and original analysis details before claiming faithful reproduction. Figure matching does not recover the main 48-person controlled study, which used scripted timing and errors, nor estimate physical WAN latency or user blocked time. Same-task public synthetic reconciliation remains only a proposal; no baseline adoption, new criterion, H3 prerequisite, or novelty assertion.

Local git ls-remote failed DNS (exit 128); no checkout in /mnt/data; check_repository.py not executed. bwrap absent from PATH; historical sandbox probe failed; no fresh preflight or unsafe execution. run_checks.py not applicable (documentation only). No protected edits, holdout access, paid API, cloud start, experiment or promotion.
