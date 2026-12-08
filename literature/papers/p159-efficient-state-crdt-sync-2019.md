# P159 — Efficient Synchronization of State-based CRDTs

- Authors: Vitor Enes, Paulo Sérgio Almeida, Carlos Baquero, João Leitão.
- DOI: [10.1109/ICDE.2019.00022](https://doi.org/10.1109/ICDE.2019.00022).
- Access: publication PDF hosted outside publisher; institutional metadata matched; DOI landing page unavailable. Reviewed 2026-12-08.
- Venue: IEEE ICDE 2019, publication PDF beginning p. 148.
- Method: join decomposition to compute minimal deltas, avoid returning updates to their source (BP), and remove redundant components upon receipt (RR). Algorithm 1, Figure 1 and section V-A/B inspected; PDF images pp. 148 and 152 inspected.
- Author conditions: Emulab Kubernetes cluster; distinct machine per replica, quad-core Xeon 2.4 GHz/12 GB RAM; 15-node partial mesh/tree; 100 updates per replica with one-second synchronization; GCounter/GSet/GMap (1000 keys for GMap). Paper also reports a 50-node Twitter-like application.
- Reported result: Figure 1, growing-set partial mesh, normalized CPU processing time 1.0 full state, 3.9 classic delta, 0.1 improved approach (rounded figure labels). Classic delta can repeatedly send redundant state. These are author measurements, not PDC results.
- Limits: cluster topology/workload specific; no measured mobile energy, permanent host destruction, or external-effect finality in inspected setup. Logical element counts need not equal bytes.
- Relevance: RQ3; optimized delta sync is a comparison family, not an adopted baseline.
- Reproduction: paper links https://github.com/vitorenesduarte/exp; license, exact revision and executability not verified; no code executed.

Sources: [metadata](https://repositorio.inesctec.pt/handle/123456789/10538), [publication PDF](https://vitorenes.org/publication/enes-efficient-synchronization/enes-efficient-synchronization.pdf), [evidence](../evidence/2026-12-08-rq3-delta-state-rejoin.md).
