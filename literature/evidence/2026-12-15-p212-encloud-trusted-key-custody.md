# P212 — protected-state migration and recovery-key availability

Date: 2026-12-15 JST. Milestone ID: 1 (open). Starting revision: `3a0768e9aacf6feed20b48257d8baa9d1aad9288`. Additional spending JPY 0.

## Search and inclusion

Queries: "secure migration trusted execution environments enclave state migration attestation destination key binding research paper SGX migration"; "site:usenix.org SGX enclave migration sealing state attestation migration"; "site:rfc-editor.org remote attestation key binding relying party secret provisioning RFC". Selected [enCloud](https://onlinelibrary.wiley.com/doi/10.1002/spe.3357), DOI 10.1002/spe.3357, as directly relevant empirical journal work. Publisher HTML relevant sections inspected; no matching DOI or title in 211 indexed records. No exhaustive search denominator or full historical deduplication. Other leads (Alder et al. persistent SGX state, eMotion) not registered or method-reviewed today. Related records: [claim freshness](2026-12-15-attestation-claim-freshness-and-host-handoff.md), [credential reissuance](2026-12-09-credential-reissuance-handoff.md), [authority/custody](../research_gaps/2026-12-12-rq2-rq3-authority-custody-separation.md).

## Source extraction (1)

Sections 3.2–3.4 and 4.2: provider is trusted and retains a migration key for enclaves that cannot coexist during VM migration. Destination attestation precedes delivery to the newly created enclave. Application developers specify recoverable enclave context rather than copying inaccessible hardware thread state. Security assessment is qualitative under the stated model, not a project-verified proof.

Section 4.3: two physical machines with 8th-generation Intel SGX CPUs; networked storage, KVM-SGX/QEMU-SGX, Ubuntu 18.04 guest, 4 GB VM RAM, 60 MB EPC allocation, Asylo 0.6.3. Hello-world counter and SQLite workloads. Section 4.3.2 uses local VM migration to isolate overhead from network delay. In section 4.3.3 (text describing Figs. 13–14), application-level pre-copy changes reported service downtime from 37 s to under 1 s while total migration grows from 37 to 46 s; metric is enclave calls per second, not user task completion. No repeat count or uncertainty estimate established in inspected text. Raw timing traces not obtained. Section 5 discusses network-failure concerns with post-copy and application-dependent context. No phone, AR, cross-provider or disconnected recovery evidence established.

## PDC implications (reasoning, not executed)

A recoverable encrypted snapshot requires both intact ciphertext and a permissible route to the decryption key. Under the paper's trusted intermediary model, an unavailable intermediary may delay a new key release even when all bytes have arrived. This is a conditional dependency, not a tested failure or demonstrated weakness of enCloud. Conversely, a user-controlled key authority or another approved key-custody arrangement could remove a particular provider dependency, but may add availability and trust assumptions; no mechanism selected.

Distinguish time until ciphertext is durable, time until authorized key availability, and time until semantically equivalent continuation. If ciphertext and key can be acquired concurrently, the later arrival is a lower bound on readiness; actual restore and application dependencies may add delay. Existing secure application-level state migration is strong counterevidence against novelty based on compact encrypted state alone. RQ2/RQ3 still require equivalent work semantics and a disclosed trust/failure model, including who controls recovery keys and whether departure makes the broker unavailable. No criterion, comparator, hypothesis or license changed; no experiment, proof, reproduction or promotion.
