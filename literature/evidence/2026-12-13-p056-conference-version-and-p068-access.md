# M1 source-version remediation — P056 and P068

Date: 2026-12-13 JST. Milestone ID: 1 (open). Starting revision: `5904f3518132ca8958530e71f172c7aa11879e06`. Additional spending: JPY 0. Documentary review, not a reproduction.

## Selection and search

Following the [first-100 audit](2026-12-13-m1-first-100-traceability-audit.md), target two central comparator works with manuscript-only index labels: bounded rights (RQ3) and process checkpointing (RQ2). Exact search strings: "DMTCP Transparent Checkpointing for Cluster Computations and the Desktop 5161063 MIT dspace published version PDF"; "Extending Eventually Consistent Cloud Databases for Enforcing Numeric Invariants SRDS 2015 31 36 Balegas published pdf". Access date 2026-12-13 JST. No new distinct work.

## P056 — conference-length copy

Balegas et al., SRDS 2015, pp.31–36, DOI [10.1109/SRDS.2015.32](https://doi.org/10.1109/SRDS.2015.32). [Institutional metadata](https://novaresearch.unl.pt/en/publications/extending-eventually-consistent-cloud-databases-for-enforcing-num/) matches seven authors and six pages. Newly accessed [author-hosted conference-length PDF](https://asc.di.fct.unl.pt/~nmp/pubs/srds-2015.pdf), Sections II–V; visually checked PDF pages 4–5 (1-based). It explicitly cites the longer eight-author report as ref.4. IEEE DOI retrieval failed; publisher byte identity is unverified. This improves access depth but does not justify silently relabeling the index as publisher-version verified. Prior [card](../papers/p056-bounded-counter-2015.md) retained.

Section V: Riak, three EC2 regions, six m1.large instances per region, 120-second runs, 20% increments/80% decrements and 100 ms client think time. Table I, median (max) milliseconds as printed:

| Region | Weak | Strong | BC |
|---|---:|---:|---:|
| US-East | 2 (7) | 172 (180) | 4 (9) |
| US-West | 2 (7) | 169 (187) | 8 (13) |
| Europe | 2 (8) | 5 (9) | 5 (11) |

**Unresolved internal inconsistency:** Section V-A locates Strong at US-East, but Table I gives Europe the low Strong latency. Do not infer region-specific speedups or silently swap labels without raw data/author clarification. Figure 6 shows violations only in Weak in the reported depletion experiment; BC without batching has lower throughput than Weak in Figure 4. Batching also could improve other implementations. Section IV assumes retained intra-DC data and conditional writes; isolated replicas cannot transfer rights across the partition. Responses follow persistent batch writes. No adversarial-host result, arbitrary external-effect guarantee or mobile benchmark. These are source-reported observations, not PDC measurements.

For H3, a useful future comparison must keep persistence, allocation exhaustion and correctness equivalent and avoid conflating batching with coordination avoidance. This is a measurement caution, not a baseline or criterion change.

## P068 — final copy retrieval blocked

Ansel et al., IPDPS 2009, DOI [10.1109/IPDPS.2009.5161063](https://doi.org/10.1109/IPDPS.2009.5161063). [MIT record](https://dspace.mit.edu/entities/publication/4139cf19-6475-4d72-be17-2fef3984a682) labels its file the final published version, MD5 e485c84cebabb6ba8230fa1c80586783 (metadata only, not locally verified). Both the linked bitstream download and attempted legacy URL failed. No new method extraction; retain [P068 card](../papers/p068-dmtcp-2009.md), including foreground vs background checkpoint distinction. No source-depth upgrade.

## Status

202 screened distinct works, 162 distinct populated DOI strings; 100 provisional includes from prior audit. No new papers, no certified relevance count or index label changes. One newly inspected conference-length copy; one unavailable final copy. H1–H3 remain unvalidated. No experiment, proof, independent reproduction, holdout access, protected-path change, or major claim.
