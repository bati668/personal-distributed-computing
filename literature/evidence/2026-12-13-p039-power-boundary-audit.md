# P039 power-accounting boundary and ratio audit

Date: 2026-12-13 JST. Milestone ID: 1 (open). Starting main: `f06d40a56a7eed72075dff09066de3dd950102b6`. Additional spending: JPY 0. Literature inspection only.

## Search and identity

Queries: '"Power efficiency of thin clients" "479" Vereecken pdf'; '"10.1002/ett.1431" full text thin clients Wiley'; '"Power efficiency of thin clients" Vereecken energy server cooling laptop 2010'. [Journal metadata](https://biblio.ugent.be/publication/1140934) confirms ETT 21(6), 479–490, DOI 10.1002/ett.1431. [Coauthor publication listing](https://users.ugent.be/~cdvelder/) surfaced in search, but opening the listing did not expose the target entry; no additional journal copy retrieved. [University-hosted manuscript](https://backoffice.biblio.ugent.be/download/1140934/1140947#page=4) inspected; rendered PDF pages 10–12 (one-based; manuscript pp. 7–9) confirm placeholder publication fields, not version of record. The first three PDF pages belong to a different article. The workshop entry and author listing are not new works. Retain existing P039 category and index. Prior [paper record](../papers/p039-thin-client-power-2010.md) and [initial review](2026-12-03-spatial-performance-and-energy.md).

## Interpretation audit

Section 5, equations 37–38 and Fig. 3 define R as desktop power divided by thin-client power, NOT the percentage reduction in power. R=300% corresponds algebraically to a two-thirds reduction, not a 300% reduction. The published-manuscript scenario assumes 20% desktop CPU load, negligible protocol CPU overhead, PUE 2, 0–5 Mbit/s, and a nearby data center. Network power for standalone local applications and deeper network equipment is excluded; access equipment is modeled. Table 1 idle power inputs are desktop 82.6 W, laptop 28.6 W, terminal 4 W, and server 217 W (15.8 W standby); these are historical hardware inputs, not directly comparable system-wide measurements. Table 2 includes different active and low-power access-network modes.

At 20 users per server, section 5.2 reports model break-even inactive-user fractions of about 60–70% with all servers active, 77–95% with server standby/off strategies, and 97–98% with additional network power states. Section 6 instead uses a more conservative summary of up to 95%; keep the scenario-specific and summary numbers separate rather than infer a correction. The manuscript also repeats the server label for two different measurement variability figures; attribution of the first/last figures cannot be established from this copy. No uncertainty estimate is reconstructed. The modeled active-state thin-client setups are roughly comparable to the historical laptop rather than uniformly superior (Fig. 2).

## PDC relevance and limits

Use comparable work quality and a symmetric accounting boundary when evaluating a modern owned laptop against borrowed edge/cloud resources. Report the allocation of idle capacity, network and endpoint power and whether fallback duplicates resources. The ratio and inactive-user thresholds are prior-art model outputs, not measured PDC values, evaluation thresholds or evidence of H1–H3. No independent reproduction, code execution, new data or new formal proof. No license adoption. No evidence-depth upgrade.
