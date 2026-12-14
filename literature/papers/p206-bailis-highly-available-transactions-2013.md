# P206 — Highly Available Transactions: Virtues and Limitations

Bailis, Davidson, Fekete, Ghodsi, Hellerstein, Stoica. PVLDB 7(3), 181–192 (2013; presented at VLDB 2014). DOI: [10.14778/2732232.2732237](https://doi.org/10.14778/2732232.2732237). [Published paper](https://www.vldb.org/pvldb/vol7/p181-bailis.pdf), relevant sections and PDF page images inspected; access 2026-12-15 JST. Relevant to RQ2/RQ3.

The study classifies transactional isolation and session guarantees under partitions. Read-your-writes and causal consistency require sticky availability in its model. Monotonic atomic view (MAV) can provide transactional visibility without blocking on replica coordination, at the expense of delayed visibility and metadata. The prototype uses YCSB, eight operations per transaction, 100,000 keys, 1 KB values, five EC2 servers per cluster and 180 seconds per configuration. The reported comparison is not mobile handoff or application completion evidence. Existing session guarantees (P181) already cover dependency-frontier versus payload limitations; this paper adds transaction-level visibility and quantitative overhead context. No software adoption, independent reproduction or PDC experiment.

[Evidence](../evidence/2026-12-15-p206-sticky-availability-and-mav.md).
