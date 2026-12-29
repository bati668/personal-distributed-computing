# P071 — source-version and migration-scope audit

Date: 2026-12-30 JST. Milestone ID: 1 (open). Starting revision: `92117e7911475df0518136864e1d4068f663f0c1`. Additional spending: JPY 0. Evidence class: targeted prior-work/source audit, not a reproduction.

## Search and inclusion

Queries: "PDC H-Container heterogeneous ISA migration"; "10.1145/3524452" "Article 5" pdf H-Container; direct publisher PDF request. Known-item retrieval, not a systematic search denominator. P071 is already indexed; its VEE 2020 predecessor is already excluded from a separate count. See [existing P071](../papers/p071-h-container-2022.md) and [December 4 review, entry 2](2026-12-04-heterogeneous-isa-migration.md). Retain prior evidence, no new paper or depth promotion.

## Source identity and access

Xing et al., ACM TOCS 39(1–4), article 5, 2022, DOI [10.1145/3524452](https://doi.org/10.1145/3524452). [Edinburgh record](https://www.research.ed.ac.uk/en/publications/h-container-enabling-heterogeneous-isa-container-migration-in-edg/) identifies a peer-reviewed article. [Manchester record](https://research.manchester.ac.uk/en/publications/h-container-enabling-heterogeneous-isa-container-migration-in-edg/) provides another [institutional manuscript copy](https://pure.manchester.ac.uk/ws/files/223597078/main.pdf). The latter's cover explicitly identifies an accepted author manuscript; the inner paper retains placeholder publication details. PDF cover and manuscript pp. 9 and 11 visually inspected. Publisher PDF https://dl.acm.org/doi/pdf/10.1145/3524452 was inaccessible through web retrieval. No publisher-version equivalence established; retain `preprint_full_text_relevant_sections_published_metadata`. Edinburgh lists the manuscript as all rights reserved; no redistribution or code adoption.

## Incremental method boundary (manuscript pp. 9, 11; section 5 and Fig. 9)

- The architecture targets relocation of server applications across edge nodes; movement between end-user devices and edge/cloud is explicitly deferred.
- Preparation compiles suitable target binaries from intermediate code in the edge repository before relocation. At migration, threads must reach permitted suspension points; then checkpoint data are transformed, moved and restored. State conversion may take place on either host.
- The old record already notes a Redis workload (185/350/638 MB) across AMD EPYC and Cavium ThunderX1, and that 10–100 ms refers to additional migration overhead, not total downtime. This run did not remeasure or re-extract Fig. 26 or the benchmark data.

PDC inference (not a new scientific finding): a planned horizontal move with cooperative suspension is not equivalent to recovering a task after abrupt departure of a borrowed machine or executing it on a phone. For H2/H3, account for destination preparation, time to a recoverable checkpoint, and the availability of that checkpoint after source loss. A successful planned transfer does not demonstrate those outcomes; this is a scope boundary, not evidence that H-Container necessarily fails on all such workloads. No new comparator, test condition, threshold or hypothesis revision is adopted.

## Other known-item screening

P061 was also checked using its exact title and DOI 10.1126/science.adh2586 plus PDF queries. The Science landing page redirected to a cookie requirement; PubMed https://pubmed.ncbi.nlm.nih.gov/37440646/ confirms publication identity. A third-party issue-format PDF was accessible and its second page inspected, but an issue-format copy was already considered in the [December 13 audit](2026-12-13-p061-estimand-and-artifact-audit.md); no new source-quality promotion or separate count. Search queries for P155 and P176 using their exact titles and DOI suffixes plus PDF did not yield a usable published-source match in the returned results. No exhaustive search or semantic duplicate audit claimed.

No PDC experiment, independent reproduction, formal verification or new scientific claim.