# P355 — Nix: A Safe and Policy-Free System for Software Deployment

- Authors: Eelco Dolstra, Merijn de Jonge, Eelco Visser
- Venue: LISA 2004, USENIX, pp. 79–92
- DOI: not verified; proceedings record and author bibliography checked
- Evidence depth: published HTML relevant sections
- Research relevance: RQ2; runtime dependency closure and retained dependencies; mutable state is outside the example's deployment closure.
- Author-reported experience: approximately 180 Unix packages converted, Linux prebuilt packages, service deployment; not a controlled migration benchmark.
- Limitations: dependencies outside the store, running kernel, mutable application state; no PDC reproduction or quantitative effect claim.
- [Primary source](https://www.usenix.org/legacy/publications/library/proceedings/lisa04/tech/full_papers/dolstra/dolstra_html/index.html)
- [Detailed evidence](../evidence/2027-01-01-p355-nix-store-vs-task-closure.md)
