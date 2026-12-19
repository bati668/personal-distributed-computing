# P240 — Migratory service recovery and client custody boundary

Date: 2026-12-20 JST. Milestone ID: 1 (open). Starting revision: `afc6738986936c3e9e74b3fb3956867546863180`. Additional spending: JPY 0. Documentary screening only.

## 1. Identity, search and decision

Riva, Nzouonta and Borcea, Context-Aware Fault Tolerance in Migratory Services, MobiQuitous, 21–25 July 2008. DOI [10.4108/ICST.MOBIQUITOUS2008.3564](https://doi.org/10.4108/ICST.MOBIQUITOUS2008.3564) printed in the [conference-format PDF](https://eudl.eu/pdf/10.4108/ICST.MOBIQUITOUS2008.3564); [author publication page](https://www.microsoft.com/en-us/research/publication/context-aware-fault-tolerance-in-migratory-services/) and [DBLP proceedings](https://dblp1.uni-trier.de/db/conf/mobiquitous/mobiquitous2008.html) corroborate the work. DOI resolver and EUDL metadata landing fetch failed; a secondary listing reports 10.1145/1594978.1595007, not independently resolved. Both identifiers and normalized title checked against the 239-work index, no match. Count once; provisionally include as relevant conference prior art for RQ2/RQ3. Not a full systematic search or full-corpus audit.

Queries on 2026-12-20: "mobile edge computing transient nodes failure task offloading checkpoint recovery intermittent connectivity mobile devices fault tolerance peer reviewed evaluation"; "Context-aware Fault Tolerance in Migratory Services" pdf Riva; exact title + ACM 1595007 EUDL; DOI + Riva EAI. Selected for the explicit client-held backup comparator and recovery metric boundary, not for a favorable result. Other hits not adjudicated here. Inspected §§2–5.3 via PDF text and rendered zero-based pages 6, 8, 9; screenshot page 5 failed.

## 2. Author evidence

Per-client mobile service with adaptive placement of a standby; compares client-hosted standby, random nearby standby and no checkpoint. Section 4.3 uses three Nokia 9500 phones, Symbian, Java ME and 802.11b; Wi-Fi is disabled to trigger recovery. Table 1 lists 256 ms failover, 1,850 ms discovery, and 7,187–10,704 ms standby creation/migration across state sizes 2,669–216,000 bytes, without code caching. Section 5: NS-2, 300 moving nodes, 300 s per run, five initial layouts averaged, 12/24/36 clients in Figures 8–9. At t=150 s all primary services stop; backups never fail in this simulation. One response per 3 s.

Recovery latency starts at detection, ends at restored primary plus new standby, and excludes unsuccessful recoveries. Response ratio instead measures received responses against 100 ideal responses. Figure 8 shows high adaptive/client recovery, but some bars appear below 90% despite the prose generalization of over 90% for all tests; do not assign exact plotted values without underlying data. Figure 9 shows push can recover faster after detection yet deliver fewer responses than pull, attributed to timeout differences in §5.2.

## 3. Interpretation for PDC

A client-held copy is an established comparator, not a novel architecture. In this workload, recovery still needs observations in a geographic region, so possession of state alone cannot supply missing inputs. Neither the network's continuing availability nor survival of backups may be silently assumed for the all-remote-source loss condition in RQ3. Separate time of actual failure, detection, first correct continuation, and restoration of redundancy. Report failures in the denominator; a conditional recovery latency is not the unconditional user-visible disruption. These are interpretive distinctions under existing RQ2/RQ3, not amended evaluation criteria or a new fixture. The prior [Workrs review](2026-12-20-p239-workrs-control-data-ack-boundary.md) separately addresses checkpoint custody. No claim that this paper resolves H2/H3 or demonstrates a defect in its implementation.

Raw observations, exact original source revision, software license, executable artifact and modern compatibility are unverified. No comparator adoption or execution. No new proof, experiment or independent reproduction.
