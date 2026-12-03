# Candidate gaps from the initial 21 screened works

Milestone ID: 1

Status: draft literature synthesis; no novelty claim or validated PDC result. This document reorganizes already recorded questions. It does not close the Research Gap milestone or alter acceptance criteria.

## Candidate 1: AI workflows and human-blocked time

Existing thin-client measurements and interaction-aware migration already distinguish workload sensitivity to latency. The current record does not establish whether modern asynchronous AI workflows improve equal-quality end-to-end task completion after human review and correction costs are included.

- Prior work: [P009: thin-client experience](../papers/p009-thin-client-experience-2006.md), [P010: Snowbird](../papers/p010-snowbird-2007.md).
- Competing explanation: any advantage may come from known interaction/compute phase separation, different output quality, or shifted human effort.
- Needed evidence: current AI-workflow measurements and comparable workloads before claiming a new mechanism.

## Candidate 2: Task data versus execution continuation

The reviewed work covers VM state mobility, borrowed-host personalization, service replication, and replicated documents. A smaller task record does not by itself demonstrate semantically equivalent continuation or safe handling of external actions.

- Prior work: [P008: ISR](../papers/p008-internet-suspend-resume-2002.md), [P018: JSON CRDT](../papers/p018-json-crdt-2017.md), [P019: Kimberley](../papers/p019-kimberley-2008.md), [P020: Slingshot](../papers/p020-slingshot-2005.md).
- Competing explanation: lower transfer volume may omit required state, defer reconstruction costs, rely on a prepositioned environment, or change the task.
- Needed evidence: execution-continuation and external-effect recovery literature, followed by explicitly scoped equivalence and cost comparisons.

## Candidate 3: Preserving work when leaving a borrowed host

Disconnected editing, reconciliation, and opportunistic computation are established. The current notes identify a remaining PDC question: which pending work remains recoverable when connectivity fails or a temporary host disappears, and what local storage, trust, and energy assumptions are required?

- Prior work: [P013: Coda](../papers/p013-coda-disconnected-1992.md), [P014: Coda experience](../papers/p014-coda-experience-1993.md), [P015: Bayou](../papers/p015-bayou-conflicts-1995.md), [P016: local-first](../papers/p016-local-first-2019.md), [P021: FemtoClouds](../papers/p021-femtoclouds-2015.md).
- Competing explanation: benefits may follow from retaining a capable local computer, available working set, trusted home server, or sufficient participation duration rather than a new technique.
- Needed evidence: custody of unsynchronized state, recovery semantics, and explicit honest-crash versus malicious-host models. No particular architecture has been selected.

## Coverage limitations and next lead

The sample is incomplete, includes abstract-only records, and lacks contemporary adoption or total-cost evidence. The 2026 Carry/Find paper is a metadata/lecture-abstract lead recorded in the [latest evidence note](../evidence/2026-12-03-offline-state-and-phone-resources.md#new-lead-outside-the-counted-set); its paper text was not inspected and it is excluded from the 21-work index. No statement here proves an open problem across the entire literature.

## Provenance

- [Foundations and initial hypotheses](../evidence/2026-12-03-foundations.md)
- [State/interactivity synthesis](../evidence/2026-12-03-state-and-interactivity.md)
- [Disconnected work and phone-resource synthesis](../evidence/2026-12-03-offline-state-and-phone-resources.md)
