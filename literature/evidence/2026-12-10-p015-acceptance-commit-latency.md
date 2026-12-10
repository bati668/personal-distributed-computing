# P015 — acceptance latency versus authoritative commitment — 2026-12-10 JST

Milestone ID: 1 (open). Starting revision: 5c3c492a8f5ff0336a906a6601befff4367fe0e8. Targeted methodological re-audit, not an exhaustive search, new paper, experiment or independent reproduction.

Queries on 2026-12-10: '"Managing Update Conflicts in Bayou" tentative committed performance bibliography Terry 1995 pdf'; '"Managing Update Conflicts in Bayou" commit notification tentative writes evaluation throughput'. Include the existing primary paper and inspect previously unextracted Table 3 and sections 2, 3, 7–9; exclude secondary commentary and duplicate copies. Existing P015 card, 2026-12-03 offline/phone review, 2026-12-06 offline reconciliation recheck, P161 dynamic membership, and 2026-12-05 offline rights evidence were checked. The earlier recheck already extracts Tables 1–2; this note does not count those again.

Sources: Terry et al., SOSP 1995, [DOI](https://doi.org/10.1145/224056.224070), alias 10.1145/224057.224070 as indexed; [Berkeley author preprint](https://people.eecs.berkeley.edu/~brewer/cs262b/update-conflicts.pdf), [MIT mirror](https://css.csail.mit.edu/6.824/2014/papers/bayou-conflicts.pdf). Relevant text and preprint page images 2, 8, 9, 10 (one-based) inspected. DOI resolver unavailable; UW mirror required login. No publisher-version comparison, raw data, original code, license or build verified.

## Incremental extraction: Table 3 and security boundary

Table 3 reports mean client operation times (ms; SD in parentheses) over 500 executions of each operation pooled across five configurations of a 1,550-entry bibliography:
- Sun SPARC/20, client and server co-located: no-conflict Write 159 (32), conflict Write 207 (37).
- Gateway Liberty laptop, client and server co-located: 212 (29), 372 (17).
- Sun server / Gateway client: 177 (22), 223 (40).

Derived differences between published means are 48, 160 and 46 ms, respectively; not causal estimates of the penalty for general conflicts. The benchmark deliberately presents colliding bibliography keys; it changes the presented key after sets of five operations. RPC, query, session guarantees and two file-system synchronization operations are included in write timing. The merge branch performs an additional database query. The repeated operations are not 500 independent users, failures, or network partitions. Raw observations, pairing, dependence, and time to authoritative commitment are unavailable, so no new confidence interval or commit-success rate is estimated.

Sections 2–3 distinguish accepting a write at one server from propagating it; a provisional meeting reservation may change, and a provisional citation key can be reassigned. Section 7 keeps committed and full query views separately, and reconstructs a replica from a stable checkpoint and write log after a crash. This assumes survival of that stable storage, not disappearance of the only host. Section 8 checks access at acceptance and at primary commit; a revocation known at the primary can prevent a later commit even if a disconnected replica accepted the write. Nonprimary anti-entropy relies on authorized peers checking permissions. Authority is collection-granular; this does not establish hostile borrowed-host isolation or immediately effective offline revocation.

## PDC interpretation (provisional; no criterion change)

For a later authority-bearing workload, record one stable task ID and intended outcome per request before execution. Distinguish tentative local acknowledgment, recoverable copy at the declared failure boundary, authoritative disposition (accepted/rejected/pending/unknown), and correctness of the actual final outcome. A committed merge may still not fulfill the user's intended result. Keep the denominator of all originally requested tasks; do not count repeated submissions as new tasks or a pending local acknowledgment as authoritative success. Measure acceptance and observed final-disposition latency separately, retain unresolved outcomes at the observation deadline, and disclose any user correction effort from provisional outputs. A purely local document workload should not be forced to invent an external authority. These observations refine existing H2/H3 evaluation proposals rather than establish a new gap or adopt a baseline. Bayou already supplies two-view semantics, conflict reconciliation, and commit-time permission checking; novelty cannot rest on those alone.

No new experimental, formal or independent validation evidence. H1–H3 remain proposed. No new distinct paper; index unchanged.
