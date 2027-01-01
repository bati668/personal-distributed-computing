# P354 — Rethinking Process Snapshots for Near-Warm Serverless Cold Starts

Holmes, Dinis, Honcharuk, Belay, Fried. USENIX OSDI 2026, pp. 2007–2025, July 13–15, 2026. DOI unconfirmed; canonical proceedings identity and DBLP key conf/osdi/HolmesDHBF26. Screened 2027-01-01 JST. Published relevant sections and figure images inspected. [Proceedings](https://www.usenix.org/conference/osdi26/presentation/holmes) · [PDF](https://www.usenix.org/system/files/osdi26-holmes.pdf) · [DBLP](https://dblp.org/rec/conf/osdi/HolmesDHBF26).

Relevant to RQ2: optimized process-level snapshot restore challenges novelty and performance claims based merely on avoiding full-VM restore. Local storage and fixed container content are assumptions, not evidence of portable user-state recovery after host loss. See [methods and limitations](../evidence/2027-01-01-p354-spice-snapshot-boundary.md). No independent reproduction or comparator adoption.
