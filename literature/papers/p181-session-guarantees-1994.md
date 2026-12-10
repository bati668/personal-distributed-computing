# P181 — Session Guarantees for Weakly Consistent Replicated Data

- Authors: Douglas B. Terry, Alan J. Demers, Karin Petersen, Mike J. Spreitzer, Marvin M. Theimer, Brent B. Welch.
- Venue: IEEE PDIS 1994, pp. 140–149.
- DOI: 10.1109/PDIS.1994.331722 (IEEE and DBLP confirmed).
- Original author text: https://pages.cs.wisc.edu/~remzi/Classes/739/Papers/bayou-sessions94.pdf
- Access: 2026-12-10; relevant sections 1–2, 4–8 and PDF pages 6–9 inspected; publisher full-text equivalence unverified.
- Relevance: RQ2/RQ3; continuity of causal/session context across replica changes.
- Method: four selectable session guarantees, dependency sets represented by two version vectors under ordered propagation assumptions.
- Evaluation: definitions, implementation design, application examples and Coda adaptation discussion; no quantitative handoff benchmark identified.
- Limits: may reduce availability, dependency state does not preserve data payload, no general transaction isolation or device-loss recovery guarantee; no independent reproduction.
- Evidence: [session state and device handoff](../evidence/2026-12-10-p181-session-state-and-device-handoff.md).
