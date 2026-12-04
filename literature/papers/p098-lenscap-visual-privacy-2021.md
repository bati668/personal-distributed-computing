# P098: LensCap: Split-Process Framework for Fine-Grained Visual Privacy Control for Augmented Reality Apps

- Authors: Hu, Iosifescu, LiKamWa
- Year: 2021
- Publication: ACM MobiSys 2021, pp. 14–27
- DOI: 10.1145/3458864.3467676
- Evidence depth: `full_text_relevant_sections`
- Screened: 2026-12-04
- Independently reproduced: no
- Provenance: [review record](../evidence/2026-12-04-ar-input-output-boundaries.md)

Sections 3, 7, 9; Table 1 and Figure 6. Android visual and network processes have mutually restricted camera/network permissions; approved types cross a mediated interface. Five UE 4.24 applications on Pixel 4 XL, Wi-Fi and a desktop serving as the cloud surrogate; two minutes per app, data collected roughly every ten frames. Table 1: full-frame transfer between local processes averaged 1.2 ms outbound and 1.3 ms inbound, separately; cloud round trip 1,176 ms with LensCap versus 1,253 ms in single-process benchmark. Both averaged 18.4 ms between frames for that workload, not 60 FPS. Four other data types averaged 16.7–16.8 ms between frames. Eight engineering students participated in an interview study; data monitoring UI was disabled for blinded performance comparison. Trusted OS and AR libraries, approved disclosures and untampered incoming data are assumptions. Certified APIs only; no proof for malicious borrowed hosts, real WAN, continuous frame exports, or privacy of approved derived data.

## Sources

- https://doi.org/10.1145/3458864.3467676
- https://meteor.ame.asu.edu/airtable-media/publications/publications-pdfs/LensCap_mobisys21.pdf
- https://asu.elsevierpure.com/en/publications/lenscap-split-process-framework-for-fine-grained-visual-privacy-c/
