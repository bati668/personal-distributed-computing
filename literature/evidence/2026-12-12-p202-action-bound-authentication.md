# Source inspection — authentication of intended actions on borrowed devices

Date: 2026-12-12 JST. Milestone ID: 1. Starting commit: 568bae4005988d930d1f72bcef0090688aff869f.

Queries: "10.1145/3374664.3375727 authentication formal analysis"; "formal security analysis multi factor authentication 3375727 pdf"; "The Good, the Bad Pernpruner CODASPY 2020 pdf eID"; title/DOI lookup for the alternative. Include relevant peer-reviewed work with identified original source and inspectable methods. Exclude abstract-only leads from this iteration's index additions and count related versions once. This is a targeted follow-up, not an exhaustive search; total search hits and screening exclusions unknown.

## 1. P202 — Jacomme and Kremer (2021)

Sources: [published-format PDF text](https://charlie.jacomme.fr/publication/jacomme-2021-extensive/jacomme-2021-extensive.pdf#page=1), [author bibliography](https://members.loria.fr/SKremer/files/Publications/b2hd-JK-tops21.html), [DOI](https://doi.org/10.1145/3440712). Sections 1, 2, 4.3, 5.1–5.5, 8 and Appendix A inspected. Page 3 image request failed; direct PDF URL without the fragment also failed. Tables not transcribed from images. Full publisher-hosted file equivalence unverified.

Method: symbolic applied pi calculus with ProVerif; model distinguishes platform compromise, network interference, human checking failures and types of login. Sec. 5.1 and Appendix A report 6,172 tool calls, eight minutes on a server described as 12 Intel Xeon X5650 CPUs at 2.67 GHz with 50 GB RAM, per-call timeout 3 seconds, two timeouts. Weaker-scenario implications prune combinations; these are not independent statistical samples. Authors report laboratory tests in Jan–Feb 2018. No human-subject sample or confidence interval is extracted.

Result: a correspondence between the intended and accepted login type matters, not merely identity authentication. Adding the action to displayed information improves modeled security in scenarios where action substitution was the only issue. Stronger compromise remains outside that limited guarantee. Historic implementations, abstract threat assumptions and laboratory tests do not establish contemporary WebAuthn/FIDO2 or PDC security. No original tools, scripts, licenses, or runtime results were independently audited or executed.

## Deferred lead — Pernpruner et al. (2020)

DOI 10.1145/3374664.3375727. [Author lab companion](https://st.fbk.eu/complementary/CODASPY2020/), [conference proceedings TOC](https://codaspy.org/2020/toc.html), [institutional record](https://unige.iris.cineca.it/handle/11567/1153075). DOI endpoint inaccessible; institutional record has no file. Companion describes ASLan++ and SATMC 3.5.7 for bounded concurrent-session checks; actual model files and analysis outputs not inspected. Abstract and supplemental method only; exact bounds, results and risk methodology unverified. Not indexed here.

## Relation to existing evidence

P054 Macaroons and P055 WAVE already cover restricted and delegated authority; see [delegation review](2026-12-04-delegation-and-escrow.md). [RFC review](2026-12-12-cross-device-authorization-rfcs.md) separates freshness and revocation. Action binding, scope, freshness, and durable custody are separate obligations; their combination does not itself establish novelty. See [provisional gap](../research_gaps/2026-12-12-rq2-rq3-action-authority-binding.md).

Index before: 201 works, 161 DOIs; no normalized ASCII-title or case-insensitive DOI duplicates. Checked author names, DOI and 2018 alternate identifiers; no existing match. After planned append: 202 works, 162 DOIs. No paid source, experiment, formal verification or independent reproduction by PDC.
