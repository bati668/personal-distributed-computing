# Literature review

Milestone ID: 1 — open.

The repository contains **102 screened distinct works** (see the dated evidence records and canonical paper index). The target remains 100 verified relevant papers. Screening counts, relevant full-text inspection, and independent reproduction are different measures; moving records into this structure does not change their evidence status.

| Location | Purpose |
|---|---|
| [papers/](papers/README.md) | One bibliographic card per distinct work, stable IDs, source links, evidence depth, and a [machine-readable index](papers/index.json) |
| [evidence/](evidence/README.md) | Dated search, extraction, method, limitation, and reasoning records |
| [research_gaps/](research_gaps/README.md) | Explicitly provisional gaps and competing explanations derived from evidence |

Search domains include distributed OS, utility computing, computation offloading, cloudlets, edge XR, spatial productivity, secure execution, state migration, and AI orchestration. Include primary research or official technical reports with verifiable bibliographic identity; distinguish design essays and preprints from empirical studies.

For each review, record the search date and query, inclusion rationale, canonical title and DOI/aliases where known, method and result extraction, access limits, relevance, and verification status. Deduplicate publication versions of the same work. Do not invent missing metadata or count a metadata-only lead as an inspected paper.

The three original top-level dated paths are retained as link pages. New review evidence belongs in `evidence/`; individual paper identity and review scope belong in `papers/`. Hypothesis status belongs in [hypotheses](../hypotheses/README.md), not in a literature count.
