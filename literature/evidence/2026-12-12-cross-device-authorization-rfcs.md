# Source inspection — cross-device authorization, transfer and revocation

Date: 2026-12-12 JST. Starting commit: 908b3c7c318165aada02ed44029f3c50d4bc71aa. Milestone 1.

Targeted searches: "OAuth token revocation disconnected devices offline token expiration RFC 7009 7662 9700"; "revocation distributed authorization offline access control leases revocation paper certificate distributed systems"; "Brudy cross device taxonomy reference 116 session management cross device"; "cross device interaction session management security revocation shared displays paper session Brudy taxonomy". Include primary IETF documents relevant to cross-device authority and revocation; exclude secondary descriptions, duplicate editions, and standards from this iteration's paper count. Search not exhaustive; total hits/exclusions unknown. Read HTML, not PDFs.

## RFC 10027 (BCP 247)
Kasselman, Fett, Skokan, August 2026. DOI 10.17487/RFC10027 verified on official metadata. https://www.rfc-editor.org/rfc/rfc10027.html ; https://www.rfc-editor.org/info/rfc10027/
Relevant sections 1.2, 2, 3, 6.2.3–6.3, 9. Distinguishes granting access on a different device from transferring an established authentication session. Requires risk assessment and suitable mitigations; recommends proximity where possible. Section 6.2.4 favors FIDO cross-device authentication where supported, with CIBA and device authorization as conditional alternatives. Device capabilities and Internet connectivity matter. Section 6.3 summarizes formal work by others; no PDC task-state, revocation-latency, or offline-device experiment is reported or reproduced here.

## RFC 7009
Lodderstedt, Dronia, Scurtescu, August 2013. https://www.rfc-editor.org/rfc/rfc7009.html ; canonical identifier RFC 7009 (DOI not independently checked in this iteration).
Sections 2–3 and 5: server-side token invalidation can be followed by propagation delay; revocation of refresh credentials does not necessarily invalidate every access token immediately. Self-contained access tokens need additional coordination for rapid invalidation, or limited lifetimes. Protocol specification, not an experimental measurement.

## RFC 7662
Richer (ed.), October 2015. DOI 10.17487/RFC7662 confirmed in RFC 10027 normative references. https://www.rfc-editor.org/rfc/rfc7662.html
Sections 1, 2 and 4: resource servers can query token status. Caching trades freshness for communication/server load; a cached active result can outlast revocation. A response containing expiry must not be cached past that time. No measured PDC latency or security result; no software tested.

## Existing related evidence and deferred leads
Index at start: 201 distinct works, 161 non-null DOIs, zero normalized ASCII title or case-insensitive DOI duplicates. P053 (offline capability authority), P054 (Macaroons), P055 (WAVE), P173 (Leases), P181 (Session Guarantees) already indexed. P053 and P054 individual notes inspected; do not count again. The three RFCs have no corresponding index titles/identifiers in the starting index; retain as supplementary normative evidence rather than alter counting semantics. Survey P201 reference 116 remains a deferred lead, not claimed read. RFC 10027 references the paper DOI 10.1145/3374664.3375727 (formal analysis of out-of-band authentication) and DOI 10.1109/TDSC.2023.3296210 (multi-factor methodology); primary papers not inspected or registered here. No paid sources, no implementation or reproduction.
