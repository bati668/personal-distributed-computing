# P199 — Context-aware interface migration and attention

Date: 2026-12-12. Milestone ID: 1. Starting revision: `06f690f3d1f0a1054e4fad982da536c1cce8c442`.

## 1. Screening

Targeted follow-up to P198, not exhaustive. Search strings: "cross device task continuity activity migration user study cross device computing review context large display smartphone HCI Deep Shot"; "XDBrowser User Defined Cross Device Web Page Designs Nebeling Dey CHI 2016 DOI PDF study". Followed P198 references 7 (Duet) and 25 (XDBrowser); latter's DOI in WearWrite incorrectly matches WearWrite itself (visually checked PDF page 12). The CHI 2016 proceedings identify XDBrowser as a separate work; candidate DOI 10.1145/2858036.2858048, direct DOI access failed; defer full review. Duet deferred. Chose Ghiani et al. for accessible measured handoff study. No corresponding title or DOI in starting index. Include distinct journal paper, not another edition. [PDF](https://giove.isti.cnr.it/attachments/publications/ghiani2013.pdf); [VTT metadata](https://cris.vtt.fi/en/publications/evaluating-context-aware-user-interface-migration-in-multi-device/); [DOI](https://doi.org/10.1007/s12652-013-0214-7). Reviewed sections 3–4, PDF pages 12–13 (one-based) rendered.

## Method and observations

24 participants in both lab and diary phases; smartphone-to-PC and reverse webpage-session transfer, manual, suggested/confirmed, automatic; six shuffled mode orders. 91 diary entries in May–August 2012. Android context monitoring and proxy capture of browser DOM plus interaction state. Section 4.2 reports manual phone-to-PC median 2.9 s. Automatic/assisted timings include context detection; manual starts at explicit trigger, so not identical time origins. Fig. 10 median visual focus shifts (phone-to-PC: manual 4, assisted 6, auto 6; reverse: 3, 1, 1). Twelve participants encountered detection errors; 33 missed events and five unwanted events (36/38 in phone-to-PC direction); denominator of detection opportunities not established here. Exploratory Pearson correlations were unadjusted; authors applied limited Bonferroni correction to difference tests. Fig. 8 shows preferences by context: home 18 automatic, 17 assisted, 8 manual; work 6, 15, 10 respectively. Diary entries, not independent participants. Public-place bar includes one automatic entry despite more categorical prose; prefer figure counts.

## Limits

Prototype-specific sensing, different timing origins, small recruited sample, no realistic AI review task, no matched quality/ownership comparison, no fault recovery or proof of secure shared-host isolation. Visual focus changes are not a direct cognitive-cost or productivity measure. No raw data or software license verified; no PDC replication or adoption. Figure-based counts are descriptive only.
