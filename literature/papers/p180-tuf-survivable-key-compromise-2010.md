# P180 — Survivable Key Compromise in Software Update Systems

- Authors: Justin Samuel, Nick Mathewson, Justin Cappos, Roger Dingledine.
- Venue: ACM CCS 2010, pp. 61–72.
- DOI: 10.1145/1866307.1866315 (DBLP proceedings metadata).
- Original paper: https://theupdateframework.github.io/papers/survivable-key-compromise-ccs2010.pdf
- Access: 2026-12-10; relevant full-text sections 3.2, 7.3–7.4, 8.1–8.2 and PDF page images 8–9. Publisher landing page not separately inspected.
- Relevance: RQ2/RQ3; authentic metadata, freshness, policy rotation and disconnected reuse of dependencies.
- Method: trust role separation, threshold signatures, expiring metadata and key-compromise analysis.
- Evaluation: qualitative security analysis and prototype integration in Seattle and PyPI/easy_install; historical PyPI release metadata approximately 1.5 MB before gzip, 460 KB after compression, compared with 446 KB of initial easy_install metadata. No general performance conclusion.
- Limits: expiry relies on time and retained trust state; unseen revocation during full disconnection is not learned from historical signatures. No task-migration benchmark or independent reproduction.
- Evidence: [provenance freshness](../evidence/2026-12-10-rq2-provenance-freshness.md).
