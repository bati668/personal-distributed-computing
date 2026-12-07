# P154 — To the Best of Knowledge and Belief: On Eventually Consistent Access Control

Florian Jacob and Hannes Hartenstein. ACM CODASPY 2025, pp. 107–118. DOI: 10.1145/3714393.3726520. [Institutional record](https://publikationen.bibliothek.kit.edu/1000182337); [published PDF](https://publikationen.bibliothek.kit.edu/1000182337/161057123). The 2024 technical report is the same work, not a separate entry. Published PDF relevant sections inspected 2026-12-08; title and section 4.2 page images checked.

**Method:** theoretical model of eventually consistent access control (ECAC), motivated by Matrix, with causal authorization for recording events and topological authorization for applying their effects. Later knowledge of concurrent revocation may change derived application state. Section 5.2 uses three illustrative entities (one potentially Byzantine) and network partition, equivocation, and backdating scenarios. This is theoretical analysis and an abstract algorithm, not a measured device benchmark. Table 2 compares asymptotic properties under the authors' model, not empirical latency measurements.

**Limits:** eventual convergence of event replicas does not establish immediate global revocation, irreversible external-effect safety, or recoverability after the only holder disappears. A device still requires relevant events and local resources. Article CC BY 4.0; implementation license and feasibility not checked. No PDC reproduction.

**Relevance:** RQ3; distinguish durable event history, revocable derived state and external acceptance. [Evidence](../evidence/2026-12-08-rq3-ecac-local-first.md).
