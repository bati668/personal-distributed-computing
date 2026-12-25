# P292 — On Build Hermeticity in Bazel-Based Build Systems

Zheng, Adams, Hassan. IEEE Software 42(6), November–December 2025, pp. 55–63. DOI: 10.1109/MS.2024.3472016 (IEEE Computer Society and DBLP corroborate). University-hosted 2024 manuscript text, not authenticated final publisher PDF; page images unavailable. RQ2/RQ3 contextual evidence on hidden host dependencies during environment preparation, not an offline runtime comparison.

- [Publisher metadata](https://www.computer.org/csdl/magazine/so/2025/06/10703127/20JUqvPnreo)
- [Author-group manuscript](https://mcis.cs.queensu.ca/publications/2024/ieeesw-shenyu.pdf#page=1)
- [DBLP](https://dblp.org/rec/journals/software/ZhengAH25.html)
- [Evidence and limitations](../evidence/2026-12-26-p292-bazel-host-dependency-boundary.md)

Authors examined 70 buildable OSS projects with Bazel on Debian 11, tracing approximately 150 million file-related calls; none of these projects was fully hermetic by their operational definition. 2,439 of 11,325 identified dependency-package counts were classified as non-hermetic. Not a random sample, mobile-device test, offline recovery test, or PDC reproduction. No tool or comparator adoption.
