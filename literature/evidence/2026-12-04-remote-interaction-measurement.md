# Remote-interaction measurement — 2026-12-04

Milestone ID: 1. Starting revision: bb041223e22119a1e2e4e7bb9c340e56475df041. Access date: 2026-12-04.

## Search and selection

Queries: `remote desktop interactive latency measurement user experience end to end input display latency thin client paper remote desktop protocol VNC 2019 2020`; `remote desktop protocol performance measurement input response time remote desktop user experience paper 2022 2023 cloud gaming interactive latency`; `remote desktop thin client latency measurement slow motion camera desktop virtualization paper interactive response time`; `"VDBench" Berryman Calyam pdf benchmarking toolkit`; `"Evaluation of RTT as an estimation of interactivity time" pdf Arellano`. Followed TeCLA bibliography to the 2019 PLOS paper. Included peer-reviewed relevant distinct works with accessible method/result sections and verified DOI. Not an exhaustive database search. Compared DOI and normalized title against 81 existing entries; no matching identities.

## 1. P082 — Protocol-agnostic method for monitoring interactivity time in remote desktop services

Multimedia Tools and Applications 80, 19107–19135; Arellano-Uson, Magaña, Morató and Izal. DOI: 10.1007/s11042-021-10708-3. [Source](https://link.springer.com/article/10.1007/s11042-021-10708-3).

- Method: Sections 3–5 and 7: TeCLA detects screen changes after input, filters unstable regions, and uses controlled screen responses and automated input for deployment tests. Campus monitoring ran April 4–May 28, 2019. Clients had 60 Hz displays; campus mean RTT was 7 ms.
- Reported result: For roughly 80% of samples, Windows interactivity was under 100 ms and Linux under 200 ms (Figs. 12–13). Reported calibration precision was 2.5–4.5 ms for the specified region. The deployment measurements used scripted inputs, not a human productivity trial.
- Limits: OS, client and protocol differ; screen capture is not independent physical photon measurement. Background changes and refresh quantization affect observation. A visual change is not proof of a correct or durable task outcome.
- PDC reproduction: none.

## 2. P083 — VDBench: A Benchmarking Toolkit for Thin-Client Based Virtual Desktop Environments

IEEE CloudCom 2010, pp. 480–487; Berryman, Calyam, Honigford and Lai. DOI: 10.1109/CloudCom.2010.106. [Source](https://www.osc.edu/files/staff_files/pcalyam/vdbench_cloudcom10.pdf).

- Method: Sections III–IV, PDF pp. 4–6 (printed pp. 483–485), including visual inspection of pp. 484–485. ESXi 4.0, two Xeon E5504 quad-core CPUs, 32 GB RAM, Windows XP VMs allocated 2 GB each; RDP, RGS and PCoIP; NetEm configured 0/50/200 ms network latency and 0/3% loss. Server-side scripted actions and packet traces with separated screen events.
- Reported result: Reported Matlab launch times increased from 10.8 to 38.5 s with rising VM load. Raw endpoints are retained rather than relying on the inconsistent percentage in the text. Memory pressure and task type affect performance.
- Limits: Server-side network trace proxy excludes client input handling and display rendering; network latency is added as an approximation. Old implementations, synthetic workloads, no modern human-task equivalence. Hosted PDF has IEEE publication imprint and DOI; byte identity with publisher copy not checked.
- PDC reproduction: none.

## 3. P084 — Remote access protocols for Desktop-as-a-Service solutions

PLOS ONE 14(1): e0207512; Magaña, Sesma, Morató and Izal. DOI: 10.1371/journal.pone.0207512. [Source](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0207512).

- Method: Methods, protocol comparison, Figs. 8–10 and conclusion: scripted office, web and video profiles on a common client; PCoIP on WorkSpaces, RDP/RFB/TeamViewer on EC2, ICA on local server. Compared traffic and source/destination screen recordings using PSNR-derived MOS; network uncongested.
- Reported result: Median browsing downstream rate was about 100 kb/s with TeamViewer and 700 kb/s with VNC. The authors reported sustained rates up to 10 Mb/s for browsing/video in their WorkSpaces setup; compression and local multimedia playback change quality and traffic.
- Limits: ICA host differs in location/RAM; PSNR combines image distortion and temporal misalignment and MOS is derived rather than a direct user survey. Historical protocols, fixed scripts and uncongested access do not establish current PDC costs or productivity.
- PDC reproduction: none.

## Deferred lead

2023 ITNAC, Evaluation of RTT as an estimation of interactivity time for QoE evaluation in remote desktop environments, DOI 10.1109/ITNAC59571.2023.10368539. [Institutional metadata](https://hdl.handle.net/2454/52109) describes a six-month study; full PDF retrieval failed. Not counted; do not extract numerical results from the abstract. No modern endpoint ownership or realized cost evidence established here.
