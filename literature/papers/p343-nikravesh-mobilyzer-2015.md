# P343 — Mobilyzer: An Open Platform for Controllable Mobile Network Measurements

- Authors: Ashkan Nikravesh, Hongyi Yao, Shichang Xu, David Choffnes, Z. Morley Mao.
- Venue: ACM MobiSys 2015, pp. 389–404.
- DOI: 10.1145/2742647.2742670.
- Evidence depth: relevant primary full-text sections inspected, including PDF page images 5, 6, 8 and 9 (one-based); DOI printed on paper and corroborated by DBLP, resolver inaccessible.
- Access date: 2026-12-31 JST.
- Relevance: RQ1/H1 and RQ3/H3; measurement scheduling and selection, radio state, resource budgets, timing provenance. No independent reproduction.

The platform coordinates active measurements on Android with a device-wide scheduler and a global manager. It supports scheduled and conditional requests, and collects contextual device/network observations. Resource limits, preemption and interference can cause postponed or stopped measurements. Controlled experiments distinguish IPC/scheduler overhead from measurement execution and illustrate sensitivity of ping delay to concurrent TCP traffic and initial radio state.

See [source inspection](../evidence/2026-12-31-p343-mobile-measurement-selection.md) and [provisional selection concern](../research_gaps/2026-12-31-resource-conditioned-trace-selection.md). Not evidence of PDC application performance. Archive schema, availability, dataset reuse terms and code license remain unverified; no adoption.
