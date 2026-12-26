# P301 — Adaptive Dynamic Checkpointing for Safe Efficient Intermittent Computing

Kiwan Maeng and Brandon Lucia. OSDI 2018, pp. 129–144. Screened 2026-12-26. DOI not confirmed (publisher BibTeX does not list one; DBLP indicates none); canonical identity is the USENIX proceedings entry, not a mirror. [Publisher](https://www.usenix.org/conference/osdi18/presentation/maeng) · [Proceedings PDF](https://www.usenix.org/system/files/osdi18-maeng.pdf) · [DBLP](https://dblp.dagstuhl.de/rec/conf/osdi/MaengL18.html).

Relevance: RQ2/RQ3, adaptive checkpointing and progress under resource interruption. The compiler marks fine-grained potential recovery points and a runtime timer controls which are actually used; saved state and undo logging protect internal computation. The energy feasibility condition depends on the largest indivisible region fitting the energy buffer. It is not a general proof of termination or cross-host durability.

Evidence depth: published relevant sections, including §§3.1–3.3, 5.1–5.4 and 5.7–5.8; see [method and limitations](../evidence/2026-12-26-p301-chinchilla-progress-cost-boundary.md). This work is not reproduced by PDC. No software adoption or license approval.
