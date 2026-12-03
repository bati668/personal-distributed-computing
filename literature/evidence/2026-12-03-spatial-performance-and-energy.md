# Spatial productivity comparisons and thin-client energy — 2026-12-03

Milestone ID: 1. Starting commit: `35384af891e2e7edde354ca0e6fb775e32f1962f`. Literature screening, not PDC experiments.

## Search and selection

Search date: 2026-12-03. Queries:
- AR virtual monitors physical monitors productivity controlled experiment mixed reality office work virtual displays study
- mixed reality mobile office workspace passenger productivity virtual monitors study airplane train augmented reality
- cloud desktop total cost ownership thin client empirical study energy cost virtual desktop infrastructure academic
- Pavanatto 2021 Do we still need physical monitors DOI participant results
- Designing Mobile MR Workspaces Effects of Reality Degree Spatial Configuration DOI 19 passengers ACM
- Power Efficiency of Thin Clients Vereecken Deboosere DOI energy results

Included distinct peer-reviewed works with verified bibliographic identity and relevant methods/results accessible in original or author manuscript. Compared with all 35 indexed works by normalized DOI, title and existing topic; 2023 virtual-monitor study has a distinct sample, hardware and comparison from 2021. Abstract-only leads for Medeiros (2022, 10.1109/TVCG.2022.3203002) and Liu (2025, 10.1109/TVCG.2025.3590002) deferred to deeper inspection, not counted. NREL report 72677 full-text retrieval failed; not counted. No exhaustive database review or modern price survey attempted.

## 1. P036 — Do we still need physical monitors? An evaluation of the usability of AR virtual monitors for productivity work

Leonardo Pavanatto, Chris North, Doug A. Bowman, Carmen Badea, Richard Stoakley. IEEE VR 2021, pp. 759–767. DOI: [10.1109/VR50410.2021.00103](https://doi.org/10.1109/VR50410.2021.00103). Evidence depth: `preprint_full_text_relevant_sections_published_metadata`.

Author manuscript sections 3–5 and Fig. 3 inspected; final IEEE text not inspected. Counterbalanced within-person comparison (18 participants, 90-minute laboratory sessions) using HoloLens 2: physical, hybrid and virtual monitor setups; Windows/Office cross-document work. Mean task time 551.94 s physical and 640.40 s virtual (reported pairwise p=.019), about 16.0% longer relative to physical. Accuracy approximately 83% across conditions; no significant condition difference reported (not equivalence). Order effects were substantial. The printed ANOVA degrees of freedom appear inconsistent with the reported p values; no correction inferred. Participants mostly students, fixed window arrangements and older hardware. All conditions use a computer; this tests display substitution, not PC ownership or remote execution.

Sources: [1](https://leonardopavanatto.com/wp-content/uploads/2023/06/VR21__Do_we_still_need_physical_monitors__An_evaluation_of_the_usability_of_AR_virtual_monitors_for_productivity_work___Paper.pdf), [2](https://dblp.org/rec/conf/vr/Soares0BBS21.html), [3](https://wordpress.cs.vt.edu/3digroup/2020/12/02/ar-virtual-monitors/).

## 2. P037 — Virtual monitors vs. physical monitors: an empirical comparison for productivity work

Leonardo Pavanatto, Shakiba Davari, Carmen Badea, Richard Stoakley, Doug A. Bowman. Frontiers in Virtual Reality 4:1215820. DOI: [10.3389/frvir.2023.1215820](https://doi.org/10.3389/frvir.2023.1215820). Evidence depth: `full_text_relevant_sections`.

Published methods/results sections 3–5 inspected. Distinct follow-up study (not another version of P036): 27 participants; counterbalanced within-person comparison, same Windows laptop host and three 1920×1080 screens in workstation and virtual conditions, versus one laptop display with three switchable desktops. Means: workstation 614.37 s, virtual 674.52 s, laptop 703.19 s. The overall pairwise result reported significant was laptop vs workstation (p=.042); the approximately 4.1% descriptive reduction in time for virtual vs laptop is not a demonstrated significant overall improvement. Accuracy approximately 82%, no significant condition difference. Comfort for continuing another hour rated 1.96/5 virtual vs 3.14/5 laptop. Proprietary VR prototype, no full specs, short sessions, largely students, fixed windows; not optical AR or remote compute. Printed ANOVA degrees of freedom look inconsistent with reported p values, not independently resolved.

Sources: [1](https://www.frontiersin.org/journals/virtual-reality/articles/10.3389/frvir.2023.1215820/full).

## 3. P038 — Designing Mobile MR Workspaces: Effects of Reality Degree and Spatial Configuration During Passenger Productivity in HMDs

Jingyi Li, Luca Woik, Andreas Butz. Proceedings of the ACM on Human-Computer Interaction 6(MHCI), Article 181. DOI: [10.1145/3546716](https://doi.org/10.1145/3546716). Evidence depth: `full_text_relevant_sections`.

ACM article copy, abstract, methods and section 5/Fig. 4 inspected. N=19 rear-seat passengers in a parked car, physical keyboard; mounted tablet, simulated augmented focus bubble and virtual office, with configurable spatial arrangement. Virtual office text entry rate lower than both tablet and focus bubble (Bonferroni-adjusted p<.001 for each as reported). Both HMD arrangements increased overall perceived workload compared with tablet and reduced surrounding awareness. Repositioning reduced downward head movements. No significant error-rate differences reported. Parked vehicle and typing task only, not moving transit or general knowledge work; no measurement of cloud execution or total ownership cost.

Sources: [1](https://www.medien.ifi.lmu.de/pubdb/publications/pub/li2022mobilehci/li2022mobilehci.pdf), [2](https://www.medien.ifi.lmu.de/forschung/publikationen/detail?pub=li2022mobilehci).

## 4. P039 — Power efficiency of thin clients

Willem Vereecken, Lien Deboosere, Pieter Simoens, Brecht Vermeulen, Didier Colle, Chris Develder, Mario Pickavet, Bart Dhoedt, Piet Demeester. European Transactions on Telecommunications 21(6), 479–490. DOI: [10.1002/ett.1431](https://doi.org/10.1002/ett.1431). Evidence depth: `preprint_full_text_relevant_sections_published_metadata`.

University repository metadata and author manuscript (starts at PDF page 4; first three pages are a separate article, not counted), sections 3–6 and Fig. 3 inspected. End-to-end operational power model includes terminal, servers, network and cooling. Example office scenario uses 20% desktop CPU load and 20 users per server. Authors report up to two-thirds desktop power savings in selected cases, but approximately similar efficiency to laptops with then-current equipment. With servers remaining active, model break-even against desktops occurs around 60–70% inactive users in their selected cases; low-power server/network states improve the balance. Analytical scenarios using period-specific measured inputs, not modern end-to-end field trials; excludes full lifecycle and financial total cost. Manuscript placeholder DOI differs from final metadata; use verified institutional DOI.

Sources: [1](https://biblio.ugent.be/publication/1140934), [2](https://backoffice.biblio.ugent.be/download/1140934/1140947).


## Interpretation

The 2021 and 2023 monitor studies must not be pooled as if equipment and comparison conditions were identical. The 2023 numerical rank does not demonstrate superiority over laptop, nor equivalence to workstation. The parked-car study further separates display availability from input workload and surrounding awareness. Energy accounting must include all tiers, idle allocation and completed useful work. These sources motivate bounded measurement questions, not a general PC replacement result. See [gap assessment](../research_gaps/2026-12-03-spatial-performance-and-energy-gaps.md). No independently reproduced results; no hypothesis promotion.
