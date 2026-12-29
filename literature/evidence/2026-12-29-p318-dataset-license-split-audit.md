# P318 — Public dataset reuse and split reconstructability audit

Date: 2026-12-29 JST. Milestone ID 1. Starting revision: `ab191a71c267349a87769c2e306d8d4abd406ef1`. JPY 0. Documentary artifact inspection, not a reproduction.

## Search and provenance

Queries: "Rocha datasets_prediction_LLT GitHub license"; "GitHub documentation licensing repository no license". Followed the data availability statement and Sections 3.2–3.5 of [Rocha et al. (2022), DOI 10.3390/s22166038](https://www.mdpi.com/1424-8220/22/16/6038). Publisher HTML accessed; PMC HTML returned a browser challenge. This extends the [P318 source audit](2026-12-29-p318-link-lifetime-forecast-decision-cost.md), not a new work.

The [author-linked repository snapshot](https://github.com/PauloHGR/datasets_prediction_LLT/tree/2efa753c361502511d321aa56197a5aeec7696c8) has main commit 2efa753c361502511d321aa56197a5aeec7696c8 dated 2022-04-25, tree b7115ac3e63547f8518a80fb7f74d8cb6dc888c7. Recursive tree listing was not truncated: one README, four CSV files, one directory. No license file, scripts, model artifacts, or split manifest in that tree. Repository metadata license is null; README describes the two simulation scenarios but supplies no reuse grant. The paper links to the repository; the article's license alone does not establish separate dataset permission. [GitHub licensing guidance](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository) distinguishes public visibility and licensing. Dataset rights/possible legal exceptions remain for human review; do not adopt, copy into PDC or train on these data until reuse terms are resolved.

## Schema-only check

Requested line 1 only from each CSV via the repository file endpoint at the pinned revision; did not inspect observation rows, retain datasets, train models or execute external code. Returned blob identifiers:

| File | Blob SHA | Header observations |
|---|---|---|
| ds_100car_16ms-dataset-highway.csv | 7b5ea864f43c3d05948a545dee1d55964d5d4936 | 18 columns |
| ds_250car_16ms-dataset-urban.csv | ba86620b1dc3a63102490a9143b2e119fb68328f | 18 columns |
| raw/ds_100car_1run-16ms-dataset.csv | dc3ee049921bc1bfdd87f4514cc3bd7f2a0a29d5 | 17 columns |
| raw/ds_250car_1run-16ms-dataset-urban.csv | 9ab8fceb447dcb655a2c68bb84ca6410e43d28ea | 17 columns |

All have explicit start/end/communication-time fields and a link-lifetime field; the two processed files additionally include Route. No explicit transmitting/receiving vehicle identifiers, encounter ID, simulation run ID, or split assignment in the four headers. The paper describes collecting vehicle IDs to construct labels, but these published headers do not expose those IDs explicitly. They could be encoded elsewhere; row-level identity reconstruction is unverified. File names are not evidence of an independent run count. No byte-level SHA-256 computed.

## Split and feature availability

Section 3.2 describes retrospective label construction; Section 3.3 describes merging short gaps and MinMaxScaler normalization; Section 3.4 reports grid search; Section 3.5 reports an 80/20 sample split. The inspected sections and repository tree do not establish grouping, time ordering, random seed, split indices, scaler-fit scope or tuning isolation. The existence of a final-time field is not evidence that it was fed to the model. Do not infer actual leakage. A split made after preprocessing could leak if preprocessing uses test information, but the actual execution order is unknown.

A future permitted evaluation should document the prediction timestamp, exclude future-only fields from inputs, split by independent simulation run or encounter/vehicle group according to the generalization target, purge overlapping label windows at chronological boundaries, fit transformations and tune only on training data, and retain exact memberships and seeds. For a new deployment question, report deadline-conditioned calibration and downstream decision costs as descriptive diagnostics; no new acceptance threshold or comparator selected. An illustrative dependence risk is two observations from the same encounter entering different splits; they share the same eventual disconnection. This is a conceptual scenario, not an observed row-level leak. A chronological split alone cannot guarantee independence if the same encounter crosses the boundary. If group identities cannot be recovered, use independently generated, permitted scenarios or another documented artifact rather than claiming a grouped reproduction.

No raw observations inspected, no data redistribution, no code execution, no independent reproduction. No H3 status change. No claim of novelty or criticism of the authors beyond documented reproducibility limits.
