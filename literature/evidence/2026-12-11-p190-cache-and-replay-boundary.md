# P190 — Cache and replay boundaries of zero-downtime migration

Date: 2026-12-11. Milestone ID: 1. RQ2/RQ3. Evidence type: published-text review and arithmetic, not an executed experiment.

## Search and inclusion

Queries: "Towards Zero Downtime Edge Application Mobility for Ultra-Low Latency 5G Streaming" Vasilakos; "ZeroDEAM" "25" Vasilakos checkpoint synchronization pdf; "Implementation of the Zero-Downtime Service Migration System" replay buffer full text; "10.7840/kics.2022.47.4.690" pdf; site:journal.kics.or.kr/digital-library/manuscript/file/37695/NODE11056617.pdf migration buffer.
The planned Vasilakos 2020 work (DOI 10.1109/IEEECloudSummit48914.2020.00010) has [institutional metadata and abstract](https://research-information.bris.ac.uk/en/publications/towards-zero-downtime-edge-application-mobility-for-ultra-low-lat/) but DOI and IEEE full text were inaccessible. P189's [accepted manuscript](https://research-information.bris.ac.uk/ws/files/360455962/Globecom_2021_Mobility_Prediction_Camera_ready_version_.pdf) attributes the 5487/25 ms figures to that earlier work. Do not treat those numbers as independently checked primary measurements; replication cost remains unknown. Keep this as an unindexed lead pending access, not a new counted work. Pivot to Kim 2022, distinct by title and DOI against the complete 189-row index. [Publisher PDF](https://journal.kics.or.kr/digital-library/manuscript/file/37695/NODE11056617.pdf#page=1) text retrieved, screenshots for pp. 695–697 failed; no visual graph extraction.

## Primary-source observations

Kim 2022, sections III–V (pp. 694–698). Two edge/AP hosts, a logging PC and a laptop client; software-emulated handoff at 50 s; 200 s runs, five repetitions, one request per second; Linux traffic control configured inter-AP RTT near 200 ms and bandwidth 10 MB/s (not 10 Mb/s). Python 3.8 base image. During preparation, the old container serves forwarded requests; the destination AP stores request copies for FIFO replay before retiring the source. The partial variant needs an identical base image already available or quickly retrievable. Sequence-number ACK receipt was used to assess service continuity. This is not proof of correct external effects or resilience to source disappearance.

| Reported quantity | Complete | Partial |
|---|---:|---:|
| Migration payload (MB) | 958 | 49 |
| Mean migration (s) | 124.90 | 6.91 |
| Mean response (s) | 0.2029 | 0.0289 |

Payload components: 909 MB base, 20 MB changed files, 29 MB checkpoint. Arithmetic using rounded printed values: payload reduction 94.89%, migration reduction 94.47%, response reduction 85.76%; the last differs from the author's 85.47%. Without raw observations this is an unresolved aggregation/rounding/reporting discrepancy, not evidence of misconduct. Reported continuity coexists with longer response times while forwarding; no guarantee for strict latency deadlines.

## Conditional accounting and gap

Let q denote the chance the exact base is already available at destination. In a deliberately simplified byte model where every miss fetches the entire 909 MB once, E[bytes] = 49 + (1-q)*909 MB. At q=0, the nominal transfer advantage disappears; at q=1 it is 909 MB. This excludes prewarming, cache retention, request forwarding, replay, protocol overhead and compression; it does not predict measured latency or cost. A separate illustrative semantic counterexample: a non-idempotent external operation executed on the source and replayed on the destination may duplicate its effect without fencing or deduplication. This is a conditional reasoning example, not an observed flaw in Kim's implementation. PDC should distinguish controlled handoff with old host available from abrupt host loss; compare warmed and cold dependencies; account for source and destination resource overlap, replay, and externally visible effects. No baseline or criterion adopted, no proof or experiment. Code/data license and raw traces not verified. Five runs and repeated requests are not independent user/device observations; no population confidence interval can be reconstructed.
