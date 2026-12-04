# Existing-stack sufficiency and OS necessity — provisional evidence extension

2026-12-05 JST. Starting revision: `76cad601db0d25abd33c5ea40b46b1682ac259ff`. Milestone 1; preparatory synthesis, not a novelty result, baseline adoption or protocol change. Extends the [14-card matrix](2026-12-05-h1-h3-evidence-matrix-draft.md) with 12 distinct registered cards (26 total across these two purposive subsets). Card evidence depth is inherited from the index. P007/P020 primary HTML was additionally reinspected [here](../evidence/2026-12-05-plan9-slingshot-reinspection.md).

| Card | Comparison function already demonstrated or described | Boundary relevant to PDC |
|---|---|---|
| [P007 Plan 9](../papers/p007-plan9-1995.md) | Personalized namespace over shared services | Resource naming is not durable arbitrary task continuation; native stack assumptions |
| [P008 ISR](../papers/p008-internet-suspend-resume-2002.md) | Portable VM and distributed filesystem state | Historical proof of concept, trust and cross-ISA unresolved |
| [P019 Kimberley](../papers/p019-kimberley-2008.md) | Transient customization with base VM and residue | Prepositioning cost and trusted host assumptions |
| [P020 Slingshot](../papers/p020-slingshot-2005.md) | Replication, checkpoint, replay, primary-server recovery | Determinism, reliable primary, security, foreground interference |
| [P021 FemtoClouds](../papers/p021-femtoclouds-2015.md) | Opportunistic nearby compute scheduling | Departure before result return, energy and incentives |
| [P052 Flux](../papers/p052-flux-android-migration-2015.md) | Android migration with device-service reconstruction | 16/18 selected apps; average 7.88s for successful migrations; Android 4.4.2 and compatibility constraints |
| [P053 offline capability authority](../papers/p053-offline-capability-authority-2026.md) | Offline verification and bounded delegated authority | Revocation/availability tradeoff; no end-to-end task recovery |
| [P054 Macaroons](../papers/p054-macaroons-2014.md) | Restricted delegation | Discharge and revocation may require online authority |
| [P069 LegoOS](../papers/p069-legoos-2018.md) | Hardware resource disaggregation via splitkernel | Emulated components on 40 Gbps InfiniBand, not mobile WAN |
| [P083 VDBench](../papers/p083-vdbench-2010.md) | Thin-client performance benchmarking | Server trace proxy omits client rendering/input; no human-task equivalence |
| [P087 speculative remote display](../papers/p087-speculative-remote-display-2008.md) | Non-generative prediction masks latency | 13 students, document completion not required |
| [P101 device substitution](../papers/p101-mobile-device-substitution-2018.md) | Observed association of PC ownership with usage | Single-month observational panel, no causal ownership replacement evidence |

## Architectural comparison families, not selected baselines

- Existing desktop/cloud access plus conventional asynchronous jobs: a null explanation for H1; use the same quality requirement and track blocked time, review and completion.
- Existing application-level checkpoints, replication and remote storage: a null explanation for H2; include preparation and replay, dependencies, permissions, and actual recovery. A portable namespace alone is not an execution checkpoint.
- Existing local-first storage, offline authorization and authoritative remote reconciliation: a null explanation for H3; distinguish local durable work from external acceptance and expose revocation, working-set and trust assumptions.

A new OS should not be a presupposition: existing mechanisms are credible alternatives. A bounded future comparison could ask whether an application-level composition satisfies the same observable task semantics and resource/ownership constraints as a proposed deeper system mechanism. If the composition suffices, an OS-level contribution for that workload is not justified merely by the PDC vision. If not, identify the exact unmet property and test whether the failure is inherent or just an implementation limitation. No comparison implementation, workload, quantitative threshold or evaluation change is adopted. The twelve cards do not establish compositional correctness, economic feasibility, or necessity of kernel-level changes.

All claims remain provisional. No effect pooling, source reproduction, independent validation or hypothesis promotion. The two matrices are purposive subsets, not a comprehensive systematic mapping of all 104 cards.
