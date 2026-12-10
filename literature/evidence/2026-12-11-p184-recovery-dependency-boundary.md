# P184 — Workflow recovery and the surviving storage boundary

Date: 2026-12-11 JST. Milestone ID: 1. Start: `65e6b585bbbe16c4f54c9e775f7315786bb56baa`. Evidence class: primary-paper method extraction, not a PDC experiment.

Search expressions: `ExoFlow universal workflow system exactly once recovery lineage checkpoint OSDI 2023 paper`; `durable execution workflow recovery application checkpoint host failure ExoFlow OSDI`. Inclusion: peer-reviewed primary work addressing selective recovery from execution loss without whole-VM migration; relevant methods accessible. Checked the starting 183-work index for title/identity, and compared related P025–P027, P137–P138. Dissertations and alternate copies of this work not counted separately. This is targeted screening rather than an exhaustive database census.

## Entry 1 — ExoFlow (P184)

[Official proceedings](https://www.usenix.org/conference/osdi23/presentation/zhuang), [published PDF](https://www.usenix.org/system/files/osdi23-zhuang.pdf), [DBLP](https://dblp.org/rec/conf/osdi/ZhuangWLCS23.html). No DOI established. Inspected Sections 2, 4, 6.1–6.2; printed p.279 (PDF page index 11) visually checked.

The controller persists DAG metadata to blob storage; recovery traverses unavailable dependencies, and nondeterministic replay can invalidate even checkpointed downstream results. An irreversible external action requires application-provided idempotence and prior commitment of relevant nondeterministic inputs. Controller restart depends on readable persistent storage. The correctness argument is informal and conditional, not arbitrary external-effect uniqueness.

Section 6.1: AWS us-east-1, Ray, S3; 25 training epochs, 569 images and 225 MB per dataset copy, 1.4 GB loaded data per copy, r3.2xlarge ingest and g4dn.12xlarge training with four T4 GPUs. Figure 6 contrasts checkpoint policies under five fault categories, including loss of the entire execution cluster/controller; selective asynchronous checkpointing overlaps ingest persistence with training and avoids unnecessary augmentation checkpoints. Section 6.2 reports about 51% lower median latency than Beldi at up to 400 requests/s, but higher median latency above 700 requests/s; EC2 controller, Lambda, EFS. These are source results, not PDC estimates. No raw data or independent statistical reanalysis obtained; no exact values digitized from Figure 6. The reported cloud failure model does not remove access to the persistent store or demonstrate bounded phone-side operation. No direct comparison with VM migration or real device departure.

## Artifact and feasibility

[Public repository](https://github.com/suquark/ExoFlow) advertises Apache-2.0 on main and an artifact branch. Exact artifact-branch license retrieval failed; dependency/data licensing and revision not audited. Documented full reproduction needs AWS provisioning; not authorized. No access credentials obtained, no cloud started, no code run or adopted. A local adaptation would be a new bounded experiment, not faithful reproduction of the source performance results.

## Interpretation

See [provisional gap](../research_gaps/2026-12-11-rq2-rq3-exoflow-storage-boundary.md). Existing selective workflow recovery reduces the plausibility of novelty based solely on moving task state instead of a VM. PDC must compare against recovery from surviving durable dependencies and separately examine their availability on a carried device. No hypothesis promotion or criteria change.
