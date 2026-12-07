# P142 — Message Fragmentation in Opportunistic DTNs

Authors: Mikko Pitkänen, Ari Keränen, Jörg Ott. IEEE WoWMoM AOC workshop, 2008, pp. 1–7. DOI: [10.1109/WOWMOM.2008.4594892](https://doi.org/10.1109/WOWMOM.2008.4594892); [TUM peer-reviewed publication metadata](https://portal.fis.tum.de/en/publications/message-fragmentation-in-opportunistic-dtns/).

Access: published paper text hosted by an author, and Aalto's authorized reprint text; sections 3–5 inspected on 2026-12-07. Screenshot attempts failed (author URL inaccessible and Aalto access-denied response). Figures not visually verified.

Method: ONE simulator, six routing protocols, map-based Helsinki and random waypoint mobility, 2 Mbit/s Bluetooth, 100 MB buffer, 120-minute message TTL, 500 KB–5 MB messages, six simulated hours with a 30-minute warm-up. Compares no fragmentation, source fragmentation, reactive fragmentation, and reactive fragmentation at predefined boundaries.

Reported result: reactive fragmentation helps delivery when short contacts constrain connectivity; early fragmentation can hurt delivery if whole-message routes exist. The destination must reconstruct the whole resource; partial application utility is not measured. Lost acknowledgment overlap is excluded in simulation. No PDC execution, independent reproduction, or software license verification.

Relevance: RQ3; transferred fragments and recoverable work are not equivalent. See [evidence](../evidence/2026-12-07-rq3-opportunistic-fragmentation.md).
