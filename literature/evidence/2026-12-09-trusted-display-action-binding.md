# Trusted display and exact-action authorization boundaries

Date: 2026-12-09 JST. Milestone ID: 1 (open). Start: `021a4d7ddffc802238c86023bb7d21de972c9026`. Follow-up to [trusted mobile I/O](2026-12-09-trusted-mobile-io-lifecycle.md).

## Retrieval and inclusion

Targeted queries: "Nitpicker a graphical user interface for security sensitive applications Feske paper pdf trusted display ACSAC 2005"; "Trusted Display on Untrusted Commodity Platforms 2015 Zhou trusted display full paper pdf"; "SoK The Evolution of Trusted UI on Mobile 2022 pdf trusted transaction confirmation"; "Android protected confirmation trusted UI transaction confirmation official documentation signed data". Include peer-reviewed works with accessible relevant primary method sections; supplementary official implementation documentation is not counted as a paper. Index at start contained 171 entries; title/DOI checks found no Nitpicker, trusted display or mobile TUI title matches. This is targeted retrieval, not a systematic exhaustive search.

## 1. P172 — Nitpicker

Feske and Helmuth, ACSAC 2005, [DOI](https://doi.org/10.1109/CSAC.2005.7), [conference PDF](https://www.acsac.org/2005/papers/54.pdf), [conference metadata](https://www.acsac.org/2005/abstracts/54.html). Conference PDF sections 2.4, 4, 5, 5.1 and 5.2 consulted; PDF pages 8 and 9 (one-based) inspected visually.

The system isolates GUI clients using an underlying microkernel, a privileged display/input mediator, protected window labels, and an attention mode. Section 5 reports 1,500 manually written C lines for the GUI server and approximately 1,000 generated C stub lines. These are not the entire trusted computing base (TCB). For the email-signing example the authors estimate 105,000 lines in the key-confidentiality dependency set; GUI isolation depends on the kernel and compositor. The example presents a message through a trusted viewer before signing it, while legacy mail software runs in a separate domain. It does not establish that the recipient received the message or that a signature authorizes arbitrary external effects.

Performance showcase: 900 MHz Intel Celeron; compare native DOpE with DOpE on Nitpicker using four 320x240 animations at 25 fps plus artificial redraws. Authors report additional CPU load up to 25% in X-ray mode and below 1% in Flat mode. Do not interpret these as percentage-point utilization, modern device latency, or an independently reproduced effect. Repetition counts/uncertainty not established. Limitations include unlabeled screen regions under some layouts and lack of concurrent accelerated graphics support. No AR or cross-host migration experiment.

## 2. Official Android Protected Confirmation (not counted)

[Developer integration](https://developer.android.com/privacy-and-security/security-android-protected-confirmation), [AOSP overview](https://source.android.com/docs/security/features/protected-confirmation), [AOSP implementation](https://source.android.com/docs/security/features/protected-confirmation/implementation) (implementation page last updated 2026-09-30). On supported devices since Android 9, trusted UI and a restricted signing key can attest confirmation of a displayed prompt. Server-side verification must check signature, key attestation and freshness, and derive the authorized operation from the visible text rather than trust hidden extraData. Extra data may be signed but is not necessarily shown or understood. The mechanism does not guarantee confidentiality or availability. AOSP requires trusted firmware and a minimum one-second input grace period, aborts if text cannot fit, and restricts secondary displays to protected paths; screen sharing/streaming cannot provide confirmation. Device support and applicability to specific AR hardware were not tested.

## 3. Provisional research implications

An authenticated host, an authentic displayed message, a user-approved specific operation, and an external effect committed exactly once are separate properties. Example (conceptual, not executed): an AI agent proposes a document submission; a trusted phone shows and signs a canonical human-readable action with destination and document version; the external service verifies that the exact operation matches, rejects stale/duplicate requests, and reports authoritative acceptance. If the remote agent changes the destination or payload after approval, valid confirmation of a different message is insufficient. If connectivity is lost after confirmation, durable pending state and authoritative acceptance must remain distinct (RQ2/RQ3). User interruption/confirmation time is part of RQ1 end-to-end cost. Explicit authorization is not a proof that the user understood consequences or that the agent fulfilled the entire task.

Candidate distinctions only: measure authorization accuracy, confirmation latency and denial/recovery separately; compare equal security policy and task semantics. AR preview is not automatically a trusted confirmation path; a carried-phone confirmation may be a candidate fallback, with additional interaction cost. Existing trusted signing and transaction confirmation limit novelty claims. No new formal criteria, baseline, architecture or protocol selected.

## 4. Deferred leads

[Trusted Display on Untrusted Commodity Platforms](https://doi.org/10.1145/2810103.2813719) and [SoK: The Evolution of Trusted UI on Mobile](https://doi.org/10.1145/3488932.3517417): publisher abstracts and author PDF indexed opening excerpts located, direct PDF access failed again. Not registered and no method verification claimed. No PDC experiment or independent reproduction.
