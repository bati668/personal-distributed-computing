# Trusted mobile I/O and client maintenance boundaries

Date: 2026-12-09 JST. Milestone ID: 1 (open). Starting revision: `49346c66228242ce6409228ff768d92e702117e8`. Follow-up to [remote client support boundary](2026-12-09-remote-client-support-boundary.md).

## Retrieval and inclusion

Targeted queries on 2026-12-09: "trusted path thin client trusted display input Nitpicker GUI security microkernel paper remote desktop"; "trusted input output path smartphone trusted UI TrustZone academic paper remote display seL4"; "thin client operating system security updates long term support official Ubuntu thin client Raspberry Pi"; "site:usenix.org trusted path input output trusted mobile display TrustZone"; "Bump in the Ether McCune Perrig Reiter DOI USENIX 2006". Include primary peer-reviewed works with inspectable relevant methods and official lifecycle policies. This is targeted follow-up, not an exhaustive systematic search. Starting index: 170 entries, no matching BitE title or authors, Nitpicker, trusted display or trusted UI title/DOI found by substring check. Count only the new proceedings work below; no duplicate edition.

## 1. P171 — BitE

McCune, Perrig and Reiter, *Bump in the Ether: A Framework for Securing Sensitive User Input*, USENIX ATC 2006, pp. 185–198. DOI not found in inspected conference and institutional metadata. [Proceedings HTML](https://www.usenix.org/legacy/event/usenix06/tech/full_papers/mccune/mccune_html/index.html), [conference metadata](https://www.usenix.org/legacy/events/usenix06/tech/mccune.html), [institutional metadata](https://scholars.duke.edu/publication/1631554). Sections 1, 4.1, 5.2, 6 and 7 (including Table 1) inspected in published HTML.

Prior art: a carried trusted phone mediates sensitive input to a registered application on an attesting host, with a phone-side confirmation display. The host kernel remains trusted. Initial host association and application registration precede session establishment. A malicious host kernel or compromised phone defeats the relevant protection; load-time integrity measurements do not exclude runtime compromise. The prototype infrared keyboard link was plaintext. The authors explicitly identify a need for a user study of the application-selection interaction.

Prototype conditions: J2ME MIDP 2.0, Nokia N70 and 6620, infrared keyboard and Bluetooth link to host, Debian/Linux 2.6.12.5 measurement source, 1024-bit RSA and SHA-1 (historical algorithms, not recommendations). Table 1 reports mean signing times 1332 and 1757 ms respectively, verification 40 and 54 ms; measurement lists of 325 and 401 entries respectively. Authors estimate mutual authentication around 3–4 seconds; this is not a measured complete cross-host handoff. For N70, hash aggregation 91 ms versus measurement-list manipulation 906 ms. Approximate attestation verification time 2 s is an author estimate. Section 7 reports no noticeable typing latency without debug logging, not a quantified modern end-to-end latency distribution. Sample sizes/repetition counts for Table 1 not established in inspected sections. No PDC reproduction.

Implication: the phone-as-trust-anchor concept predates PDC; novelty cannot be claimed from that concept alone. The prior system targets input and app identity rather than an arbitrary hostile borrowed host, general remote output integrity, task-state portability, AR, or AI-agent external-effect authorization.

## 2. Supplementary official lifecycle evidence (not indexed papers)

[Ubuntu Core support duration](https://documentation.ubuntu.com/core/reference/support-duration/): standard maintenance spans ten years for the documented components (snapd, kernel snap and base), e.g. Core 24 June 2024–June 2034; optional five-year extension is paid and not authorized. This does not imply all drivers, firmware, codecs, third-party apps, or hardware have the same coverage.

[Dell ThinOS lifecycle](https://www.dell.com/support/kbdoc/en-us/000194199/dell-wyse-thinos-end-of-life-support?lang=en), article last modified 2026-05-12: feature support and service support are distinct, late-stage critical fixes have restricted eligibility, and fixes target the latest qualified release. Hardware warranty does not extend software lifecycle. Exact dates depend on product/version; no purchase or adoption. Vendor documentation, not comparative effectiveness evidence.

## 3. Deferred primary-source leads

- Nitpicker (ACSAC 2005), DOI 10.1109/CSAC.2005.7: [conference abstract](https://www.acsac.org/2005/abstracts/54.html); publisher full-text access blocked by JS check. Conference PDF search lead found, not inspected beyond indexed opening extract.
- Trusted Display on Untrusted Commodity Platforms (CCS 2015), DOI 10.1145/2810103.2813719: publisher abstract and author PDF search snippets located, direct publisher/PDF retrieval failed. No method verification claimed.
- SoK: The Evolution of Trusted UI on Mobile (ASIA CCS 2022), DOI 10.1145/3488932.3517417: [institutional page](https://www.cs1.tf.fau.de/research/system-security-group/sok-evolution/) and publisher abstract located; direct full PDF retrieval failed. No full-method verification. All three deferred, not counted; no PDF page images obtained.

## Provisional research gap and measurement implications

For a PDC workflow on a borrowed host, distinguish (a) identity of destination application, (b) confidentiality/integrity of input, (c) authenticity of the displayed transaction or result, (d) explicit user authorization bound to that exact action, (e) recoverable task state after disconnect, (f) maintenance coverage for each required component. None implies all others. For example, verifying a remote application and securing phone-to-host input does not establish the integrity of a separate AR display or bind a user confirmation to a specific external effect.

A future comparison could report association/registration, attestation verification, user confirmation, session setup, first useful action and recovery costs separately, rather than report only steady-state network latency (RQ1/RQ2). Compare same security policy and completion semantics; never count denial as success. Device lifetime should be measured against the earliest unsupported *required* component conditional on replacement/update paths, rather than the longest advertised base-OS support. These are exploratory measurement distinctions, not changed acceptance criteria, selected baseline or a novel mechanism. No new experiment, independent evaluation, or hypothesis promotion.
