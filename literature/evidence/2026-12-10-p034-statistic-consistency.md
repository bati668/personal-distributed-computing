# P034 statistical consistency audit — 2026-12-10 JST

Milestone ID: 1 (open). Starting revision: `c4ded90674b54e7c6ba3467654dd0f6ab902e841`. Targeted verification of an already indexed work, not a new registration or a PDC experiment.

## Selection and sources

The [original P034 extraction](2026-12-03-endpoints-and-xr.md) flagged a possible inconsistency in the perceived-productivity ANOVA. The [human-work card audit](2026-12-05-card-audit-human-work.md) retained the paper for its bounded relevance. This iteration quantifies that unresolved warning instead of repeating the descriptive review.

Queries (2026-12-10 JST): "Biener quantifying effects working VR one week Table 2 productivity F 1.01 0.46 correction dataset"; '"Quantifying the Effects of Working in VR for One Week" correction erratum'; 'site:gitlab.com/mixedrealitylab/quantifying-the-effects-of-working-in-vr-for-one-week "Productivity.csv"'. Targeted lookup, not exhaustive. Inclusion: original publication, author/institutional copy and accompanying data; no new paper identity.

Biener et al., IEEE TVCG 28(11), 3810–3820 (2022), DOI [10.1109/TVCG.2022.3203103](https://doi.org/10.1109/TVCG.2022.3203103). [Published PDF](https://pokristensson.com/pubs/BienerEtAlTVCGISMAR2022.pdf), sections 3.1 and 4, Table 2 on printed p. 3815 visually inspected; [Microsoft-hosted copy](https://www.microsoft.com/en-us/research/wp-content/uploads/2022/09/Quantiffing-te-effect-of-working-for-one-week.pdf#page=7) corroborates the table transcription. The study is a counterbalanced within-participant comparison of two five-day working weeks, 16 completers, self-selected work, Quest 2 and physical keyboard/touchpad; two early VR withdrawals. The authors report aligned rank transform (ART) before ANOVA for subjective outcomes, and morning/afternoon aggregation. Perceived productivity is a self-rating, not measured equivalent task output.

## Arithmetic audit, not data reanalysis

Table 2 prints the perceived-productivity Environment main effect as df=(1,15), F=1.01, p=.01, partial eta squared=.46. For a conventional F test with these degrees of freedom, p=Pr(F(1,15)>=1.01)=.3308405350. The usual ANOVA identity eta_p^2=(F*df1)/(F*df1+df2) gives .0630855715, not .46. Conversely .46 implies F approximately 12.7778 and p approximately .0027661 if that same identity applies. Do not substitute any calculated value for a corrected author result: the table does not identify which cell or analysis is wrong. Even allowing for rounding, the printed F and p do not agree. The effect-size check is conditional on the reported statistic being the conventional partial eta squared for the same ANOVA effect.

For comparison, the same outcome's Environment*Time row (df 1,15; F 6.96) gives p=.0186258981 and eta_p^2=.3169398907, compatible with printed .02 and .32. This is a local arithmetic control, not proof the original analysis was correctly performed.

Reproducible arithmetic: in existing local Python with scipy.stats.f, call f.sf(1.01,1,15), 1.01/(1.01+15), f.sf(6.96,1,15), 6.96/(6.96+15), then f.sf(15*.46/(1-.46),1,15). No third-party candidate code was executed or installed. These calculations use only printed summary numbers.

Descriptive means (physical 4.89, VR 4.11 on seven-point scale) may be quoted with the measurement and sample limitations; do not reuse the disputed main-effect p or eta for meta-analysis, sample-size planning or PDC success claims. The finding of inconsistency was already flagged in the December 3 record; the new evidence is the numerical cross-check and control row, not a novel scientific discovery.

## Data and limitations

[Accompanying GitLab project](https://gitlab.com/mixedrealitylab/quantifying-the-effects-of-working-in-vr-for-one-week) lists Productivity.csv and a variable dictionary in search-indexed output. Direct raw and blob requests for that CSV were inaccessible through web retrieval. No raw data acquired or analyzed. No matching correction located in the limited search; absence of a correction is not established. To resolve the ambiguity, obtain the permitted data and analysis details, preserve provenance and reproduce the ART repeated-measures model, including aggregation, missingness and post-hoc choices. Confirm data/code license and execution permissions before adoption. A participant-level paired descriptive analysis is not necessarily an exact reproduction of ART ANOVA.

Retain P034 as relevant literature; flag this one inferential result as unresolved. No index changes. No hypothesis status, criterion, comparison protocol or baseline change. No PDC experiment or independent reproduction. Additional spending JPY 0.
