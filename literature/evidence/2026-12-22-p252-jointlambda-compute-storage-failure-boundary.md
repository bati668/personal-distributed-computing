# P252 — Jointλ compute failover versus coordination-state availability

Date: 2026-12-22 JST. Milestone ID: 1. Starting revision: `a193c3bbc35ab89d3b86b93f6fdd30aeaad8cb6c`. Entry 1. Targeted counterexample follow-up to P251 and [P192](2026-12-11-p192-unum-dependency-local-gc.md), not a systematic search expansion.

## Search and inclusion

Queries: "serverless workflow orchestration fault tolerant controller failure durable state decentralized execution workflow recovery research paper coordinator failure"; "Joint lambda Orchestrating Serverless Workflows on Jointcloud FaaS Systems DOI pdf failover storage Jointλ"; "Jointλ Jointlambda Rui Li Jianfei Liu serverless github implementation code". Include the journal work because it implements cross-provider recovery with explicit storage dependencies and reports fault injection; exclude alternate versions as separate works. All 251 indexed entries checked for DOI/title/work identifiers; no match. Publisher records [DOI 10.1002/spe.70084](https://onlinelibrary.wiley.com/doi/10.1002/spe.70084), publication 2026-06-08. Read [arXiv v3](https://arxiv.org/pdf/2505.21899v3) (2026-04-04), not verified against the final journal body. Rendered pp. 11–12 and 16–17 inspected.

## Matched boundary

Manuscript Table 2 and sections 5.3.1–5.3.2: function-side control flow uses conditional writes, strong reads and a fan-in bitmap on provider storage. Majority placement chooses a location based on the distribution of downstream functions, not a replicated consensus quorum.

Sections 6.1 and 6.3, Figures 14–15: AWS Lambda/Aliyun FC; DynamoDB/TableStore, S3/OSS; warmed per-workflow tables. Fault fixture: three no-op stages, 512 MB each, predeployed alternate, credentials preprovisioned, invocation every 100 ms over 30 s, invalid downstream identifier during seconds 10–20. Reported mean incremental failover latency ~78 ms. This is not detection-plus-recovery after a real provider partition. No exact completed-attempt denominator, raw data analysis, or uncertainty estimate checked for this fixture. Figure 14 depicts B as primary and B1 as alternate; nearby prose refers to the platform hosting B1, so do not infer the exact failed-provider mapping. The separate QA speedup is not a failover measure.

## PDC interpretation

For a fan-in operation, a live alternate executor is insufficient when its only accessible completion record is on a lost datastore. Under that explicit assumption, a safe implementation must wait, recover the record elsewhere, or use a separately justified reconstruction protocol; assuming completion would risk proceeding with missing inputs. This is a conditional reasoning example, not evidence that Jointλ fails on every storage outage. Provider-local replication may tolerate a different failure model. The experiment does not establish recovery from loss of all authoritative copies or their credentials, offline phone operation, or arbitrary external side-effect recovery. The residual gap is provisional and may be addressed by existing replication, logging or local-first designs. No new H3 handoff requirement or acceptance criterion.

## Artifact

The publisher data-availability statement links the [artifact](https://github.com/lihuahua123/jointlambda). Pinned HEAD `8af0f3e997bba6609a526686ab0f23ee59d0cdd6`: [LICENSE](https://github.com/lihuahua123/jointlambda/blob/8af0f3e997bba6609a526686ab0f23ee59d0cdd6/LICENSE) is MIT; [README](https://github.com/lihuahua123/jointlambda/blob/8af0f3e997bba6609a526686ab0f23ee59d0cdd6/README.md) requires AWS and Alibaba accounts and deployment permissions for the documented system reproduction; [requirements](https://github.com/lihuahua123/jointlambda/blob/8af0f3e997bba6609a526686ab0f23ee59d0cdd6/requirements.txt) includes unpinned dependencies. Exact experiment revision, transitive licensing, raw failover data and runnable local substitute unverified. No deployment, dependency installation or candidate execution. Additional spending JPY 0.
