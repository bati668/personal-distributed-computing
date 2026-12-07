# P156 — Memory Efficient CRDTs in Dynamic Environments

- Authors: Jim Bauwens, Elisa Gonzalez Boix.
- Venue: ACM VMIL 2019, pp. 48–57.
- DOI: [10.1145/3358504.3361231](https://doi.org/10.1145/3358504.3361231).
- Access: accepted author manuscript and institutional publication metadata; publisher DOI landing unavailable. Relevant sections reviewed 2026-12-08.
- Method: Operation-based add-wins set; joining replicas and eager causal metadata reclamation.
- Author experiment: Sections 6.1–6.4: Lua 5.1.5, Ubuntu 19.04, i7-6500U, 16 GiB; 2/4/8 replicas; 1,000 adds over 100 distinct elements in the comparison; 10,000 adds and alternating connectivity every 100 adds in the four-node failure test.
- Reported result: Reclamation resumes after reconnection, but memory grows during disconnection. Permanent failure and unexpected departure are left to future work.
- Limits: Not a hard storage bound; no permanent-departure solution, formal verification of join model, mobile energy or task-recovery experiment established by this paper.
- Relevance: RQ3/H3; prior art for log reclamation and intermittent connectivity.
- Reproduction: not performed; artifact license and executability not verified.

Sources: [metadata](https://researchportal.vub.be/en/publications/memory-efficient-crdts-in-dynamic-environments/), [manuscript](https://cris.vub.be/ws/portalfiles/portal/75725375/official_paper_final.pdf), [evidence](../evidence/2026-12-08-rq3-causal-stability-churn.md).
