# P097 — policy translation and runtime enforcement boundary

Date: 2026-12-17 JST. Milestone ID: 1 (open). Starting revision: `bd16a57d360114ca7b8669a417137fea8927cade`. Additional spending JPY 0. Targeted source reinspection, not an experiment or a new work.

## Source selection and identity

Known-item searches: "LensCap split process framework fine grained visual privacy control augmented reality apps performance trusted process frame rate MobiSys 2021"; "Erebus access control augmented reality systems user study revocation context USENIX 2023". Followed the official proceedings PDF. P097: Kim, Goutam, Rahmati and Kaufman, Erebus: Access Control for Augmented Reality Systems, USENIX Security 2023, August 9–11, pp. 929–946. DOI remains unconfirmed; canonical proceedings identity retained. LensCap (P098) surfaced in search but no new substantive extraction for it. The previous P097 card, original evidence, P091–P100 adjudication and endpoint gaps were read; no P097-specific follow-up filename was present in the evidence listing. This is a targeted duplicate check, not an exhaustive content comparison of every historical record. The December 13 adjudication could not retrieve the P097 PDF; today's retrieval succeeded. No index addition or depth change.

- https://www.usenix.org/conference/usenixsecurity23/presentation/kim-yoonsang
- https://www.usenix.org/system/files/usenixsecurity23-kim-yoonsang.pdf
- https://researchconnect.stonybrook.edu/en/publications/erebus-access-control-for-augmented-reality-systems/

## New methodological extraction

Inspected section 4 threat model and appendices A.1–A.3, B.1–B.4; visually verified proceedings pp. 944–946 (PDF indices 16–18).

The prototype's natural-language policy conversion uses a separate trusted local processing server for entity recognition; grammar transpilation and runtime assembly compilation occur on the endpoint. The former assumes a protected network channel. The runtime permission checker evaluates compiled rules on API invocation (A.3). This separates policy preparation from execution; the paper does not demonstrate that arbitrary new policy text can be translated offline or that a remote adversarial host is within the security boundary.

Appendix B reports five representative prototype apps, latency instrumentation across over 2,000 frames on a Galaxy S22 with Android 13 using Unity Mono. Frames are not independent participant or device replicates. Table 10 reports face-filter 62.74 vs 38.46 ms and remote-maintenance 71.24 vs 28.06 ms (protected vs unprotected, excluding the asynchronous readback term for the protected raw-camera cases). Appendix B.2 and Table 11 describe direct GPU texture access and an ARM64 IL2CPP variant with 38.94 ms excluding readback. Crucially the variant lacks runtime compilation and uses a predefined mock controller instead of the full dynamic permission manager. Thus it is not a matched security-capability comparison with the complete Mono configuration. Do not interpret 38.94 ms as performance of dynamically editable policies. The original reported percentage reduction is not independently recalculated here; the exact matching run data were not obtained.

Appendix B.4's remote maintenance experiment reports viewable image rates of 21, 19, 19/s for conflation buffers of 2, 3, 4 versus 29/s without protection, with approximately 34 ms RTT measured for small packets. This is not a disconnection or untrusted-resource experiment. Do not infer privacy correctness from frame throughput; recognition errors and allowed data remain distinct.

## PDC comparison implications (untested)

Distinguish (a) evaluating an existing compiled policy offline, (b) changing policy values or compiling a new policy offline, and (c) ensuring the current permission applies after migration. In any later matched experiment, disclose whether the policy compiler, model, policy and context data are prepositioned, which services must remain reachable, and whether the comparator actually enforces the same dynamic permissions. A fast static/mock policy does not establish performance of the dynamic system. Conversely local DSL parsing or precompiled policy templates may remove server dependence without novel PDC mechanisms. The paper does not establish the availability, safety or cost of these alternatives. This is a measurement/control consideration, not an adopted protocol, policy change or new hypothesis.

Existing records: [card](../papers/p097-erebus-ar-access-control-2023.md), [earlier evidence](2026-12-04-agent-work-and-ar-permissions.md), [adjudication](2026-12-13-m1-relevance-adjudication-p091-p100.md), [endpoint gap](../research_gaps/2026-12-04-agent-output-and-sensor-authority-gaps.md). No code, artifact, license or raw data evaluation; no experiment, formal proof, independent reproduction or H1–H3 validation.
