# RQ1 — Agent Arena 10k: feedback denominator and correction observability

Date: 2026-12-22 JST. Milestone ID: 1 (open). Starting revision: `537d7575789b7096fcbe182d8f394bcdfc96720a`. Additional spending JPY 0. Targeted supplemental evidence review; no new experiment or indexed paper.

## Search and identity

Queries: '"Delegating or Doing" Dizon "dataset" agent interface 2608.19551 code'; 'human AI agent delegation task completion correctness review correction time open dataset randomized study agent software tasks 2026'; 'Agent Arena December 2026 10000 agentic traces dataset license task completion user feedback methodology arena'; '"Delegating or Doing" Dizon github dataset supplementary materials'. No usable P262 raw artifact located in this bounded search. The newly released Agent Arena dataset is a separate source, not P262 data.

Primary sources inspected 2026-12-22:
- [Agent Arena manuscript](https://arxiv.org/abs/2612.27331), arXiv submission metadata 2026-12-16, displayed manuscript date 2026-12-18. Sections 2, 3.1, 3.3, 3.4 inspected in text. Peer-reviewed publication/DOI not established; no PDF or figure inspection claimed.
- [Official release](https://arena.ai/blog/agent-arena-paper), dated 2026-12-18.
- [Dataset card](https://huggingface.co/datasets/lmarena-ai/agent-arena-10k), schema, signal definitions, license and caveats.
- [Official signal definitions](https://arena.ai/resources/agent-arena-signals), displayed update 2026-10-12.

No match for title/identifier or dataset name in the 262-entry index; no matching named evidence or memory record in directory listings. Keep the preprint and dataset together as supplemental evidence rather than incrementing the index. This is not an exhaustive search.

## Observability and limitations

The manuscript describes independently randomized model and harness assignments at session start, with nonuniform time-varying assignment distributions. It is not a randomized WAN-latency or remote-desktop experiment. The released sample is balanced approximately by model (312–313 sessions each), rather than a representative sample of all platform traffic. The card reports 10,000 sessions, 32 models, 160,092 outcome labels of mixed granularity, and dates 2026-05-31 to 2026-12-12. These are source-reported quantities, not PDC counts or independent observations of one common endpoint.

The schema links conversation and outcome tables by session_id, and includes task/turn/tool references. A task's explicit success observation comes from its last decisive user feedback; corrections are represented by an LLM-derived ordinal steering score (0, -1, -3), not a duration in seconds. Tool reliability may count a correctly reported negative test as successful tool use. None of these is an independent oracle of artifact correctness. Sessions can contain multiple tasks, and files may be omitted. The schema inspected does not establish human active review time, network delay intervention, or matched manual/remote-desktop output quality.

The paper and dataset example condition the explicit outcome on observed decisive feedback. The October signal page describes silence as not contributing confirmed success, but does not clearly state the denominator; another official search snippet describes excluding missing feedback. Do not assume the old page and released labels are identical implementations. Verify coverage against the task roster and exact release revision before interpreting any success estimate.

Let N be all identifiable started tasks, y the number with final explicit yes, n the number with final explicit no, and m=N-y-n the number without decisive feedback. If these task counts are complete and mutually exclusive, the rated success proportion is y/(y+n), provided y+n>0. The proportion with a positive explicit rating among all starts is y/N; coverage is (y+n)/N. If the hypothetical complete-feedback outcomes for unrated tasks could be either positive or negative, the corresponding all-start positive-feedback proportion is bounded by [y/N,(y+m)/N] without a missingness assumption. These are algebraic bounds for a subjective feedback endpoint, not bounds for actual artifact correctness or a confidence interval. No counts extracted or computed from rows. Do not assume no response means failure or success. Repeated tasks/turns within the same session are clustered, not independent replicates.

## Reuse boundary

Dataset card metadata advertises CC-BY-4.0, but the detailed license restricts model outputs to provider-specific terms; it does not establish blanket rights for attached files. The publisher reports screening for sensitive material, which is not proof of absence. Do not copy conversations, attached artifacts, user identifiers, or potentially sensitive examples into this public repository. No raw dataset acquisition, file inspection, code installation, API inference, or analysis execution; no dataset revision/hash or code license verification. No adoption. A later zero-cost metadata-only diagnostic could use approved outcome/task identifiers and aggregate feedback coverage without transferring file content, if licensing, access, actual schema and execution boundary are established. No new H3 readiness gate.

RQ1 implication: useful candidate source for studying feedback observability and correction proxies, but neither P262's missing denominators nor H1's quality-matched latency effect is resolved. Do not infer human labor saved or compare its rates directly with P262. No new evaluation threshold, scientific result, independent reproduction, baseline selection or promotion.
