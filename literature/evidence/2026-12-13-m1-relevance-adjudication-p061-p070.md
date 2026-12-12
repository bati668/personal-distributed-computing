# M1 provisional relevance adjudication — P061–P070

Date: 2026-12-13 JST. Milestone ID: 1 (open). Starting main: `b4582d0111ff488e78f79556c69c279caf0c4ec9`. Additional spending: JPY 0.

## Method and provenance

Continue the consecutive screening series from P051–P060. Read the ten indexed paper cards and all five associated 2026-12-04 evidence records (ai-workflow-quality, delegation-and-resumption, cue-reliability-and-llm-latency, checkpoint-and-disaggregated-os, heterogeneous-isa-migration). Use their existing inclusion rule: distinct primary peer-reviewed work with relevant methods; include bounded indirect evidence and explicitly retain counterevidence. This is a researcher provisional adjudication, not independent screening or approval of M1. No exhaustive database search; no new records sought or counted. Targeted reinspection keys: "10.1093/qje/qjae044 Table III Figure VII worker learning outages"; "2604.06183v1 participants latency fidelity"; "LegoOS OSDI 2018 Figure 11 12 14 cache replication" (direct known source URLs, not database queries). Original search strings remain in linked evidence records.

| ID | Disposition / relevance | Method and boundary |
|---|---|---|
| P061 | Provisional include, RQ1 quality-adjusted work | Randomized writing experiment, 453 professionals; no RTT manipulation, fact-sensitive/organization-specific tasks not represented; author manuscript and published metadata only. |
| P062 | Provisional include, RQ1/RQ3 human learning and concurrency | Staggered deployment, 5,172 support workers, agent-month panel; human-led real-time assistant, single firm, nonrandom outages; fresh publisher HTML inspection below. |
| P063 | Provisional include, RQ1 counterevidence | Randomized 758 consultants, GPT-4; tasks inside and outside capability frontier; only one outside-frontier task, no network manipulation. |
| P064 | Provisional include, RQ1/RQ2 human resumption overhead | IDE activity traces of 86 programmers and survey; first-edit lag is not necessarily wasted time, gaps are not randomized interruption. Do not count overlapping 2009 version separately. |
| P065 | Provisional include, RQ1 task overlap and supervision | Within-study comparison of conversation autonomy with arithmetic, 18 dyads; structured conversation, no objective conversational correctness or VDI comparator. |
| P066 | Provisional include, RQ2 reliability of resumption context | Physical sorting interrupted-task study, 114 analyzed; missing cues rather than incorrect cues tested; prior publisher-indexed extracts, not newly accessed in this pass. |
| P067 | Provisional include, RQ1 latency measurement caution | Randomized 2x3 creation/advice and TTFT experiment, 240 analyzed; post-assignment exclusions and subjective outcomes; fresh author HTML below. |
| P068 | Provisional include, RQ2 checkpointing comparator family | Linux cluster checkpoint experiments; forked foreground time omits background persistence, main times omit sync; author text with published metadata. |
| P069 | Provisional include, RQ2/RQ3 granularity and resource cost | Emulated disaggregated components on 40 Gbps InfiniBand, cache and replication sweeps; no mobile-WAN generalization; fresh proceedings PDF below. DOI not listed in official bibliography. |
| P070 | Provisional include, RQ2 cross-ISA portability limitations | Compiler-assisted ARM64/x86-64 migration, benchmark mixes; hardware/policy confounded, network applications excluded, specialized toolchain. Not arbitrary binary portability. |

## Fresh primary source inspection

### P062 — Generative AI at Work (2025), DOI 10.1093/qje/qjae044
Publisher HTML: https://academic.oup.com/qje/article/140/2/889/7990658 . Sections IV.C, V.A Tables II–III and VI.B Figure VII. Preferred estimate 0.301 additional resolutions per hour (clustered SE 0.0329) normalized to the pretreatment mean (about 15.2%). Table III: average handle time -3.746 min (SE 0.369), chats/hour +0.365 (SE 0.0345), resolution rate +0.0132 (SE 0.00882), NPS -0.119 (SE 0.524). The last two estimates are not statistically significant; that is not proof of equivalence. Concurrent chats mean individual chat duration and worker throughput are different outcomes.

Additional observation from VI.B: among previously AI-exposed workers, chat duration was estimated 15–25% shorter during major AI outages than before adoption. Authors caution that outage estimates are noisy and conversation mix may differ. The outage analysis lacks individual-chat resolution data; outages do not necessarily affect all workers, and the underlying support system remains available. This is suggestive of learning, not a local fallback or WAN outage experiment. Human prior exposure, concurrent task capacity, and workload mix are competing explanations for apparent continuity gains in PDC; future protocol candidates should distinguish them. Do not infer an AI system's fault tolerance from a worker's ability to continue unaided.

### P067 — The Impact of Response Latency and Task Type on Human-LLM Interaction and Perception (2026), DOI 10.1145/3772318.3790716
Author HTML: https://arxiv.org/html/2604.06183v1 , Sections 3.3–3.5.1. Of 343 survey finishers, 34 lacked valid logs; 309 had valid logs, six removed for consent/attention/speeding reasons and 63 for median TTFT above 120% of assigned delay; final 240. Thus 63/309 = 20.4% of valid-log participants excluded for fidelity alone. Absolute cutoffs for assigned 2/9/20 seconds were 2.4/10.8/24 seconds. This rule can select differently across conditions and suppress poor-delivery observations; group-specific exclusion rates and intention-to-treat estimates not reconstructed here. The tasks required desktop/laptop and one uninterrupted session. This does not test mobile switching, WAN RTT or noninferiority of objective task quality. Final publisher version not freshly inspected; index unchanged.

### P069 — LegoOS (OSDI 2018), no DOI identified
https://www.usenix.org/system/files/osdi18-shan.pdf , Section 6.2, printed p.81 (zero-index PDF page 13 visually checked). With ~25% of working set cached, TensorFlow and Phoenix took 1.68x and 1.34x the runtime of fully resourced local Linux. Figure 14 and text report 2–23% overhead for memory replication in tested settings. The prototype compared with matched-memory swap alternatives too; fully resourced Linux is a different comparison. Remote memory access and replicated state need explicit network and availability assumptions. No experiment reproduced.

## Outcome and limitations

Ten provisional includes; zero exclusions or deferrals in this ten-card batch. Consecutive adjudication series now covers P001–P070 (70/202). This is not a verified-relevant count for M1 exit. Full index re-read: 202 distinct IDs, 162 populated unique normalized DOI values, evidence_depth counts 157 full_text_relevant_sections and 45 preprint_full_text_relevant_sections_published_metadata. These are existing index labels, not fresh full-text verification of all entries. No duplicate registration, no new work. Source checks of three existing works only; other seven rely on prior records. No scientific experiment, independent reproduction, new formal proof or novelty claim. No changes to hypotheses, comparison protocols, thresholds, or protected paths.
