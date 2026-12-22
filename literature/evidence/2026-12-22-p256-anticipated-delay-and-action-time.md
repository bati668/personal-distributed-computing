# P256 — Anticipated system delay and pre-feedback action time

Date: 2026-12-22 JST. Milestone ID: 1 (open). Starting revision: `1e28ff2944562e7e6160e5ef3c2f550f6e0f42ec`. JPY 0. Targeted known-topic screening, not an exhaustive systematic search or an experiment.

## Search and selection

Search expressions (web, 2026-12-22): "human computer interaction LLM response latency streaming waiting time user study large language model response delay CHI"; "AI assistant response latency asynchronous user study waiting time multitasking generative AI CHI 2025 2026"; '"To Use or Not to Use" "Impatience" Qiao PDF CHI 2025'. The latter query also surfaced this paper. P067 is already indexed. Qiao et al. (10.1145/3706598.3714103) is a distinct lead, but both author and ACM PDFs failed; not counted. Select P256 for direct manipulation of feedback delay and separation of human response time from the current inserted delay. No duplicate title or DOI in the pinned index. The institutional repository identifier 10.5283/epub.77014 refers to this same paper, not another work.

## Entry 1 — primary source and method

Johanna Bogon, Sabrina Hößl, Christian Wolff, Niels Henze, David Halbhuber. Cognitive Integration of Delays: Anticipated System Delays Slow Down User Actions. CHI 2025, April 26–May 1, Yokohama. DOI 10.1145/3706598.3713475. University repository explicitly identifies the published version and CC BY 4.0. Read Sections 1, 3–5.3, and inspected PDF page images 6, 7, 9 (one-based), including Figure 2 and Tables 1–2. Source: https://epub.uni-regensburg.de/77014/ and https://epub.uni-regensburg.de/77014/1/3706598.3713475.pdf. Article license is not a software/data license.

50 participants, 480 experimental trials per participant (24,000 nominal trials; not independent people), eight rounds, four two-round blocks, within-person 4 x 2 design. A fixed left/right target-specific feedback delay of 0 or 600 ms was counterbalanced across participants; trial order randomized. RT measures lateral target appearance to successful click, before the manipulated feedback delay. Unity 2020.3.14f1, local Intel i7/Nvidia GT970/16 GB workstation, 60 Hz display, mouse/headset. Separately measured baseline click-to-visible-particle latency: 57.51 ms (SD 9.73), 60 camera measurements at 240 fps; not identical to the delayed hit feedback endpoint. No network manipulation or AI.

## Results reported by authors (not PDC measurements)

Table 1 rounded within-block mean RT differences (delayed minus immediate), in ms: 19, 24, 52, 81. Bonferroni-adjusted p: .756, .378, <.001, <.001. Section 4.1 reports overall mean RT 1019 vs 975 ms and delay main effect F(1,49)=18.0, p<.001, partial eta squared .27; block x delay interaction F(2.29,112.28)=5.7, p=.003, partial eta squared .10, Greenhouse-Geisser epsilon .764. Final-block paired Cohen's d=.673. Figure 3B/section 4.1 show first-block difference 19.4 ms (SD 102) and final approximately 81 ms (SD 121). Do not infer unrounded differences from rounded condition means. Error-rate interaction p=.524, no significant delay main effect (p=.170); not proof of equal accuracy.

RT analysis excludes first trial per round, missed targets (12%), RT above 4000 ms and participant-condition outliers beyond 3 SD; 86% retained. Error-rate analysis retains 98%. The authors report robust nonparametric and outlier sensitivity analyses; not independently checked. Raw data and scripts are advertised at https://osf.io/e2mc9, but access failed in this run, so no artifact/license or exact calculation verification.

## PDC interpretation and limits

An interaction's time budget may include both critical-path system wait and altered human action time associated with prior exposure. The latter cannot be estimated from current RTT or a synthetic sum of waits alone. The source's manipulation happens after the current measured click; this avoids mechanically counting 600 ms as RT. It does not isolate motor initiation from recognition/planning/movement, nor exclude a speed-accuracy tradeoff. A local fixed target-specific delay, two levels, short session and successful-trial conditioning do not identify an effect for variable WAN latency, mobile/AR interaction, AI delegation, knowledge-work quality or transfer between interfaces. No evidence here that immediate acceptance feedback removes the behavioral effect; this is an author suggestion. The final approximately 81 ms must not be used as a PDC parameter.

For RQ1, history/order and feedback semantics are possible competing explanations in matched-quality comparisons, especially when sequentially testing network conditions. Preserve exposure order and distinguish human action time, observed blocked time and final quality; a purely synthetic latency fixture cannot measure the human adaptation component. This is a methodological consideration, not an amended protocol or added acceptance gate. P067 covers perceived LLM latency; P254 and P255 cover review/interruption costs. The proposed H1 remains untested. No novelty or architecture claim. No new hypothesis revision or experiment.

## Access and provenance

Published paper and institution metadata accessible; OSF unavailable, publisher-byte identity not independently checked. No code, data, personal records, or images copied or executed. No paid service. No holdout or protected-path changes.
