# P204: Durable Functions: Semantics for Stateful Serverless

- Authors: Sebastian Burckhardt, Chris Gillum, David Justo, Konstantinos Kallas, Connor McMahon, Christopher S. Meiklejohn
- Publication: Proceedings of the ACM on Programming Languages 5 (OOPSLA), article 133, October 2021
- DOI: 10.1145/3485510
- Screened: 2026-12-14
- Evidence depth: `preprint_full_text_relevant_sections_published_metadata` (conservative label for author-hosted ACM-formatted copy; publisher byte identity unverified)
- Independently reproduced: no
- Provisional include: formal semantics of durable execution and explicit orchestration identity; counterevidence against novelty of task identity and history-based continuation alone.
- [Evidence](../evidence/2026-12-14-p204-durable-orchestration-identity.md)

The paper models durable orchestration progress via atomic internal commits and deterministic record/replay. Theorems 5.3 and 6.4 establish relationships between the paper's abstract execution models, not arbitrary application equivalence across devices or external services. No PDC hardware or human study is inferred from the formal result.

## Sources

- https://doi.org/10.1145/3485510
- https://2021.splashcon.org/details/splash-2021-oopsla/37/Durable-Functions-Semantics-for-Stateful-Serverless
- https://angelhof.github.io/files/papers/durable-functions-2021-oopsla.pdf
- https://www.microsoft.com/en-us/research/publication/durable-functions-semantics-for-stateful-serverless/
