# P105: Histrio: a Serverless Actor System

- Authors: Luca De Martini, Giorgio Natale Buttiglieri, Alessandro Margara
- Year: 2025
- DOI: 10.1145/3701717.3730541
- Evidence depth: `preprint_full_text_relevant_sections_published_metadata` (institution-hosted accepted manuscript)
- Screened: 2026-12-05
- Independently reproduced: no
- Provenance: [review record](../evidence/2026-12-05-histrio-authority-boundary.md)

ACM DEBS 2025, pp. 74–85. Stateful actors use transactional persistence and asynchronous messages to survive replacement of function workers. The experiments use AWS Lambda and DynamoDB; this does not demonstrate survival of loss of the persistent storage authority, or offline operation of a carried device. The 2026 journal extension (DOI 10.1016/j.is.2026.102724) adds notification-driven activation and is counted as the same research family conservatively, not as a second indexed work. The journal text explicitly limits its guarantees to the system boundary. No implementation or license adopted.

## Sources

- https://doi.org/10.1145/3701717.3730541
- https://re.public.polimi.it/handle/11311/1296686
- https://re.public.polimi.it/retrieve/9c679ba5-9be2-44d5-8967-90016c3afae9/3701717.3730541.pdf
- https://doi.org/10.1016/j.is.2026.102724
- https://re.public.polimi.it/handle/11311/1313045
