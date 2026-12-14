# P096 — replication artifact license and execution-readiness follow-up

Date: 2026-12-15 JST. Milestone ID: 1 (open). Starting revision: `44f0aa1fe68df9006411fd68239e8379374c0985`. Additional spending JPY 0.

## Question and search provenance

Resolve the specific license/access uncertainty in the preceding [P096 review-turnaround record](2026-12-15-p096-review-turnaround-identifiability.md), without treating an artifact as a new paper. Existing P096, DOI https://doi.org/10.4230/LIPIcs.ESEM.2026.67. The observational conditions and limitations are in that record; no additional paper-method extraction or empirical analysis in this iteration.

Queries (2026-12-15): `"20442228" "license" Zenodo ai-complacency-study`; `"Does Working with AI Agents Change How Developers Code, Test, and Review" replication package`; `github snielebock mrpua artifact selection "No README" GitHub token ESEM 2026`.

## Primary artifact record

Direct record page https://zenodo.org/records/20442228 successfully retrieved this time. Version v1, published 2026-05-29, metadata modified 2026-10-23; DOI https://doi.org/10.5281/zenodo.20442228. Rights field explicitly states Creative Commons Attribution 4.0 International (https://creativecommons.org/licenses/by/4.0/). The page declares open access, a 437.6 MB ZIP and the same publisher-reported MD5 51ed9a445c45e1f96d294a882288a57d as before. It describes processed datasets and analysis scripts. The proceedings landing page links the same artifact DOI.

This resolves record-level license metadata, not the license or provenance of every bundled file, third-party dependency or underlying dataset. Direct REST metadata endpoint https://zenodo.org/api/records/20442228 was not accessible through the web retrieval interface. The archive was deliberately not downloaded; actual byte size, checksum, contents, README, dependencies, network calls and offline executability remain unverified.

A separate workshop artifact-selection page https://snielebock.github.io/mrpua/ has an indexed entry for this title reporting a missing README and a GitHub-token requirement, while its direct static render shows no table rows. Treat this only as a secondary lead, not verified archive content or a reproduction failure; it may refer to an earlier artifact snapshot. Do not supply repository credentials to a candidate. An optional collection stage may differ from the processed-data analysis stage; neither has been inspected.

## Proposed readiness sequence (not a run or adopted protocol)

If a supported isolated zero-cost environment becomes available: obtain the pinned public archive, verify the reported checksum and record SHA-256; inspect archive members without running code, check safe extraction paths and licenses, identify analysis inputs and dependencies, and determine whether processed-data-only analysis can execute without tokens, network, paid services or external side effects. Preserve the exact versions and commands and retain failures. Only run candidate code after actual sandbox preflight succeeds; never use an unsandboxed fallback. Do not publish raw data containing personal information. A successful recreation of source tables would be a source reproduction, not a PDC H1 experiment; active human effort, equivalent task quality, endpoint and RTT were not measured in the source.

No new literature count, gap, baseline adoption, protocol change, experiment, independent reproduction, or promotion. License adoption remains a human decision.
