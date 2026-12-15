# P215 — Reconfigurable freshness authority versus quorum loss

Date: 2026-12-16 JST. Milestone ID: 1 (open). Starting revision: `5346b25d416e4746739069a0784ec06037920903`. Additional spending JPY 0.

## Search and inclusion

Queries: "trusted execution crash recovery rollback protection durable state failover enclave Nimble confidential computing OSDI"; "SGX enclave crash recovery fault tolerance rollback protection replication secure state failover enclave paper". Selected Nimble as counterevidence to the necessity of a novel PDC freshness/authority mechanism after P213 and P214. [Official proceedings metadata](https://www.usenix.org/conference/osdi23/presentation/angel) and [published PDF](https://www.usenix.org/system/files/osdi23-angel.pdf) retrieved; relevant sections 1, 5, 6, 7 and 9.1; rendered PDF pages 11, 13 and 14 (one-based) inspected. No DOI in official BibTeX. No match by title or Nimble identity in pinned 214-entry index; related evidence, memory and gap filenames checked, not a whole-history content audit. Other leads not registered. Targeted search, not systematic recall estimate.

## Source extraction (1)

Sections 5–6: coordinator persists progress in external storage and can retry idempotent reconfiguration operations after its own crash. Lemmas 5.3–5.4 address preservation of acknowledged appends and eventual activation, respectively. The latter requires an honest service, sufficiently long synchrony and live majorities of the old and new endorsers. The Rust endorser implements reconfiguration; the C++ SGX version described in the paper does not. Section 9.1: permanent loss of a majority of endorsers' volatile state stops progress even if stored ledger bytes remain; temporary partition stops progress until a quorum is reachable. Customer-approved restart from a previously verified snapshot is discussed, not a guarantee of latest-state recovery. The authors report Dafny verification of the core safety protocol; not checked by PDC.

Sections 7.1–7.4: Azure, three endorsers across three availability zones, DC32s v3 (SGX), DC32as v5 (SEV-SNP), D48ads v5 coordinator and load generator. wrk2 open-loop load. In-memory K/V is unreplicated and does not tolerate failures; Azure Table uses RA-GZRS. Figure 5 replaces all three endorsers with a new set of three across three zones. Median over 10 runs per reported configuration; network traffic measured with tcpdump.

| Ledgers | Median total reconfiguration | Total communication |
|---:|---:|---:|
| 100,000 | 805 ms | 175.59 MB |
| 200,000 | 1.53 s | 337.65 MB |
| 500,000 | 3.72 s | 881.62 MB |
| 1,000,000 | 7.14 s | 1.68 GB |

Reconfiguration halts request processing during finalization; these are total times, not measured individual user interruption or recovery from permanent quorum loss. Raw runs/dispersion not retrieved. No mobile WAN conditions established. Figure 5's backing-store choice not explicitly established in inspected passages. Source reports near-linear scaling and proposes partitioning ledger space. No cloud resource provisioned by PDC.

## PDC inference (not executed)

For three trusted endorsers, two live/reachable old endorsers and two new ones are required by the stated reconfiguration liveness condition, alongside storage and synchrony assumptions. Retaining encrypted task bytes and having a replacement host does not imply that the freshness authority can still issue a valid receipt. Distinguish coordinator loss, application host loss, authority quorum loss and storage loss. A customer-authorized reset from an older snapshot must not be silently counted as preserving the newest acknowledged task state. See [provisional gap](../research_gaps/2026-12-16-rq2-rq3-freshness-authority-loss.md). Existing quorum services, partitioning and durable receipts are strong conventional alternatives; no novelty or vulnerability claim, no scientific experiment or baseline adoption.
