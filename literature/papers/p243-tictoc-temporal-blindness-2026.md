# P243: Your LLM Agents are Temporally Blind: The Misalignment Between Tool Use Decisions and Human Time Perception

- Authors: Cheng et al.
- Venue: Findings of ACL 2026, July, pp. 37082–37104.
- DOI: 10.18653/v1/2026.findings-acl.1848
- Screened: 2026-12-21 JST.
- Evidence depth: full_text_relevant_sections (proceedings §§3–4, Appendix B/C and relevant page images).
- Independent reproduction: no.
- Evidence: [clock and scoring boundary](../evidence/2026-12-21-p243-tictoc-clock-and-scoring-boundary.md).

Provisional inclusion for RQ1: elapsed-time cues can change agent decisions to reuse earlier context or refresh it. The synthetic timestamp benchmark measures preference alignment, not physical WAN latency, actual external-effect correctness, or human review time. The 2025 preprint and 2026 proceedings are one evolving work.

## Sources
- https://aclanthology.org/2026.findings-acl.1848/
- https://aclanthology.org/2026.findings-acl.1848.pdf
- https://arxiv.org/abs/2510.23853
- https://github.com/chengez/TicToc/tree/db6352b548c505c322fe8c1b7d7b2a37fca43bd9
- https://huggingface.co/datasets/yizecheng/TicToc
