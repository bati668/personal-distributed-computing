# P022 — class mix, asymmetric error costs, and paired evidence

Date: 2026-12-24 JST. Milestone ID: 1 (open). Starting revision: fc464aaada79dca2ae68c7a333e5b6a2eda84eb9. Additional spending JPY 0. Targeted evidence-quality review of an already indexed work, with descriptive algebra; not a new paper, experiment or independent reproduction.

## Source and question

Searches on 2026-12-24: "edge cloudlet task migration reproducibility" (broad navigation, no additions); "Real-Time Fusion of Device, Cloudlet & Cloud AI" Dong artifact (known-item). Directly retrieved [CMU-hosted proceedings PDF](https://www.cs.cmu.edu/~satya/docdir/edgesys26-final62.pdf), sections 5–6, Figures 8–11, and visually inspected PDF pages 4–6 (one-based). [CMU publication metadata](https://scholars.cmu.edu/2747-roberta-klatzky/publications) and [lab announcement, 2026-07-19](https://www.cmu.edu/scs/edgecomputing/news/papers-2h2026-news.html) corroborate the June 2026 workshop identity. DOI [10.1145/3812836.3814780](https://doi.org/10.1145/3812836.3814780). PDF indicates CC BY 4.0; software/data licensing and pinned implementation availability not established, no adoption.

Prior [P022 card](../papers/p022-correctable-operation-2026.md), [initial extraction](2026-12-03-multitier-ai.md), [card audit](2026-12-05-card-audit-multitier-latency.md) and [relevance adjudication](2026-12-12-m1-relevance-adjudication-p021-p030.md) already establish the two-tier case and stale corrections. This follow-up asks a narrower question: how much of the reported gain depends on the selected class mix, and can aggregate summaries establish paired uncertainty? Directory names and commit searches checked for overlaps; no complete semantic audit.

## Method and reported observations

The authors replay 70 bus video clips (35 desired, 35 undesired; mean duration 10 s) to a RoboMaster robot. The endpoint is its position at the end of the clip, not merely OCR accuracy. Traversing 0.5 m at 0.1 m/s takes 5 s. Local Tachyon/YOLO/Tesseract, remote GPT-4o and concurrent local/remote correction are compared. Figure 10 gives means and SDs over three runs. Positive-class success: local 56%, remote 50%, combined 66%; negative-class success: 46%, 97%, 100%. Overall: 51%, 74%, 83% respectively. Figure 8's 94% remote identification accuracy is an example run without the action timing requirement. Figure 9 per-frame mean latency: local 360 ms, remote 1420 ms; p99 830 and 5730 ms. Figure 11 identifies stale-result miscorrection (3% overall, 7% positive, rounded). These are author results only.

## Conditional class-mix arithmetic (not a measurement)

Let p be the positive-class share of a hypothetical deployment. Holding the published rounded class-conditional means fixed under a pure prior shift, the combined-minus-remote success difference in percentage points is

    D(p) = p*(66-50) + (1-p)*(100-97) = 3 + 13*p.

At p=0.1, 0.5, 0.9 the implied differences are 4.3, 9.5 and 14.7 points. The balanced value differs slightly from 83-74=9 due to rounding. This is not a prediction for a new population: changing case mix may also change conditional performance and latency. If false-negative and false-positive costs are c_FN and c_FP, the corresponding conditional reduction in expected error cost is 0.16*p*c_FN + 0.03*(1-p)*c_FP, before any extra inference, communication, rollback or wasted actuation costs. No cost or prevalence is assumed for PDC. A high aggregate score can conceal a poor class-specific outcome; 100% negative-case success in this small replay does not establish a zero failure probability.

The three-run SDs do not disclose paired per-clip outcomes, joint failures or covariance across methods. Repeated evaluation on the same clips does not create 210 independent clips or independent deployments. No paired confidence interval, significance claim, or effective sample size is inferred from these aggregates. Figure 8 and Figure 10 measure different endpoints and cannot be treated as a like-for-like estimate of the effect of latency alone.

## PDC implications and limits

For RQ1, compare equivalent quality-checked work and separate inference-ready from useful completion. For RQ3, preserve per-task outcomes under matched input/failure traces, categorize pending/authoritative results and include correction costs. Report workload strata and sensitivity to their mixture, rather than interpreting one chosen aggregate as general evidence. If the eventual application has a different error structure, these numerical values should not be transported. A version-aware merge or deadline policy is already motivated by the paper's section 6.4; it is not a new PDC contribution. No novel algorithm, comparator adoption, new threshold, experiment, statistical inference, source-code execution or promotion. No change to index or paper card.
