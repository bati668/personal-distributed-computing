# P100: A Scanner Darkly: Protecting User Privacy from Perceptual Applications

- Authors: Jana, Narayanan, Shmatikov
- Year: 2013
- Publication: IEEE Symposium on Security and Privacy 2013, pp. 349–363
- DOI: 10.1109/SP.2013.31
- Evidence depth: `full_text_relevant_sections`
- Screened: 2026-12-04
- Independently reproduced: no
- Provenance: [review record](../evidence/2026-12-04-ar-input-output-boundaries.md)

Sections II and IX, Table III, Figures 10–12. Privileged local server mediates OpenCV calls using opaque references and task-specific privacy transforms; OS isolation and absence of specified side channels assumed. Twenty selected existing OpenCV applications; OpenCV 2.1.0 on Segway RMP-50/ROS Fuerte and/or Core i3 2.40 GHz laptop, 4 GB RAM, Ubuntu 11.10 32-bit. Input was a talking-face benchmark or app-provided sample imagery. Eighteen apps required no substantive modification (some formatting fixes); QR decoder and face recognizer required changes. QR decoding failed at privacy levels above zero; other workloads have accuracy/privacy tradeoffs. Not a representative random sample, modern mobile benchmark, general information-flow proof or adversarial-host evaluation.

## Sources

- https://doi.org/10.1109/SP.2013.31
- https://www.ieee-security.org/TC/SP2013/papers/4977a349.pdf
- https://collaborate.princeton.edu/en/publications/a-scanner-darkly-protecting-user-privacy-from-perceptual-applicat/
