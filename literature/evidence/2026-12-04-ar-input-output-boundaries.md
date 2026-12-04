# AR input and output boundaries — 2026-12-04

Milestone ID: 1. Starting revision: `9cc9c9b81dffa927224af601fe1e0750912711e2`.

## Search and inclusion

Targeted follow-up search, not an exhaustive systematic database export. Queries: "LensCap augmented reality cloud privacy paper LensCap AR sensor"; "Arya augmented reality output security paper 2014"; "augmented reality privacy security Darkly sensor access operating system paper"; "darkly paper jana 2013 privacy perceptual applications pdf ieee security darkly"; "Lebeck Ruth Kohno Roesner securing augmented reality output 10.1109/SP.2017.13 dblp". Access date 2026-12-04. Included primary conference works with distinct canonical identity, relevant methods and results accessible, and bearing on local trust boundaries in distributed AR. Alternate versions, project pages and secondary records used only for access or metadata, not added as works. Compared DOI and normalized title to 97 indexed records. The 2018 invited Arya article is not counted separately. PDF page images checked for LensCap Table 1, Arya Table III and Darkly Table III.

## 1. LensCap: Split-Process Framework for Fine-Grained Visual Privacy Control for Augmented Reality Apps (2021)

Sections 3, 7, 9; Table 1 and Figure 6. Android visual and network processes have mutually restricted camera/network permissions; approved types cross a mediated interface. Five UE 4.24 applications on Pixel 4 XL, Wi-Fi and a desktop serving as the cloud surrogate; two minutes per app, data collected roughly every ten frames. Table 1: full-frame transfer between local processes averaged 1.2 ms outbound and 1.3 ms inbound, separately; cloud round trip 1,176 ms with LensCap versus 1,253 ms in single-process benchmark. Both averaged 18.4 ms between frames for that workload, not 60 FPS. Four other data types averaged 16.7–16.8 ms between frames. Eight engineering students participated in an interview study; data monitoring UI was disabled for blinded performance comparison. Trusted OS and AR libraries, approved disclosures and untampered incoming data are assumptions. Certified APIs only; no proof for malicious borrowed hosts, real WAN, continuous frame exports, or privacy of approved derived data.

Sources:
- https://doi.org/10.1145/3458864.3467676
- https://meteor.ame.asu.edu/airtable-media/publications/publications-pdfs/LensCap_mobisys21.pdf
- https://asu.elsevierpure.com/en/publications/lenscap-split-process-framework-for-fine-grained-visual-privacy-c/

## 2. Securing Augmented Reality Output (2017)

Sections IV and VI, Table III and Figure 7. Arya mediates visual AR output with a trusted policy module. Unity synthetic scenes (home, office, windshield); no live sensor input. Isolated policy microbenchmark uses 500 overlapping moving objects, each violating the tested policy every frame, 10 s warmup and five 30 s trials per point. Average FPS without policies 51.4 (SD 1.2); movement speed policy P1 51.3 (1.3); inter-object occlusion P10 32.3 (1.8). This isolates policy logic from application communication; it is not end-to-end device latency. Threat model trusts platform and conventional app isolation; policy distribution and nonvisual outputs outside scope; input policy P8 not exercised in case studies because meaningful user interaction was absent. No evidence of actual physical safety or secure remote approval.

Sources:
- https://doi.org/10.1109/SP.2017.13
- https://www.ieee-security.org/TC/SP2017/papers/541.pdf
- https://dblp.org/rec/conf/sp/LebeckRKR17.html

## 3. A Scanner Darkly: Protecting User Privacy from Perceptual Applications (2013)

Sections II and IX, Table III, Figures 10–12. Privileged local server mediates OpenCV calls using opaque references and task-specific privacy transforms; OS isolation and absence of specified side channels assumed. Twenty selected existing OpenCV applications; OpenCV 2.1.0 on Segway RMP-50/ROS Fuerte and/or Core i3 2.40 GHz laptop, 4 GB RAM, Ubuntu 11.10 32-bit. Input was a talking-face benchmark or app-provided sample imagery. Eighteen apps required no substantive modification (some formatting fixes); QR decoder and face recognizer required changes. QR decoding failed at privacy levels above zero; other workloads have accuracy/privacy tradeoffs. Not a representative random sample, modern mobile benchmark, general information-flow proof or adversarial-host evaluation.

Sources:
- https://doi.org/10.1109/SP.2013.31
- https://www.ieee-security.org/TC/SP2013/papers/4977a349.pdf
- https://collaborate.princeton.edu/en/publications/a-scanner-darkly-protecting-user-privacy-from-perceptual-applicat/

## Interpretation and count

Input confidentiality, output integrity/safety and recoverable task state are separate obligations. Existing local mediation is substantial prior art, not a PDC contribution. The three studies have different threat models and metrics; do not pool their performance effects. One hundred distinct screened works now expected; evidence-depth counts from index: {"preprint_full_text_relevant_sections_published_metadata":22,"full_text_relevant_sections":78}. This is a count target, not certification of systematic coverage, complete methods, or milestone exit. No PDC experiment or reproduction. See [provisional gaps](../research_gaps/2026-12-04-ar-input-output-boundaries-gaps.md).
