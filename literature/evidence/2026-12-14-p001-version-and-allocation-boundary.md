# P001 — Amoeba source provenance and resource-allocation boundary

Date: 2026-12-14 JST. Milestone ID: 1 (open). Starting revision: `9c0115b04745d4697ad64baf70405973bb6859c3`. Additional spending: JPY 0. Existing work only; no experiment.

## Retrieval and version assessment

Search strings: "Ousterhout Cherenson Douglis Nelson Welch Sprite network operating system 1988 Computer 21 2 23 36 pdf Ousterhout Stanford"; "Experiences with the Amoeba Distributed Operating System 1990 pdf 96281 proceedings Tanenbaum VU". Selected P001 because a new institutional access route appeared and the December 4 review did not distinguish process placement from implemented process migration in detail.

DOI [10.1145/96267.96281](https://doi.org/10.1145/96267.96281), Communications of the ACM 33(12), 46–63 (1990). [VU publication record](https://research.vu.nl/en/publications/experiences-with-the-amoeba-distributed-operating-system-3/) identifies a peer-reviewed article and labels the linked file final published version. [VU PDF](https://research.vu.nl/files/74118928/10988) yielded parsed text: 30 PDF pages including cover, which labels the document version as publisher PDF; the body instead uses manuscript-style numbered pages (29 body pages versus the cited 18 journal pages). Its title and inspected passages agree with the already indexed [Stanford-hosted 29-page manuscript](https://www.scs.stanford.edu/nyu/03sp/sched/amoeba.pdf). VU page renders 0, 1 and 6 failed; alternate VU /ws/files and author-site URLs also failed opening. Stanford manuscript printed pages 6, 22, 23 and 25 rendered successfully. This is an institutional version-label discrepancy, not proof that the institutional metadata is false; exact publisher layout/content equivalence and byte identity remain unverified. Retain current index depth and original P001 DOI, no duplicate count. Link only; do not redistribute the PDF.

## Additional extraction (historical system and retrospective)

- Printed p.23: Amoeba 4.0 did not support process migration despite the authors reporting that supporting mechanisms existed. This is a materially different capability from initial allocation of work to a shared CPU pool (p.3).
- Printed pp.22–23: the earlier interrupt-on-reply asynchronous RPC model was abandoned owing to programming difficulty; unbounded remote-service waiting was another issue. This does not test modern durable asynchronous job workflows.
- Printed p.6: remote-operation return distinguishes execution, nonexecution and unknown outcome; the authors assign recovery of an unknown outcome to the application or runtime. This corroborates, rather than supersedes, the existing [P152/P153 review](2026-12-08-rq2-rq3-output-commit-rpc.md).
- Printed p.25: the reported minimum RPC latency is 1.3 ms between Sun 3/60 user-space processes, throughput nearly 800 kbytes/s; the original proprietary window system was abandoned in favor of X despite the authors' favorable technical assessment. Network security enhancements were not implemented in 4.0 and the authors describe future designs. These are historical observations, not quantified adoption, WAN security, or comparative PDC results.

Existing method conditions (20 MHz 68020 Sun 3/60, 10 Mbps Ethernet) and scope are retained from the [December 4 review](2026-12-04-amoeba-sprite-method-review.md). No sample of modern users, fault-injection success rates, or modern security validation is available from this extraction.

## Interpretation

Resource acquisition and initial placement, live execution relocation, and continued work after resource loss are separate capabilities. Do not classify a pool allocator as a tested migration comparator. For H1, separate asynchronous job delegation from interrupt-driven RPC; the latter's reported programming difficulty is a competing design concern, not a rejection of H1. For H2/H3, preserve the prior distinction between unknown external effects and recoverable local state. These are source-specific comparator boundaries within existing [residual-dependency gap](../research_gaps/2026-12-04-residual-dependency-gaps.md), not a new novelty claim, baseline selection or evaluation change. No PDC experiment, code execution, or independent reproduction.
