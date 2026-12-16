# P036/P037 — Deadline-bounded quality and paired-outcome identifiability

Date: 2026-12-17 JST. Milestone ID: 1 (open). Starting revision: `8f5214d91e1d630641787e84d61b281535cf0ab5`. Additional spending: JPY 0. Targeted literature-method supplement and conditional arithmetic, not an executed PDC experiment.

## Search and provenance

Queries: "Leonardo Pavanatto dissertation virtual monitors productivity 2021 physical monitors HoloLens 2 dissertation task accuracy statistical analysis"; '"Do we still need physical monitors" Pavanatto dataset supplementary dissertation'; '"Do we still need physical monitors" "759" IEEE PDF Pavanatto'; '"Design and Evaluation of Virtual Displays to Enable the Future of Work from Anywhere" Pavanatto thesis'. Include P036/P037 relevant methods and results, and associated author documents only as supplemental provenance. Exclude duplicate study reports from paper counts. Reviewed pinned original spatial review, P036 card, December 9 substitution-denominator review, December 10 F-tail audit, December 11 display-path/period audit and December 13 published-source audit. The incremental focus is the time cap and joint binary outcome, not a repeat of the omnibus F audit.

- P036, IEEE VR 2021, DOI https://doi.org/10.1109/VR50410.2021.00103. [Author manuscript](https://leonardopavanatto.com/wp-content/uploads/2021/01/VR21__Do_we_still_need_physical_monitors__An_evaluation_of_the_usability_of_AR_virtual_monitors_for_productivity_work.pdf), sections 3.5–3.7, 4.1–4.2, Tables 2–3; zero-based PDF pages 3, 4, 5 visually inspected. [IEEE document](https://ieeexplore.ieee.org/document/9417776) returned JavaScript gate; no depth upgrade.
- P037, Frontiers in Virtual Reality 2023, DOI https://doi.org/10.3389/frvir.2023.1215820, [published HTML](https://www.frontiersin.org/journals/virtual-reality/articles/10.3389/frvir.2023.1215820/full), sections 3.5–3.7, 4.1–4.2. Distinct sample and apparatus, not a duplicate of P036.
- [2021 doctoral consortium author copy](https://leonardopavanatto.com/wp-content/uploads/2021/09/ISMAR21__DC.pdf), section 3 and reference 2, page image 1 inspected: explicitly summarizes the same 18-person P036 experiment. It supplies neither new independent observations nor a correction of the prior inferential issues. Not indexed. [Author publication list](https://leonardopavanatto.com/publications/) identifies a 2024 dissertation and [repository handle](https://hdl.handle.net/10919/121101). Both the handle and linked [dissertation PDF](https://leonardopavanatto.com/wp-content/uploads/2024/11/Pavanatto_Soares_L_D_2024.pdf) failed retrieval; contents and overlap not assessed.

## Deadline-bounded work

P036 used 18 participants, repeated physical/hybrid/virtual conditions on a PC and HoloLens 2, seven question blocks with fixed document positions. The final free-text synthesis was limited to 240 seconds; quality scoring includes missing information or truncated answers. Its reported feedback-block means are 220.51 s physical and 235.65 s virtual (Table 3), both near the cap. P037 used 27 participants and workstation/virtual/laptop conditions, eight blocks including email, and retained the same 240-second cap for the synthesis. Its overall score was about 82%, but the synthesis item had reported correct proportions of 62.96%, 59.25%, 37.03% for workstation, laptop and virtual respectively (section 4.2, reported three-arm chi-square p=.1168). The studies' overall time measurements and scores do not identify unrestricted time to correct completion; deadlines, incomplete responses and semantic quality must be kept distinct. The fraction actually timing out cannot be recovered from these summaries. No inference that the cap caused the difference.

## Conditional paired arithmetic

P037 is a within-person comparison. Assuming all 27 participants supplied binary scores in both workstation and virtual conditions, the displayed proportions correspond approximately to 17 and 10 correct answers respectively. Let k be the number correct in both; feasible k = 0..10. Discordant counts are 17-k and 10-k. The marginal difference is fixed at 7/27 (25.93 percentage points); the joint table is not identified. The ordinary two-sided exact conditional McNemar p-value varies with k from 0.24778856 (k=0) to 0.015625 (k=10). These endpoints are hypothetical compatible tables, not reconstructed participant observations or corrected p-values. No multiple-comparison adjustment, period/order modeling, missingness analysis, or claim of significance. The paper's reported three-arm test is a different contrast.

Executed locally with Python 3 standard library, no downloaded code:
```python
from math import comb
n,a,b=27,17,10
for k in range(max(0,a+b-n),min(a,b)+1):
    x,y=a-k,b-k
    m=x+y
    p=min(1,2*sum(comb(m,i) for i in range(min(x,y)+1))/2**m)
    print(k,x,y,round(p,8))
```
The feasible p-values in increasing k order were .24778856, .22952294, .21003962, .18924713, .16706848, .14346313, .11846924, .09228516, .06542969, .0390625, .015625.
This arithmetic is not source-data reanalysis, independent reproduction or an experiment.

## Provisional PDC implication

For future matched-quality human work comparisons, preserve per-participant/per-task paired records, deadline status, correctness, and elapsed time separately; avoid treating a timed-out attempt as a fast success, discarding failures, or equating non-significance with equivalence. If a deadline is part of the task, report success by that deadline; if unrestricted time to a correct output is the target, explicitly account for noncompletion/censoring. This does not select an estimand, threshold, or comparator for an approved protocol, and does not modify the existing browser fixture. No PC ownership replacement, H1–H3 validation, or novelty claim. Original paired records unavailable; no data request or candidate execution. New registered works 0.
