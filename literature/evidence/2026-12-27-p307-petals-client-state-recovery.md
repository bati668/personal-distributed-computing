# Petals: surviving client state and the availability boundary

Date: 2026-12-27 JST. Milestone ID: 1. Starting revision: `10b0169c4693a0dab4c39c38c82f459fcfeb09b5`. Evidence class: primary literature screening and arithmetic on published results, not reproduction.

## Search and selection
Queries: "LLM inference fault tolerance node failure"; "distributed LLM inference node failure mobile devices fault tolerance peer reviewed Petals"; "Petals Borzunov NeurIPS 2023 fault tolerance client cache reroute failure evaluation 10.52202". Include the peer-reviewed NeurIPS main-track work because it directly addresses abrupt departure of borrowed inference resources, not just slowdown. Proceedings metadata: https://proceedings.neurips.cc/paper_files/paper/2023/hash/28bf1419b9a1f908c15f6195f58cb865-Abstract.html; PDF: https://proceedings.neurips.cc/paper_files/paper/2023/file/28bf1419b9a1f908c15f6195f58cb865-Paper-Conference.pdf. DOI 10.52202/075280-0540; author version arXiv:2312.08361 is the same work, not another entry. The arXiv HTML endpoint failed; the proceedings PDF worked. Relevant sections and images of printed pages 5, 8, 9 inspected. The 306-row pinned index has no matching title/DOI/arXiv identifier or Petals name; no matching Petals/Borzunov filename in evidence and memory listings. Targeted deduplication, not an exhaustive semantic audit.

## Source observations
Section 3.2 separates client-held stage inputs from remote KV caches. When a remote worker leaves, another worker with the needed model blocks can rebuild attention state using those inputs. The client and a replacement execution path must remain available. Section 4.1 evaluates BLOOM-7.1B using four GTX 1080 Ti GPUs on one host, four stages (8/7/8/7 layers), single precision, virtual networking without bandwidth caps, and 50 repetitions. Failures are injected by resetting stages; p is the probability of a failed activation transmission, not a host-departure probability. Word embeddings and logits are excluded in that experiment. Table 1 gives the following 1024-token throughput:

| p | Cache plus restart | No cache | Dual-cache algorithm |
|---:|---:|---:|---:|
| 0 | 15.5 | 0.89 | 10.7 |
| 0.0001 | 11.8 | 0.89 | 10.7 |
| 0.001 | 0.48 | 0.89 | 7.76 |
| 0.01 | did not finish within 1h | 0.89 | 2.17 |

Units: steps/s. At p=0.001 the reported ratio vs restart is 7.76/0.48 = 16.17; at p=0 the ratio is 10.7/15.5 = 0.6903 (31.0% lower throughput). At 128 tokens and p=0.01 the dual-cache result 3.38 is slightly below the no-cache baseline 3.44. A timeout must not be interpreted as a zero observed rate or divided into a finite value. The prose in Section 4.1 mentions sequence length 512 while Table 1 labels 128/1024; retain the table labels and note that the protocol wording needs reconciliation for reproduction. Section 4.2 separately benchmarks larger models and real distributed infrastructure; the conclusion reports qualitative random server shutdown checks for output/gradient correctness, not a quantified permanent-partition study. Appendix H identifies privacy, malicious output, and participant availability/incentive limitations.

Upstream source: https://github.com/bigscience-workshop/petals ; current main README and LICENSE retrieved through GitHub. MIT code license confirmed at https://github.com/bigscience-workshop/petals/blob/main/LICENSE ; historical paper revision, dependency/model licenses, actual hardware availability and executable reproduction not verified. No package installation, swarm connection, model download or comparator adoption.

## PDC boundary and competing explanation
For H2, reconstructing state from retained inputs is already prior art. Smaller recovery transfer is not sufficient unless retained state, replay time, preparation and useful-work equivalence are accounted for. For H3, distinguish (a) a remote stage reset while an eligible replacement is reachable, (b) loss of a borrowed host with surviving client state but temporarily unavailable replacement, (c) complete loss of all eligible remote execution paths, and (d) loss of the client state itself. Petals provides evidence for (a), with separately reported qualitative shutdown tests; (b–d), durable application outputs, external effects and offline local execution are not established by these results. A remote inference path can recover after re-connection without providing offline completion. Security against incorrect peer results and confidentiality are additional assumptions, not established by activation checksums. These are review observations and provisional limitations, not novelty findings, approved protocol changes, or PDC results.

Next targeted question: can a surviving portable task record preserve completed useful work without any reachable inference path, and what established local-first or durable-workflow method provides the relevant counterexample? Do not choose a comparator or amend H2/H3 without the existing approval process.
