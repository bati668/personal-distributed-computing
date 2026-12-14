# P204 — Durable orchestration identity as counterevidence to PDC novelty

Date: 2026-12-14 JST. Milestone ID: 1 (open). Starting revision: `c15e9f2e828c6a82640b0398cef45bb6538c7e7a`. Evidence class: targeted literature screening and relevant source sections, not a systematic census, experiment, proof reproduction, or approved comparator.

## Search and selection

Public search strings:
- durable functions semantics stateful serverless workflows orchestration instance id deterministic replay paper Microsoft research task identity
- workflow provenance task identity retry attempt logical task execution identifier W3C PROV workflow distributed systems
- Durable Functions Semantics for Stateful Serverless 2021 DOI 133 Burckhardt

Include peer-reviewed primary work with explicit continuation semantics and identity. Deduplicate against 203 indexed titles and DOI values; P027 Netherite is a different publication on its execution engine, not this OOPSLA semantics paper. P025/P026/P027 already cover durable execution and retries; this is additional model-specific evidence, not a new general gap. Microsoft's documentation, duplicate PDF copies and alternate search hits are not added as papers. Full historical query denominator unavailable.

## Entry 1 — P204

Identity: DOI 10.1145/3485510, confirmed from the author-hosted ACM-formatted PDF and official SPLASH conference metadata. [PDF](https://angelhof.github.io/files/papers/durable-functions-2021-oopsla.pdf), [conference](https://2021.splashcon.org/details/splash-2021-oopsla/37/Durable-Functions-Semantics-for-Stateful-Serverless), [Microsoft Research](https://www.microsoft.com/en-us/research/publication/durable-functions-semantics-for-stateful-serverless/). DOI resolver was inaccessible; no assertion of byte identity with publisher version. Read relevant sections 3.2.3–3.2.4, 5.3 and 6–6.3; visual checks of printed pages 1, 9, 21 and 23. Conservatively use manuscript/metadata depth.

Method and assumptions (formal, not a device experiment): the authors model an idealized lambda-calculus application, volatile workers and communication, and strongly consistent internal storage that accepts a work-item commit once. Theorem 5.3 is a weak simulation from compute/storage execution to the specification after hiding commit messages. Theorem 6.4 is a bisimulation between intermediate-state storage and event-history storage; deterministic replay is central (Lemma 6.5). Section 3.2.4 exposes a caller-supplied orchestration instance identity, duplicate filtering conditional on configuration (footnote 4), and result/status retrieval. Section 3.2.3 describes restarting with carried-forward input to avoid indefinitely growing history. No PDC device count, empirical effect size, user study, or migration timing is extracted from these formal results. Proofs were read selectively, not independently checked.

Supplementary official documentation (not indexed separately): https://learn.microsoft.com/en-us/azure/durable-task/common/durable-task-orchestrations — orchestration identity is scoped to a task hub; history replay requires deterministic orchestration code. The external-business-data section distinguishes old recorded observations from current authoritative state and discusses activity retry risks. This documentation describes product behavior, not experimental evidence for PDC.

## Implication and competing explanation

The previous [P203 task-identity limitation](../research_gaps/2026-12-14-session-versus-task-identity.md) is partly addressed by existing workflow engines when a human task maps to a known orchestration and the client can retrieve its identity. Durable continuation can already be expressed without serializing a whole VM for deterministic orchestration code. Therefore explicit task identity plus recorded history is not, by itself, a defensible PDC novelty claim. A conventional workflow with a retained handle, equivalent authority, and quality-checked outputs might match a PDC candidate. This extends the [durable execution review](2026-12-03-durable-execution.md) without replacing it.

Illustrative boundary, not executed: a document approval workflow may restore exactly the same recorded approval state after host failure, even when the document was subsequently edited outside the workflow. If the task requires approval of the latest version, a stable workflow identity and replay alone cannot establish that the current document is approved. If the requirement is approval of a specified immutable version, the old approval may remain correct. An existing version-bound authorization and authoritative conditional update could address the former case; no new mechanism is claimed. This complements the existing naming/incarnation and external-effect records rather than establishing a separate gap. Future approved comparison could give the same version binding, history retention, permissions and endpoint contracts to all comparators, then distinguish restored workflow state from quality-checked task continuation. No criteria, protocol, comparator, license or architecture selected.

Limits: model equivalence does not establish general application migration, WAN-disconnected operation, end-to-end latency improvement, human intent equivalence, or external effects outside the modeled atomic boundary. H1–H3 remain unvalidated. No experiment or proof tool executed. No spending.
