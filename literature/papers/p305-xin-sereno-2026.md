# P305 — Inference in the Shadows: Taming Memory Bandwidth Contention in Mobile LLM Inference with Sereno

- Authors: Tong Xin, Xinrui Shi, Mingkai Dong, Zeyu Mi.
- Venue: OSDI 2026, pp. 2299–2318.
- DOI: not located in reviewed publisher metadata.
- Access: [publisher record](https://www.usenix.org/conference/osdi26/presentation/xin), [proceedings PDF](https://www.usenix.org/system/files/osdi26-xin.pdf); relevant sections and selected page images reviewed 2026-12-27.
- Relevance: RQ1 and RQ3, endpoint shared-memory contention during background inference.
- Method: commercial Snapdragon phones, one foreground app at a time, fixed interaction sequences, compared inference frameworks and scheduling policies; 15-prompt main protocol with trimmed means.
- Limitations: hardware-specific, no AR/WAN or human task completion experiment; output accuracy not evaluated; no independently reproduced result or verified artifact license.
- [Evidence](../evidence/2026-12-27-p305-sereno-memory-bandwidth-interference.md).
- Inclusion: one screened work, not milestone closure or PDC validation.