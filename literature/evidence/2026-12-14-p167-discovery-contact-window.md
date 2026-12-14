# P167 — Contact duration versus resource discovery

Date: 2026-12-14 JST. Milestone ID: 1 (open). Starting revision: `f573a92574e9e86e272983aabcfa1a31ff2fa234`. Additional spending JPY 0. Targeted version/source follow-up and illustrative analysis, not an experiment.

## Provenance

Known-item searches on 2026-12-14: `"The Personal Server: Changing the Way We Think about Ubiquitous Computing" Want 2002 Springer pdf`; `"10.1007/3-540-45809-3_15" pdf`. P167, Want et al., UbiComp 2002, LNCS 2498, pp. 194–209, DOI [10.1007/3-540-45809-3_15](https://doi.org/10.1007/3-540-45809-3_15). [Springer chapter](https://link.springer.com/chapter/10.1007/3-540-45809-3_15) metadata and abstract accessible; direct publisher PDF inaccessible. [Author accepted manuscript](https://www.roywant.com/cv/papers/pubs/2002-09%20%28Ubicomp02%29%20Personal%20Servers.pdf) sections 5.1–5.3, 6.1–6.2 and 6.5 examined; pages 5 and 6 (one-based) visually checked. [ResearchGate publication-layout text](https://www.researchgate.net/publication/215439760_The_Personal_Server_Changing_the_Way_We_Think_about_Ubiquitous_Computing) corroborates the selected passages at printed pp. 202–205, but publisher PDF identity is not established; retain existing manuscript-depth label. The accepted manuscript is the same route as the [prior source review](2026-12-08-rq3-personal-server-synthesis.md), not an independent source or new work. See [card](../papers/p167-personal-server-2002.md) and [prior composition comparison](../research_gaps/2026-12-08-rq3-composition-counterevidence.md).

## Incremental extraction

Section 5.2 describes host-side discovery using four successive approximately 2.56-s scans every 20 seconds; section 6.1 distinguishes discovery delay, spectrum use and energy concerns. The earlier record already captured the approximate 21-s combined discovery/mount time and a 20-s presentation loading example. The new extraction is the scan schedule and its implications for transient contact. Prototype: Linux/StrongARM, Bluetooth PAN, 64 MB DRAM, Windows XP host with middleware; the mobile unit's reported activity-dependent power range is 1–700 mW (section 5.1), not a measured discovery-specific average or whole-system energy. No discovery success distribution, randomized arrivals, battery duty-cycle measurement, raw logs or current-device comparison established. The source proposes out-of-band discovery; this is prior art, not a PDC contribution.

## Illustrative feasibility model (not a fitted model)

Let contact duration be D, initiation period P, required uninterrupted time from a new initiation s, and waiting time W uniform on [0,P). Suppose setup can only begin at the next scan start, no ongoing or cached session can be reused, the link is reliable while in range, and s is constant. Completion requires W+s <= D. Thus p(D)=max(0,min(1,(D-s)/P)). Using the historical schedule as an illustrative P=20 s and s=4*2.56=10.24 s for a full scan sequence:

| Contact duration D (s) | Illustrative full-sequence probability |
|---:|---:|
| 10 | 0 |
| 15 | 0.238 |
| 20 | 0.488 |
| 30 | 0.988 |
| 31 | 1 |

This is not measured Bluetooth discovery probability. Partial scans may succeed, periodic schedule semantics may differ, and a real user can stop or reconnect. The 21-s combined setup report must not be added to the full scan duration (overlap likely), nor treated as a worst-case bound. The source itself discusses passing through a roughly 10-m-diameter cell before discovery; a hypothetical 1.4 m/s straight 10-m crossing lasts 7.14 s. It cannot accommodate the entire illustrative scan even at zero waiting, but that does not establish actual failure. The assumed distribution and speed are researcher-selected examples, not PDC observations or numerical thresholds.

## PDC relevance and limits

For RQ2/RQ3, evaluate time from resource encounter to usable, authorized continuation rather than network throughput conditional on successful attachment alone. Candidate observational dimensions: failed or abandoned attachment, contact duration, discovery/setup overhead and privacy/energy costs of idle discovery, including infrastructure-side costs. Modern BLE, persistent sessions, preconfigured trust, and ordinary local-first execution are competing explanations that may remove the problem; no claim of novelty or approved comparator. No new hypothesis, protocol, criterion, software execution, formal proof, independent reproduction or promotion. Index remains 202 distinct works, 162 populated DOI strings, 161 published-relevant-section and 41 manuscript/metadata labels; verified relevance count unknown. No protected-path changes or holdout access.
