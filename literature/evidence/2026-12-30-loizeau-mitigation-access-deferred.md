# RQ1 — GUI interference mitigation: deferred method extraction

Date: 2026-12-30 JST. Milestone ID: 1 (open). Starting revision: 417ac925ddedf615dcd3c135f18db4841cc99790. Additional spending JPY 0.

## Search and screening

Targeted follow-up to [P335](2026-12-30-p335-interaction-inhibition.md). Queries: `GUI Behaviors Minimize Interaction Interferences`; `"GUI Behaviors to Minimize Pointing-based Interaction Interferences" Loizeau pdf HAL author`; `"10.1145/3660338" pdf Loizeau`; `Loizeau Malacria Nancel pop-up interferences study results delay Inria`; `"GUI Behaviors" "interferences" "participants" Loizeau`; `"popups_hal.pdf" Loizeau`; title searches for alternate PDF and ResearchGate. Known-item follow-up, not an exhaustive systematic search. Pinned index: 335 distinct registered records, 262 populated DOI strings (262 distinct case-insensitive), 262 full_text_relevant_sections and 73 preprint_full_text_relevant_sections_published_metadata. No title/DOI/Loizeau author match in the index. However, under the recent inclusion practice requiring relevant method/result text, defer this candidate; no new paper ID, no index change, no alternate version counted.

## Source identity and access

Alice Loizeau, Sylvain Malacria, Mathieu Nancel. GUI Behaviors to Minimize Pointing-Based Interaction Interferences. ACM Transactions on Computer-Human Interaction 31(3), article 34 (2024), DOI 10.1145/3660338.
- Author bibliography and abstract: https://mathieu.nancel.net/
- Coauthor publication list: https://www.malacria.com/publications.html
- Institutional project activity report, section 8.4.1: https://radar.inria.fr/report/2024/loki/index.html
- DOI/volume/article corroboration: https://dblp1.uni-trier.de/rec/journals/tochi/LoizeauMN24.html
- Author manuscript link https://inria.hal.science/hal-04460441/file/popups_hal.pdf returned Access Denied (Anubis). https://hal.science/hal-04460441/document and https://dl.acm.org/doi/10.1145/3660338 were inaccessible through the web reader. Alternate searches returned metadata/abstract, not usable full method. No PDF obtained or inspected.

The authors report a controlled study of default GUI behaviors aimed at reducing accidental selections caused by late state changes. Their abstract reports fewer pop-up-type interferences and lower frustration. Sample size, trial design, actual rules/parameters, completion-time penalty, false rejection rate, effect sizes and uncertainty are unknown from accessible material. Do not infer a performance gain or a safe delay threshold. The institutional summary repeats the author claim rather than independently replicating it.

## Provisional diagnostic implication

This is a competing non-AI explanation for H1 benefits: existing interface mitigation may reduce repair cost independently of network latency or AI delegation. A future fair comparison can distinguish true interference prevention from rejection of intended operations. For a fixed number N of intended actions, define diagnostic expected additional serial overhead per action for each policy m as C_m = p_m * r_m + q_m * s_m + d_m, where p_m is the probability of a wrong committed action, r_m its conditional mean detection/repair time, q_m the probability of an intended action rejected without a wrong commit, s_m its conditional retry cost, and d_m direct incremental non-overlapping waiting/confirmation time per action. Categories must be mutually exclusive; overlapping delays cannot simply be added, and irreversible harms require separate correctness treatment. In this simplified accounting, a mitigation is beneficial for time only when its reduction in wrong-action repair overhead exceeds added retry and waiting overhead. No parameters estimated, no numerical threshold, no new acceptance criterion or comparator adopted. Equal-quality end-to-end tasks and the existing H1 disconfirmation conditions remain required. The paper's actual time trade-off is unresolved. Not a scientific result or novelty claim.

Next: pursue the author's 2025 thesis or another accessible primary study with measured false rejection and task-time costs; if the same study appears in the thesis, treat it as supporting evidence, not a second independent study.
