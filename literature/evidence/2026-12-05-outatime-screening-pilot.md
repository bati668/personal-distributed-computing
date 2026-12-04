# Targeted screening-log pilot and Outatime — 2026-12-05 JST

Milestone ID: 1. Starting revision: `412156414c4ef2993a1b48afbe10ceef512de71d`. Bounded follow-up to [tranche 2](2026-12-05-screening-family-ledger-tranche2.md), not an exhaustive systematic search.

## Search and selection record

Discovery on 2026-12-05 used the web search interface with exploratory queries `site:microsoft.com/en-us/research "Outatime" speculative execution mobile cloud gaming` and `site:usenix.org/conference "remote" "latency" speculative cloud gaming interactive display` in one combined request (10 visible result records, attribution of counts to each query unavailable). A separate bounded identity-focused query `site:microsoft.com/en-us/research "Outatime" "cloud gaming"` returned 8 visible records. The latter is the denominator for this pilot only, not the search engine's total hits or an estimate of all relevant publications. No explicit date restriction requested. It is a known-item retrieval exercise, not a preregistered independent selection.

Selection rule for this bounded log: include a relevant distinct published research work with identifiable proceedings and accessible method/results; do not count project pages, presentation pages, repeated links or earlier versions separately; defer relevant works lacking accessible method/results. Rules follow existing literature policy and are not new acceptance thresholds. Single reviewer. Eight result rows in returned order:

| Row | Result | Decision |
|---:|---|---|
| 1 | [2014 technical report landing page](https://www.microsoft.com/en-us/research/publication/outatime-using-speculation-to-enable-low-latency-continuous-interaction-for-cloud-gaming/) | Earlier version of same work; not counted |
| 2 | [2015 publication landing page](https://www.microsoft.com/en-us/research/publication/outatime-using-speculation-to-enable-low-latency-continuous-interaction-for-mobile-cloud-gaming/) | Identity lead for eligible work |
| 3 | [Video 2, Korean locale](https://www.microsoft.com/en-us/research/video/outatime-using-speculation-to-enable-low-latency-continuous-interaction-for-mobile-cloud-gaming-2/?lang=ko-kr) | Non-paper |
| 4 | [Video 3, Chinese locale](https://www.microsoft.com/en-us/research/video/outatime-using-speculation-to-enable-low-latency-continuous-interaction-for-mobile-cloud-gaming-3/?lang=zh-cn) | Non-paper |
| 5 | [Video 2, default locale](https://www.microsoft.com/en-us/research/video/outatime-using-speculation-to-enable-low-latency-continuous-interaction-for-mobile-cloud-gaming-2/) | Non-paper; duplicate video identity |
| 6 | [Video 3, Japanese locale](https://www.microsoft.com/en-us/research/video/outatime-using-speculation-to-enable-low-latency-continuous-interaction-for-mobile-cloud-gaming-3/?lang=ja) | Non-paper; duplicate video identity |
| 7 | [2014 report PDF](https://www.microsoft.com/en-us/research/wp-content/uploads/2016/02/outatime_techreport2014.pdf) | Same earlier version |
| 8 | [2015 proceedings PDF](https://www.microsoft.com/en-us/research/wp-content/uploads/2016/02/p151-lee.pdf) | Same eligible work as row 2; inspect methods |

Thus 8 visible records = 4 non-paper video rows + 2 earlier-version rows + 2 records of one eligible work. One included distinct work, zero additional eligible works from this pilot. The exploratory combined results also contained already-indexed Kahawai and general publication navigation; not a separate denominator for the pilot. Historical Outatime deferral is reconciled by the primary-text access below. The 2014 report abstract describes a different headline latency claim; do not merge its values with the 2015 paper or treat it as a second study.

## 1. P104 — Outatime

[Proceedings PDF](https://www.microsoft.com/en-us/research/wp-content/uploads/2016/02/p151-lee.pdf), DOI 10.1145/2742647.2742656 printed on p. 151. Section 10.1–10.4, pp. 160–162 inspected as text and screenshots. Three user-study cohorts (23, 18, 23; total 64), two games; conventional thin client and local execution controls. Fixed emulated RTT, client and server on the same workstation for user tests, keyboard/mouse input. Doom 3 repeated conditions include randomly selected 0, 64, 128, 256, 384 ms RTT, with masking of configuration to participants and experimenter. For Study B at 128 ms, mean opinion scores were 4.4 versus 3.3 (speculative versus ordinary remote). Table 1 reports per-frame server time 32.4 ± 14.3 ms for IBR at 128 ms versus 9.4 ± 1.0 ms for thin client; authors report bandwidth ratio 1.97 at 128 ms (section 10 summary). These are source results, not PDC measurements. Different participant experience, repeated observations, emulation, game-specific prediction and graphical error tolerance constrain transfer; no modern smartphone/AR, real WAN jitter or knowledge-work comparison in the inspected user protocol. Raw data, code license and reproducibility not verified.

## Disconfirmation relevance

H1: lower apparent interaction delay is not specific to generative AI. Contrast ordinary interactive, existing predictive/async non-generative techniques and AI delegation only in a fair later protocol. Measure review/correction and durable useful output, not only subjective responsiveness. H2: fast local rollback is not cross-host restoration of equivalent application and external-resource state. H3: speculation while connected does not establish recoverability after disconnection. No baseline selected, no status promotion.

Index at start: 103 works; proposed append P104 once (104, including 81 published-text sections and 23 manuscript sections). This is a targeted evidence upgrade, not independent reproduction. Local checkout failed DNS (git ls-remote exit 128); repository checker not executed. No candidate code, experiment, holdout access or additional spending.
