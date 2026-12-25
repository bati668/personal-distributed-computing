# P019 — Kimberley: cold overlay is not cold infrastructure

Date: 2026-12-26 JST. Milestone ID: 1 (open). Starting revision: 070ed6818a09c1b4c0ea5852cb5ff718fe12dd8c. Additional spending: JPY 0. Targeted methods extraction, not a new paper or a PDC experiment.

## Provenance
Wolbach, Harkes, Chellappa and Satyanarayanan, *Transient Customization of Mobile Computing Infrastructure*, ACM MobiVirt 2008, pp. 37–41, DOI [10.1145/1622103.1622108](https://doi.org/10.1145/1622103.1622108). [CMU proceedings-format PDF](https://elijah.cs.cmu.edu/DOCS/wolbach-mobivirt2008.pdf); [CMU publication list](https://www.cmu.edu/scs/edgecomputing/resources/publications.html). Searches: Internet Suspend Resume parcel migration (irrelevant results discarded); "Transient Customization of Mobile Computing Infrastructure" Wolbach evaluation base VM (known-item retrieval). PDF text §§1, 3–5, Tables 1–2 and Fig. 3 labels inspected; screenshot retrieval for PDF pages 3–4 failed. No graph digitization, publisher-byte verification, raw data or implementation execution. Identity matches [P019](../papers/p019-kimberley-2008.md) and [earlier screening](2026-12-03-offline-state-and-phone-resources.md); no new index entry.

## Method boundary
Six Linux applications plus an empty control; VirtualBox on a Pentium 4 desktop (3.6 GHz, 4 GB RAM, Ubuntu 7.10), Nokia N810 (400 MHz, 128 MB RAM), overlay-server links 10 and 100 Mbps; distinct mobile-to-host link. Startup evaluation used five runs per experiment. The evaluation excludes a cached application overlay but presupposes the matching base VM (virtual disk capacity 8 GB, not actual transferred bytes). A prepared overlay is also an input. Creation, installation and suspension occur before startup timing.

Selected reported means (Tables 1–2; no conversion of logical base disk capacity into transfer volume):
| Application | Compressed overlay MB | Creation seconds |
|---|---:|---:|
| AbiWord | 119.5 | 513 |
| GIMP | 141.0 | 527 |
| Gnumeric | 165.3 | 652 |
| SnapFind | 63.7 | 277 |
| Empty control | 5.9 | 81 |

Startup includes transfer, reconstruction and resume; at 100 Mbps reconstruction is a major contribution, while the slower link makes transmission dominant. Preparation time is reported separately, not a measured cold-host end-to-end delay. Do not add the entire logical disk size or assume creation occurs on each visit. For a missing compatible base, the paper does not measure its acquisition or failure under disconnection.

## Departure and interpretation
Section 3.3 describes exclusive mounting of a carried virtual disk and return of its delta on normal unbinding. Section 4.3 reports less than one second for planned teardown (no displayed measurement series; residue workload and dispersion not established by that section). This is not abrupt-host-loss durability, complete execution-state transfer, or a phone-local execution result. The user scenarios in §2 are hypothetical.

H2: a smaller on-demand overlay is established prior art, conditional on previously provisioned infrastructure. Distinguish overlay-cold, base-cold and fully prepared destinations when interpreting the existing preparation-cost question; these are analytical categories, not new mandatory fixture arms or criteria. H3: normal residue retrieval is not evidence for recovery after loss of its sole source. Neither hypothesis is confirmed or refuted. No comparator selected or license adopted, no major publication or novelty claim.