# Research Vision

Status: draft operationalization of the existing research constitution.

## Mission

Investigate whether dedicated personal computer ownership can be replaced by secure, persistent access to distributed computing resources. The [research constitution](research_constitution.md) remains the authority for scope, budget, and human decisions.

The research concerns how people retain useful work while applications, data, and execution move among wearable interfaces, phones, nearby resources, and cloud resources. No particular algorithm, product, or execution platform has been selected.

## Working definition

For exploratory work, **dedicated-PC nonownership** means that the user does not need to own and maintain a dedicated PC or workstation to complete a specified workload. The user may still own a smartphone, wearable, storage, or other local computing device. This definition is provisional; it does not assert that all work can be completed without owned hardware.

Describe every investigated configuration in terms of:

- Devices and resources the user must own, carry, trust, or administer.
- Resources that must be available at the destination or through the network.
- Applications, data, credentials, and execution state required before work begins.
- Work that remains recoverable after disconnection, departure, or host failure.
- Compatibility, resource use, security assumptions, and operational costs.

Completing a local edit, preserving it durably, and having an external service accept an action are distinct outcomes. Research must identify which outcome a reported result measures.

## Evidence sought

The program seeks evidence about feasibility, limitations, and a defensible research contribution. A demonstration that an application can run remotely is insufficient by itself to establish general PC replacement, an economic advantage, or novelty.

The existing [acceptance criteria](acceptance_criteria.yaml) govern evaluation. Future comparisons need appropriate existing methods, equivalent task semantics, uncertainty analysis, and independent reproduction where required. Numerical thresholds and confirmatory protocols remain subject to the existing human-approval rule; this vision does not introduce new thresholds.

## Scope and boundaries

The current scope remains broad: distributed systems, state mobility, disconnected work, computation offloading, edge and cloud execution, secure execution, interfaces including AR, and AI-assisted workflows. Literature and adoption/cost evidence should be examined separately from prototype performance.

Additional spending is JPY 0. Paid APIs, paid compute provisioning, and financial commitments are outside the authorized work. Existing zero-additional-cost resources may be used only within the constitution and evaluation policy.

Research records are written in English. Hourly progress reports and daily human reviews are provided in Japanese through the existing schedules. Major changes to scope, budget, criteria, licensing, or publication remain human decisions.

## Current interpretation and sources

The following existing records motivate the working definition and questions; they do not establish the vision as a validated outcome:

- [Foundational screening and initial hypotheses](../literature/evidence/2026-12-03-foundations.md).
- [State mobility and interactive work](../literature/evidence/2026-12-03-state-and-interactivity.md).
- [Disconnected work, replicated data, and phone-assisted resources](../literature/evidence/2026-12-03-offline-state-and-phone-resources.md).

See [research questions](research_questions.md), [research strategy](research_strategy.md), and [milestones](milestones.md). The presence of these documents does not imply that a later milestone is complete.
