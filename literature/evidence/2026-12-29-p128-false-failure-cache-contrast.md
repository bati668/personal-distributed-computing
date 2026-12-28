# P128 — False failure and opposite cache dependencies

Date: 2026-12-29 JST. Milestone ID: 1 (open). Starting revision: `6c7382cb80d9017c7480a8090a5827022acb2d6b`. Additional spending JPY 0. Bounded primary-source method review, not a PDC experiment.

## Search and identity

Query: "Can applications recover fsync failures" (2026-12-29). Selected the already-indexed P128, Rebello et al., USENIX ATC 2020, pp. 753–767, for a distinct question: does a failed local write imply that the original operation is absent after restart? [Official proceedings](https://www.usenix.org/conference/atc20/presentation/rebello); [author-hosted conference PDF](https://research.cs.wisc.edu/wind/Publications/atc20-cuttlefs.pdf), sections 3.3, 4.1–4.3; visually inspected zero-based PDF pages 7–8, including Table 2 and LMDB/LevelDB discussion. Publisher-byte identity not checked. [Institutional conference metadata](https://experts.illinois.edu/en/publications/can-applications-recover-from-fsync-failures-2/) lists DOI 10.5555/3489146.3489198 (not independently resolved here); [journal metadata](https://experts.illinois.edu/en/publications/can-applications-recover-from-fsync-failures/) lists 10.1145/3450338 for the 2021 version. Same title and authors; neither a separate new work nor an index correction in this iteration. Conference DOI remains null in the canonical index. Prior [P128 review](2026-12-06-mobile-durability-and-fsync-failure.md) covered SQLite WAL and checkpoint faults; the present review focuses on the contrasting false-failure mechanisms of LMDB and LevelDB. Evidence/gap filenames and recent records checked; no exhaustive semantic deduplication.

## Original method and observation

The authors use CuttleFS to emulate filesystem-specific reactions to individual failed data-block or sector writes. Workloads insert or update one key-value pair; both short and long keys/values are exercised (LMDB key size capped at 511 B). Application restart and clean-page eviction are varied separately. The tested historical versions are LMDB 0.9.24 and LevelDB 1.22. The following entries are qualitative observations from Table 2 and section 4.3 under the modeled ext4 ordered/XFS reaction, not probabilities, and refer to particular fault positions.

| Application | Condition in which reported failure can be followed by new data | Mechanism |
|---|---|---|
| LMDB | Restart plus cache eviction | Relevant metadata sector containing root and transaction ID is written despite a fault in another sector. The in-memory rollback of the transaction ID is lost on eviction, exposing the newer durable metadata. Footnote 8 specifies O_SYNC for metadata writes. |
| LevelDB | Restart with cache retained | The failed log write remains visible in memory and is replayed into a table on restart; eviction prevents this particular false failure because the damaged log entry is rejected by its checksum. |

Thus identical failure status and application restart can conceal opposite dependencies on cached data. Restart is not a universal oracle for physical persistence. Table 2 is not a frequency table; the experiment enumerates fault scenarios rather than sampling real-world storage failure rates. The full-system-restart equivalent is modeled by restart plus eviction; no real smartphone power-loss or borrowed-host departure was tested by this source. Current releases, browser storage layers, license and artifact availability not verified.

## Interpretation for RQ3 (unexecuted thought case)

An append of X to document AB reports failure. Suppose recovery subsequently reveals ABX. If a retry is interpreted as a new append rather than the same logical operation, it can produce ABXX. Conversely, suppressing a retry when the append was truly absent leaves AB. This is a constructed semantic example, not an outcome observed in the original paper or PDC. Even a visible post-restart value is not a universal durability certificate; the surviving recovery source matters. A status-only rule cannot guarantee both no omission and no duplication over these two stipulated histories. Existing operation identity, idempotent reconciliation, and durable outcome records are competing explanations, not a novel architecture.

For the existing [fixed-version fixture](2026-12-10-rq3-minimal-fixed-version-handoff.md), interpret observed exact text and continuation separately from API status; document the actual fault boundary. Storage fault injection, physical power loss and retry ambiguity are outside the initial M0–M2 scope and are not additional prerequisites. No protocol/threshold change, candidate selection, baseline adoption, independent reproduction, proof execution, or validation. H1–H3 remain unvalidated.
