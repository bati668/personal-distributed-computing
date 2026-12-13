# P050: SkyServe: Serving AI Models across Regions and Clouds with Spot Instances

- Authors: Ziming Mao, Tian Xia, Zhanghao Wu, Wei-Lin Chiang, Tyler Griggs, Romil Bhardwaj, Zongheng Yang, Scott Shenker, Ion Stoica
- Year: 2025
- Publication: EuroSys 2025
- DOI: 10.1145/3689031.3717459
- Evidence depth: `full_text_relevant_sections` (2026-12-13 university-hosted proceedings-formatted copy; previous depth retained in linked historical record)
- Screened: 2026-12-03
- Independently reproduced: no
- Provenance: [review record, entry 3](../evidence/2026-12-03-intercloud-recovery.md)

Author manuscript v2, section 5: simultaneous AWS experiments compare Llama-2-70B/vLLM and OPT-6.7B/SpotServe setups against serving alternatives using Chatbot Arena prompts. Failed requests retry with failure time included. Four experiments span 91–100% and 45–46% spot obtainability in the baseline region. Published abstract reports 43% average cost reduction versus on-demand and P99 latency improvement 2.1x versus other systems (different comparisons). Trace replay includes AWS/GCP and synthetic/real workloads; real end-to-end runs were AWS, not a simultaneous multi-provider deployment. Serving retry is not equivalent to preserving arbitrary user workflow state or externally committed effects; final publisher full text not inspected.

## Sources

- [Source 1](https://doi.org/10.1145/3689031.3717459)
- [Source 2](https://arxiv.org/html/2411.01438v2)
- [Source 3](https://arxiv.org/abs/2411.01438)

## 2026-12-13 follow-up

[Proceedings-copy and artifact audit](../evidence/2026-12-13-p050-proceedings-and-artifact-audit.md): inspected university-hosted PDF with matching proceedings DOI and pages 159–175; ACM-hosted file equivalence unverified. Earlier final-text access limitation is preserved above as historical provenance. No new work or reproduction.
