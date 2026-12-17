# P099 — policy release and task continuation

Date: 2026-12-17 JST. Milestone ID: 1 (open). Starting revision: `15459bf1d7cac05eca1bba14f81886ced1cae303`. Additional spending JPY 0. Targeted source reinspection; not a new work, PDC experiment or implementation.

## Source and selection

Kiron Lebeck, Kimberly Ruth, Tadayoshi Kohno, Franziska Roesner, Securing Augmented Reality Output, IEEE Symposium on Security and Privacy 2017, pp. 320–337, DOI 10.1109/SP.2017.13. Known-item query: "Lebeck Ruth Kohno Roesner Securing Augmented Reality Output Arya 2017 policy conflicts priority fallback frame policy". Retrieved official conference PDF (18 pages); inspected IV-C1–3, Fig. 5, VI-B, Tables III–IV and VII; visually checked PDF indices 6, 7, 8, 12, 14. Canonical identity and existing index/card retained; not a new discovery search. Targeted duplicate check of evidence/memory/gap filenames and the original extraction, adjudication, prior P097/P098 follow-ups and endpoint gap. No exhaustive duplicate guarantee.

- https://doi.org/10.1109/SP.2017.13
- https://www.ieee-security.org/TC/SP2017/papers/541.pdf
- https://dblp.org/rec/conf/sp/LebeckRKR17.html

## Source observations

The output mediator composes upper bounds on attributes to reduce intrusiveness (IV-C1). Fig. 5 and IV-C2 enforce per-frame relational thresholds and also constrain same-frame attribute updates. IV-C3 explicitly leaves restoration of an object's application-specific state after restriction ends to the app, rather than blindly restoring its earlier attribute value. The app receives threshold-change callbacks without the underlying condition. A threshold becoming less restrictive is therefore not evidence that the object has been restored, that the user saw it, or that an approval was made. Section VII identifies noisy recognition, constraint solving and application priority as future issues. The trusted platform and simulated inputs are important assumptions.

VI-B's isolated Unity synthetic benchmark uses 500 moving overlapping objects, five 30-second trials per point, one active policy at a time in Table III. Table IV uses separate workloads. In the P4 head-locked creation-denial workload the unprotected system repeatedly creates and deletes objects, while the protected system rejects creation. The paper reports 4.6 versus 57.7 average FPS (SD 1.0 versus 2.0). This is roughly 12.54 times the reported average FPS, not an improvement in equivalent accepted object creation or completed user work. The difference is expected from denying work; the authors discuss denial-of-service protection. No inference about remote migration or human task success follows. Raw traces, live sensor accuracy, recovery latency after a threshold change and implementation/license not independently evaluated.

## PDC interpretation, not adopted criteria

A hypothetical remote approval object might be suppressed at the trusted display, its task superseded while suppressed, and the output threshold later relaxed. Replaying an old visual attribute is not sufficient to establish that the current task and authorization are still valid. A correct comparison should distinguish application state, output-policy state, the visible current prompt and actual authorized external effect. It should count rejected requests separately from useful completed tasks. Existing local mediation with versioned prompt identity and ordinary application reconciliation may suffice; this is a concrete comparison concern, not a novel architecture, observed vulnerability or proof. No new numerical criterion, comparator or protocol adopted.

Related: [card](../papers/p099-arya-secure-ar-output-2017.md), [initial review](2026-12-04-ar-input-output-boundaries.md), [adjudication](2026-12-13-m1-relevance-adjudication-p091-p100.md), [endpoint gap](../research_gaps/2026-12-04-ar-input-output-boundaries-gaps.md), [P097 follow-up](2026-12-17-p097-policy-translation-runtime-boundary.md), [P098 follow-up](2026-12-17-p098-local-disclosure-versus-remote-custody.md). No index change, experiment, formal proof, independent reproduction or H1–H3 validation.
