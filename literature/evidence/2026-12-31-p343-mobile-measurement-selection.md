# P343 — Mobile measurement scheduling and selection

Date: 2026-12-31 JST. Milestone ID: 1. Starting revision: 8e0fe716617dab65ac47b3c9bef1456c4cee06a4. Additional spending: JPY 0. Literature inspection only.

## Search and identity (entry 1)

Search strings: "mobile network measurement dataset device load"; "Mobilyzer open platform controllable mobile network measurements scheduler timestamp CPU battery DOI 2015"; "Mobilyzer measurement data task start time schedule JSON github license"; "10.1145/2742647.2742670 Mobilyzer ACM"; "Mobilyzer github MeasurementResult timestamp measurement task Apache license Mobilyzer". Included the conference paper because it directly addresses mobile measurement conditions and the prior P342 timing/overhead question. Pinned 342-entry index screened for title, author, DOI; no match. Alternate PDFs of the same work are not counted separately.

Primary: https://web.eecs.umich.edu/~zmao/Papers/mobilyzer-mobisys15.pdf (16 pages, accessed relevant text and four images). Bibliographic corroboration: https://dblp.org/rec/conf/mobisys/NikraveshYXCM15. Project archive description: https://mobilyzer-project.mobi/data.html. DOI resolver https://doi.org/10.1145/2742647.2742670 inaccessible; DOI confirmed on primary title page and DBLP.

## Method and results reported by authors

- Section 4.2/Table 2: scheduled task start/end, period, count, priority and preconditions can be specified. Passive context includes signal strength, battery level/charging, radio technology, traffic counters and device/OS metadata.
- Section 4.3: scheduler may defer tasks for resource limits, preempt tasks, stop throughput measurements when competing traffic is detected, and retain partial results for supported tasks. This means the set of executed observations may differ systematically from intended observation opportunities.
- Section 5.2/Figure 3: vary ping timing relative to TCP throughput tests and initial radio power state, 40 repetitions per configuration. Authors report additional delays ranging from hundreds of milliseconds to seconds with interfering traffic; they also report idle-radio effects. The proposed queuing explanation is theirs, not independently established here.
- Section 5.3.1/Figures 4–6: HTC One, Android 4.1.1, LTE; 100 runs per task for IPC characterization. Reported single-task IPC delays were mostly within 20 ms, all below 100 ms; scheduler overhead separately on the order of tens of ms. Figure 4 separates submission, queueing, actual execution and reporting. These are not bounds on overall task latency.
- Section 5.3.2/Table 4: Samsung Galaxy Note 3 with Monsoon monitor. Authors report LTE summed individual measurement charge of 8.66 mAh (SD 0.32) versus 5.06 mAh (SD 0.25) when eight tests were batched; Wi-Fi values 3.51 and 3.75 mAh respectively. Reported LTE reduction 41.5%, attributed to radio tail behavior. These are historical measurement-workload costs, not an AI battery-life estimate.

## Trace suitability

The project page describes a public anonymized JSON archive in existing Google storage. No archive listing, download, cloud job, or paid API was used. The actual dataset's timestamp schema, retention of skipped/failed opportunities, stable session identity, CPU load, accessibility and data reuse license were not verified. The source does not establish that all intended and actual timestamps are exported. Code license unverified. Do not adopt or redistribute data on this basis.

## PDC inference and limits

A probe policy dependent on battery, data allowance, cross traffic or previous observations can select the observed time windows. Replaying successful probes as a representative connectivity process can underrepresent precisely the adverse contexts where local fallback matters. The direction and magnitude of bias for H1/H3 are unknown. Record selection reasons when available and distinguish user-visible resource contention from measurement-induced interference. Historical Android/LTE measurements cannot calibrate present-day AR/5G hardware directly. No PDC experiment, raw-data analysis, new proof, or independence claim. See [provisional gap](../research_gaps/2026-12-31-resource-conditioned-trace-selection.md) and [P342 gap](../research_gaps/2026-12-31-measurement-overhead-confounding.md).
