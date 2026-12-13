# P068 — pinned DMTCP runtime version and file-state boundary

Date: 2026-12-14 JST. Milestone ID: 1 (open). Starting revision: `d00385a31ca8928f6a62f035f1386e86a66e665e`. Additional spending: JPY 0. Supplemental upstream artifact inspection for an existing paper, not a runtime experiment.

## Selection and provenance

P068 is Ansel, Arya and Cooperman, DMTCP: Transparent Checkpointing for Cluster Computations and the Desktop, IPDPS 2009, DOI [10.1109/IPDPS.2009.5161063](https://doi.org/10.1109/IPDPS.2009.5161063). See [paper card](../papers/p068-dmtcp-2009.md), [participant boundary](2026-12-10-p068-checkpoint-participant-boundary.md), and [source-version remediation](2026-12-13-p056-conference-version-and-p068-access.md). The latter documents failed retrieval of the MIT final deposit. Rather than repeat that failed path, inspect a fixed modern upstream release to refine the artifact feasibility and semantics boundary. The 2009 experimental methods and evidence category are unchanged. No duplicate paper registration; modern documentation and code are not another paper or an independent replication of the 2009 experiments.

Targeted search strings (2026-12-14): "DMTCP github dmtcp checkpoint restart external files file overwrite restart limitations official FAQ"; "DMTCP github dmtcp releases 3.1.2 license checkpoint restart". Public upstream [release list](https://github.com/dmtcp/dmtcp/releases) and GitHub commit lookup resolve tag v4.2.0 to `f8009ce7b4ad211311ca2f72a929b975e4aa1155` (2026-06-26 UTC). Inspected the following fixed-revision text files through the GitHub connector, not a build or complete dependency audit:

- [NEWS](https://github.com/dmtcp/dmtcp/blob/f8009ce7b4ad211311ca2f72a929b975e4aa1155/NEWS), v4.2.0, v4.1.1, v4.1.0, v4.0.0 entries.
- [COPYING](https://github.com/dmtcp/dmtcp/blob/f8009ce7b4ad211311ca2f72a929b975e4aa1155/COPYING) and [COPYING.LESSER](https://github.com/dmtcp/dmtcp/blob/f8009ce7b4ad211311ca2f72a929b975e4aa1155/COPYING.LESSER), initial license terms.
- [INSTALL.md](https://github.com/dmtcp/dmtcp/blob/f8009ce7b4ad211311ca2f72a929b975e4aa1155/INSTALL.md), prerequisites and build instructions.
- [launch options](https://github.com/dmtcp/dmtcp/blob/f8009ce7b4ad211311ca2f72a929b975e4aa1155/src/dmtcp_launch.cpp#L98-L107) and [FileConnection::refill](https://github.com/dmtcp/dmtcp/blob/f8009ce7b4ad211311ca2f72a929b975e4aa1155/src/plugin/ipc/file/fileconnection.cpp#L288-L389), plus overwrite flag setup near lines 240–250. An initially guessed file path returned 404; actual path resolved from the upstream tree.

## Additional evidence: portability has a version dimension

NEWS says v4.0.0 (2025-06-25) changed the checkpoint image format incompatibly with older releases. This is an explicit upstream compatibility limitation, not a measurement of failure rate. Support for multiple CPU architectures in a release does not imply that an image created on one architecture can be restored on another. Do not conflate release compatibility, OS/ISA compatibility, application dependencies, and semantic state portability.

## Additional evidence: external file state

The launch help describes opt-in open-file content capture and opt-in overwrite of saved files. The refill implementation has distinct branches. If a checkpointed file already exists, permitted overwrite restores the saved version with a backup path; if overwrite is not allowed and the equality check fails, the ordinary-file path asserts, whereas the shared-memory file branch warns. For a non-checkpointed existing regular file that has grown since checkpoint, and was open for append or writing, the code calls truncate to the saved size unless a plugin requests preservation. Thus the absence of the explicit saved-file overwrite option is not a blanket guarantee that no external file can change during restart. This is conditional static code evidence, not proof that every application hits the path, nor that a backup, assertion, or truncation succeeds on every filesystem.

Non-executed illustrative scenario: a process writes to an append-only local file, then a checkpoint is taken; another authorized actor appends valid content afterward. Restart against that same file may truncate the newer suffix if the conditions in the inspected branch apply. Conversely, truncation can be intentional when recovering a private output log. A correct comparison must distinguish private rollback-owned state from shared independently evolving state. Do not run this scenario on valuable data; any later authorized public fixture must use disposable files, approved protocol and actual sandbox preflight.

For RQ2/RQ3, record source/runtime revision, destination compatibility, external resource ownership, version/conflict handling and observable task semantics before comparing transfer size or restart time. A successfully resumed process is not sufficient evidence that a user's later changes or externally accepted actions survived. This is a comparison caution linked to existing H2/H3, not a new hypothesis, formal acceptance criterion, novelty claim or adoption decision. Existing prior-art and participant-boundary records remain intact.

## Feasibility and limitations

Upstream COPYING describes LGPL-3.0-or-later for DMTCP/MTCP, with MIT/BSD dual licensing for include/dmtcp.h. This is an initial source-specific license check, not a complete review of plugins/dependencies or approval to distribute a combined product. INSTALL.md lists ordinary compiler/build dependencies and configure/make/check commands. No source checkout, compilation, installation, test, workload execution, or actual restart was performed; the 2009 paper's conditions are not the current release conditions. No new scientific experiment, independent reproduction, proof, source-depth upgrade, baseline change, or claim of practical improvement. Additional spending JPY 0.
