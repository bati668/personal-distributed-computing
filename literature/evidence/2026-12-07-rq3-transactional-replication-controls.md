# RQ3: transactional storage and replication as competing explanations

Date: 2026-12-07 JST. Milestone ID: 1 (open). Starting revision: e4c03fcf36bc6f5ef79442b84c4811b8364e75fa. Evidence class: official documentation inspection and provisional comparison design, not an experiment, formal proof, accepted baseline or finding. Additional spending JPY 0. This follows the prior [decision brief](../research_gaps/2026-12-07-m1-exit-and-h3-public-protocol-decision.md) and [layered acknowledgment gap](../research_gaps/2026-12-06-durable-acknowledgment-layers.md).

## Search and source access

Targeted web queries (2026-12-07):
- SQLite atomic commit durability synchronous FULL WAL SQLite official documentation transactions
- SQLite WAL file part persistent state database copying WAL
- site:sqlite.org backup API WAL snapshot backup database file
- CouchDB replication protocol checkpoint revision local documents official documentation replication durability full commit
- site:docs.couchdb.org "_ensure_full_commit" deprecated no-op
- site:docs.couchdb.org bulk documents non atomic couchdb
- site:pouchdb.com guides replication checkpoint conflicts offline PouchDB replication complete events
- Bayou managing update conflicts weakly connected replicated storage system tentative committed writes primary commit paper Microsoft

Included relevant official implementation documentation; inspected relevant HTML sections, not source binaries or test runs. Official documentation is not counted as a paper. Bayou publisher metadata (SIGOPS 29(5), 172–182, 1995, DOI 10.1145/224057.224070) matches existing [P015](../papers/p015-bayou-conflicts-1995.md), which already records the alternate DOI and canonical identity; no paper added and no fresh full-text Bayou review. This pass is not exhaustive.

## Competing explanations and boundaries

1. **Transactional local store.** [SQLite WAL](https://www.sqlite.org/wal.html), [synchronous settings](https://www.sqlite.org/pragma.html#pragma_synchronous), [online backup](https://www.sqlite.org/backup.html). Under the documented filesystem/VFS assumptions, WAL with FULL synchronizes the log per commit; NORMAL may lose recent transactions after power/system failure. A local transaction can preserve an edit and its operation identity on the carried device together. However, the WAL belongs to the persistent database state: copying only the main file can omit committed transactions. Compare a supported consistent snapshot or a transactional logical journal, not a naive file copy. A source-only commit does not survive loss of that source. Backup creation alone is not confirmation that a destination has durably installed the backup. No measured latency, power-cut behavior or device compatibility established here.

2. **Revision replication.** [CouchDB replication protocol](https://docs.couchdb.org/en/stable/replication/protocol.html#record-replication-checkpoint) documents recording progress at source and target after batch transfer/commit. Version caveat: although the protocol describes a separate ensure-full-commit call, [CouchDB 3.0 release notes](https://docs.couchdb.org/en/stable/whatsnew/3.0.html) and [3.5.1 API documentation](https://docs.couchdb.org/en/3.5.1/api/database/compact.html#db-ensure-full-commit) say that endpoint is a compatibility no-op from 3.0; delayed commits were removed. Do not treat that response as an independent disk-flush measurement. [Bulk semantics](https://docs.couchdb.org/en/stable/api/database/bulk-api.html) explicitly do not provide atomicity across documents. Verify individual writes and reconstructed state, not just an HTTP batch result or checkpoint position. Replication copies current revisions rather than guaranteeing a full historical operation ledger ([replication overview](https://docs.couchdb.org/en/stable/replication/index.html)). A checkpoint is not a portable task manifest.

3. **Local browser replication.** [PouchDB replication guide](https://pouchdb.com/guides/replication.html), [API reference](https://pouchdb.com/api.html), [conflict guide](https://pouchdb.com/guides/conflicts.html). One-way or bidirectional replication and retries already exist. A complete event can also indicate cancellation; paused may indicate no work or a temporary error. Deterministic conflict winner selection does not by itself merge user intent. Read the destination alone and compare against an external public fixture oracle. PouchDB is a comparator family to consider, not a selected substitute for Yjs/Automerge; no versions, dependency closure, license or executable environment verified for these additional candidates.

## Residual gap: proposed, not established

A carried device with ordinary transactional storage, a complete local runtime/input manifest, and replicated logical operation IDs could already solve the narrow single-user document-custody case. Therefore the gap is not offline editing, disk persistence, or replication in isolation. It would need a practically meaningful improvement in recoverable required work under equal preparation, local capacity, connectivity, acknowledgment semantics, and reconciliation cost. No claim of novelty until a strong existing composition is compared.

Proposed additional public test distinctions (not executed, not new criteria):
- Commit edit and operation ID in one carried-device transaction vs separate document and receipt writes; inject interruption between the separate writes. Check both semantic content and operation identity, not an adapter acknowledgment.
- Source WAL-mode commit then transfer a supported consistent snapshot; source disappears before or after destination installation. Main-file-only copy is a deliberately defective negative control, not a scientific baseline.
- A replication batch with one denied/conflicting document, or cancellation before all required updates arrive; compare reported progress with destination-only recovery of required inputs and edits.
- Concurrent updates require an explicit equal task semantics contract; a SQLite journal or revision winner cannot be declared equivalent to a CRDT collaborative editor without application-level reconciliation. Start with a single-writer document and immutable operation IDs if approved, and keep multiwriter separate.

For abrupt disappearance of borrowed host B, if required information is only on B and no independent surviving copy or reconstructible input exists, recovery cannot be guaranteed by choosing a different local database. Conversely, waiting for confirmed carried storage may increase blocked time when the link or device is slow. This is conditional reasoning, not a measured bound. Preserve both acknowledged-but-missing and recoverable-but-unacknowledged cases; match all arms on prepositioned app/data, time, storage and link budgets. Record bytes, elapsed/user-blocked time where measured, lost required edits and reconciliation work. No numerical threshold or new hypothesis adopted.

## Limitations and next step

No package install, runtime test, crash injection, performance data, independent reproduction, proof, or holdout. Documentation semantics differ from actual runtime guarantees. The existing H3 proposal remains unchanged. Next: review prior-art PersonalRAID and mobile selective replication/working-set strategies against the proposed preparation-versus-custody tradeoff, checking the existing index before any new count. Human review of Milestone 1 exit and the public comparison proposal remains pending.
