# P086 — Local fallback and reconnect-induced pause

Date: 2026-12-15 JST. Milestone ID: 1 (open). Starting revision: 092affe2280e9128fc974aa32af25276f9f45dd6. Additional spending: JPY 0.

## Source and selection

Targeted query: `Kahawai high quality mobile gaming using GPU offload Cuervo 2015 PDF delta encoding local rendering asset bandwidth loss recovery keyframes`. Reopened [Microsoft Research publication](https://www.microsoft.com/en-us/research/publication/kahawai-high-quality-mobile-gaming-using-gpu-offload/) and [ACM-imprinted PDF](https://www.microsoft.com/en-us/research/wp-content/uploads/2019/08/mobi093f-cuervoA.pdf), accessed 2026-12-15. Cuervo et al., ACM MobiSys 2015, DOI https://doi.org/10.1145/2742647.2742657. Examined sections 3.1–3.2 and 5.1–5.2, visually inspected PDF pages 3 and 6 (one-based). Existing identity [P086](../papers/p086-kahawai-2015.md); no additional paper or depth upgrade. Previous [methods review](2026-12-04-mobile-rendering-interaction.md), [adjudication](2026-12-13-m1-relevance-adjudication-p081-p090.md) and [gap record](../research_gaps/2026-12-04-mobile-rendering-interaction-gaps.md) discuss degraded offline play and local dependencies but do not extract the specific synchronous reconnect sequence. Not an exhaustive duplicate-content audit or new systematic search.

## Primary-source evidence

The prototype falls back to local low-detail rendering when disconnected. Section 5.1 (PDF p. 6, paragraph immediately before 5.2) describes reconnecting via the game engine's existing save/restore support: continue until a save is possible, suspend play, upload the saved state, then wait for confirmation of remote restoration before resuming. A background restore without a pause is future work in that paper, not a demonstrated prototype capability. Section 3.2 requires synchronized frame state and enough local GPU throughput; its two collaborative rendering approaches are not a generic thin client.

The prior record identifies a 50-person study, Surface Pro 3 clients, GTX 780 Ti server, 720p, and LAN or emulated 70 ms RTT. These are the paper's interactive evaluation conditions, not a reconnect-duration experiment. No numerical state-transfer size, reconnect-pause distribution, repeated-link-failure results or recovery reliability estimates were extracted from the inspected sections. No claim that the design loses progress or that the authors measured such loss.

## Conditional accounting model (not measured)

Distinguish network reconnection, first continued local work, return of enhanced output and user-blocked time. For a stop-and-restore sequence with a serial upload of S bytes, a constant effective payload rate B bits/s, nonoverlapping remote restore time r, and a final confirmation delay a, the pause P is at least 8S/B + r + a, provided all three occur while execution is suspended. Serialization, queueing, retries and local restart could increase P; overlap or background continuation would require a different model. Waiting for a save point can delay restored enhanced service without necessarily blocking low-detail local interaction.

Illustrative assumptions only: S = 5,000,000 bytes, B = 20,000,000 bit/s, r = 0.5 s, a = 0.05 s give a lower bound of 2.55 s. These values are not Kahawai or PDC measurements, not a scientific acceptance threshold and not an estimated deployment cost. At 5 Mbit/s with the other assumptions fixed, the bound is 8.55 s. The 20 Mbit/s value is only a scenario parameter, not a transfer result inferred from P021.

## PDC relevance and limits

A future matched RQ2/RQ3 comparison could report separately the time to first useful local continuation, time to remote re-enhancement, accumulated blocked time (including attempted reconnects), and recoverable progress if the host or link is lost again. Record whether a save point is required, whether locally acknowledged progress is durable, and whether the remote restored state is from the current version. A stable low-detail interface does not imply that a knowledge-work task is complete, correct, durable, or externally accepted. A local-first comparator must be permitted equivalent background synchronization and carried storage; a freeze-based design is not necessarily the strongest existing baseline. This is a specific evidence-quality follow-up, not a protocol change, selected comparator, new proof, experiment or novelty claim. No independently reproduced evidence. See also [matched comparison matrix](../research_gaps/2026-12-11-rq2-rq3-matched-comparison-matrix.md).
