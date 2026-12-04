# P099: Securing Augmented Reality Output

- Authors: Lebeck, Ruth, Kohno, Roesner
- Year: 2017
- Publication: IEEE Symposium on Security and Privacy 2017, pp. 320–337
- DOI: 10.1109/SP.2017.13
- Evidence depth: `full_text_relevant_sections`
- Screened: 2026-12-04
- Independently reproduced: no
- Provenance: [review record](../evidence/2026-12-04-ar-input-output-boundaries.md)

Sections IV and VI, Table III and Figure 7. Arya mediates visual AR output with a trusted policy module. Unity synthetic scenes (home, office, windshield); no live sensor input. Isolated policy microbenchmark uses 500 overlapping moving objects, each violating the tested policy every frame, 10 s warmup and five 30 s trials per point. Average FPS without policies 51.4 (SD 1.2); movement speed policy P1 51.3 (1.3); inter-object occlusion P10 32.3 (1.8). This isolates policy logic from application communication; it is not end-to-end device latency. Threat model trusts platform and conventional app isolation; policy distribution and nonvisual outputs outside scope; input policy P8 not exercised in case studies because meaningful user interaction was absent. No evidence of actual physical safety or secure remote approval.

## Sources

- https://doi.org/10.1109/SP.2017.13
- https://www.ieee-security.org/TC/SP2017/papers/541.pdf
- https://dblp.org/rec/conf/sp/LebeckRKR17.html
