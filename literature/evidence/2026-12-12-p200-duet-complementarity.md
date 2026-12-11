# Source review — complementary devices versus additional dependencies

Access date: 2026-12-12. Starting revision: `b061ece979728ccfe6e43277dffd96725b891aa6`. Milestone ID: 1. Additional spending JPY 0.

## Search and screening

Queries: `XDBrowser cross device browser research paper Nebeling 2016 PDF study`; `Duet exploring joint interactions on a smart phone and a smart watch paper PDF study`; `"XDBrowser: User-Defined Cross-Device Web Page Designs" pdf Nebeling DOI`; `"XDBrowser" Nebeling 144 designs synchronization PDF`; `"Duet: Exploring Joint Interactions on a Smart Phone and a Smart Watch" "2556955" ACM 159 168`. Inclusion: distinct relevant conference/journal work with accessible primary methods and outcomes; exclude alternate copies and abstracts from the new full-method count. This is targeted follow-up, not an exhaustive database search. Total search hits/exclusions unknown. The starting index has 199 works; neither Duet nor XDBrowser matches its normalized title or DOI. XDBrowser (2016, DOI 10.1145/2858036.2858048) was found in [CHI proceedings abstracts](https://chi2016.acm.org/wp/chi-2016-proceedings/) and official ACM video metadata, but full methods were not obtained. Keep it as a lead, not a counted work. The DOI resolver was inaccessible for both papers.

## 1. P200 — Duet

Primary [proceedings PDF](https://damassets.autodesk.net/content/dam/autodesk/research/publications-assets/pdf/duet-exploring-joint-interactions.pdf), [Autodesk publication record](https://www.research.autodesk.com/publications/duet-exploring-joint-interactions-on-a-smart-phone-and-a-smart-watch/). DOI printed on p. 159: 10.1145/2556288.2556955. Inspected implementation (p. 161), technical evaluation (pp. 163–164), application examples (pp. 164–166), user feedback and limitations (pp. 166–167); visually checked printed pp. 163, 165, 166.

- Hardware: Galaxy S4 and Sony SmartWatch, with Bluetooth and phone-hosted watch operation. Gesture recognition uses decision trees for five techniques; cross-device gestures use rules.
- Technical study: 12 participants, 15 conditions, four evaluated blocks and ten trials per condition (7,200 observations); initial block for training, technique order counterbalanced. Repeated observations are not 7,200 independent people. Table 2 reports pooled 10-fold, within-user and leave-one-user-out accuracy. Hold-and-flip: 97.56%, 90.11%, 85.29% respectively (leave-one-user-out SD 10.90 percentage points). Double bump: 93.87%, 92.10%, 88.33% (SD 9.89 points). Pooled minus unseen-user differences are 12.27 and 5.54 percentage points, descriptive only. Table 3 rule-based gestures: 95.83–98.61%. No PDC recognition experiment or independent reproduction.
- Feedback study: 10 participants, approximately one hour, exploratory demonstrations and subjective feedback, not a controlled task productivity comparison. Some participants requested fallback for missing devices. Authors acknowledge laboratory recognition may not generalize to ordinary use.

Limits: no AI workload, no AR headset, no resource migration, no quantitative loss-of-device fallback evaluation or long-term productivity evidence. Recognition accuracy is not authorization correctness. No inference of statistical significance from descriptive differences; raw data, source license and buildability unverified. Do not copy the PDF or source code into the public repository.

PDC interpretation: distinguish optional interface complementarity from mandatory dependencies. See [provisional gap](../research_gaps/2026-12-12-rq1-rq3-device-dependency.md) and [P199](2026-12-12-p199-context-aware-migration.md). These are research design implications, not verified findings.
