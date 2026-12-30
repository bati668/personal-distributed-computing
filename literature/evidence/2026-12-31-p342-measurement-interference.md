# Evidence — measurement contention and scheduling (P342)

Date: 2026-12-31 JST. Starting revision: 80097cc73bb0c41f6db58a9cfe37eec53ad41d23. Milestone ID: 1.

## 1. Search and selection

Query: RIPE Atlas measurement interference 2015. Follow-up to P341 and the RIPE Atlas observation-channel record. Include the IMC paper because it uses controlled measurements relevant to RQ1/RQ3; institutional metadata and author-hosted full paper agree on title and DOI. Prior pinned index has neither DOI nor title/author match. Do not count the related workshop poster or earlier version separately. Source: https://www.nsg.ee.ethz.ch/publications/2015-10-28-quantifying-interferences-between-measurements-on-ripe-atlas-platform-20-500-11850-106616/; https://archive.psg.com/150910.imc2015-holterbach.pdf. PDF text and images of pages 4–6 checked. No publisher download or byte identity check.

## Method and reported outcomes

Sections 3–5 describe experiments with three generations of probes (at least two per version), paired with a node on the same LAN to reduce WAN variation. The authors varied concurrent traceroute workload and measured the associated changes in ping RTT. For the condition with 100 one-off traceroutes and 1.4 ping/s sourced on the probe, Table 2 reports differences between loaded and preceding unloaded periods in RTT median / 95th percentile / standard deviation (ms):
- v1: 1.10 / 7.30 / 16.3.
- v2: 1.20 / 7.70 / 7.40.
- v3: 0.06 / 0.10 / 0.00.

These are differences in statistics, not absolute RTTs. Section 5 reports completion times for 50 one-off traceroutes of up to 6.7 minutes (v2) and 4.5 minutes (v3), and up to 41 minutes for 500 on v3. Further measurements reportedly took over an hour. Faster hardware reduced RTT distortion in the tested conditions but did not remove scheduling delay. Figure 8 concerns request-to-completion, not pure propagation latency.

## Limits and interpretation

Historical 2015 platform, small hardware sample, selected LAN pairs, synthetic concurrent measurement load and descriptive comparisons. No estimate for modern Atlas probes, smartphones, AR, general mobile WAN outages, or PDC task performance. Raw data and tool license were not checked or acquired; no reproduction or candidate execution. The platform's scheduler and end-host overhead are confounders; no universal correction factor can be inferred. See [gap](../research_gaps/2026-12-31-measurement-overhead-confounding.md). No formal criteria change or trace adoption.
