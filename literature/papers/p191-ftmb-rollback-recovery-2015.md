# P191 — Rollback-Recovery for Middleboxes

- Justine Sherry, Peter Xiang Gao, Soumya Basu, Aurojit Panda, Arvind Krishnamurthy, Christian Maciocco, Maziar Manesh, João Martins, Sylvia Ratnasamy, Luigi Rizzo, Scott Shenker. ACM SIGCOMM 2015, pp. 227–240. DOI: [10.1145/2785956.2787501](https://doi.org/10.1145/2785956.2787501).
- [Author-hosted publication PDF](https://cs.nyu.edu/~apanda/assets/papers/ftmb-final.pdf); [conference record](https://conferences.sigcomm.org/sigcomm/2015/awards.php); [institutional record](https://arpi.unipi.it/handle/11568/762020).
- Accessed 2026-12-11; relevant published sections and figures visually inspected. RQ2/RQ3, distinct work.
- FTMB uses logged dependencies and output gating to recover from a stopped host. Tail latency and post-replay backlog matter beyond median overhead. The external storage/logging boundary is essential, and packet deduplication is not arbitrary API transaction atomicity.
- [Methods, numerical evidence and limitations](../evidence/2026-12-11-p191-replay-tail-and-output-boundary.md). No independent reproduction.
