# P371 — FaaSnap: FaaS Made Fast Using Snapshot-based VMs

Lixiang Ao, George Porter, Geoffrey M. Voelker. EuroSys 2022, pp. 730–746. DOI [10.1145/3492321.3524270](https://doi.org/10.1145/3492321.3524270). [Author-hosted conference PDF](https://www.sysnet.ucsd.edu/~voelker/pubs/faasnap-eurosys22.pdf); [DBLP](https://dblp.org/rec/conf/eurosys/AoPV22.html). Screened 2027-01-02 JST; RQ2/RQ3.

Relevant sections reviewed. Concurrent loading and host-side page recording make snapshot restoration less sensitive to changes in function input. Section 6.3 varies input sizes and contents; Table 3 illustrates that a faster execution can use a larger loading set. The experiments concern initialized serverless VMs with accessible backing state, not preservation of arbitrary user work after loss of a host. See [source and method record](../evidence/2027-01-02-p371-faasnap-input-shift-boundary.md). No PDC reproduction, comparator adoption, or full artifact license clearance.
