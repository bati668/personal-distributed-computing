# P364 — A WAN-Optimized Live Storage Migration Mechanism toward Virtual Machine Evacuation upon Severe Disasters

- Authors: Takahiro Hirofuchi, Mauricio Tsugawa, Hidemoto Nakada, Tomohiro Kudoh, Satoshi Itoh
- Venue: IEICE Transactions on Information and Systems, E96-D(12), 2663–2674, December 2013.
- DOI: [10.1587/transinf.E96.D.2663](https://doi.org/10.1587/transinf.E96.D.2663). [Publisher](https://www.jstage.jst.go.jp/article/transinf/E96.D/12/E96.D_2663/_article); [indexed publisher PDF](https://www.jstage.jst.go.jp/article/transinf/E96.D/12/E96.D_2663/_pdf#page=7).
- Screened: 2027-01-02 JST. RQ2/H2; primary-source relevant-section text review, PDF image access failed. No independent reproduction.

The paper evaluates xNBD+ with asynchronous disk-block prepositioning and postcopy storage transfer. The real WAN kernel-build example reported whole-VM migration in 39.7 s with prepositioning, 394.0 s without it, and 1590.5 s with contemporary native QEMU storage migration. This is counterevidence to a novelty claim based on short triggered migration alone; preparation and failure assumptions differ. See [method and limitations](../evidence/2027-01-02-p364-wan-prepositioning-cost.md). No comparator adoption, software-license audit or PDC experiment.
