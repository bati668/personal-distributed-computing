# P295 — DINO: memory consistency versus external-effect custody

Date: 2026-12-26 JST. Milestone ID: 1 (open). Starting revision: `5ab722970cbaf5eb7cedfd7226bebed9df43e8cc`. Additional spending JPY 0. Targeted prior-art inspection and exploratory calculation from published aggregate counts only.

## Retrieval and inclusion

Web queries: "DINO intermittent computing non-idempotent inputs"; "Lucia Ransford DINO PLDI 2015 10.1145/2737924.2737978". [Official PLDI record](https://pldi15.sigplan.org/details/pldi2015-papers/66/A-Simpler-Safer-Programming-and-Execution-Model-for-Intermittent-Systems); [author-hosted proceedings PDF](https://ben.ransford.org/papers/pldi15-dino.pdf), first-page DOI and sections 2–7 inspected, PDF page indices 5, 7, 8 visually inspected (printed pp. 580, 582, 583). Two direct university PDF URLs failed to open in the browser; author copy succeeded. DOI is printed in the proceedings copy; no direct resolver check claimed. Index title/author/DOI and evidence filenames checked; DINO is an uncounted lead in P294, not an existing separate indexed work. The related journal-issue DOI 10.1145/2813885.2737978 surfaced in secondary metadata and is not an extra work. No exhaustive retrieval denominator or full semantic duplicate audit.

## Methods, outcomes and limits

DINO statically marks task boundaries and restores saved volatile context and selected nonvolatile versions after a reboot. It assumes persistent memory survives; it is not a host-loss or cross-device migration protocol. The prototype's runtime does not checkpoint heap data and only checkpoints explicitly tagged globals (section 5.2); whole-program source is needed for its analysis. Section 4.4 includes a paper-level induction argument, not a machine-checked proof by PDC.

Section 6/Table 1 and section 7/Table 2: MSP430FR5969, RF-powered WISP activity recognition (AR), TI development board plus RF harvester for data summarization (DS), and a mechanically powered MIDI interface (MI). AR at 40 cm from RF source, five trials, 10,000 classifications per trial: reported counter-consistency error 6.8% without DINO and 0% with it, runtime ratio 1.8. This is not a classifier-accuracy metric. DS at 60 cm, 2,000 insertions and sort every 20: 3 failures/10 trials without DINO versus 0/11 with DINO, runtime ratio 2.7 (timing against an error-prone baseline, not a matched correct-output comparison). MI generates 10,000 messages per trial in batches of four when successful: 10/10 failures without versus 0/10 with DINO. MI has no meaningful reported timing ratio. Its output goes to a memory region, not a radio or verified external receiver (section 6.3 footnote). No raw traces or trial independence audited. The experiments check structural invariants, not exact replay of sensor samples or external effects. Section 7.2 reports fixed 4 KB checkpoint storage (twice RAM); do not transfer this number to phones.

Section 4.4 explicitly limits its guarantee for irreversible higher-level operations; placing a boundary near such an operation reduces exposure to replay but does not remove it. Consequently memory rollback alone is insufficient for an external service to accept a logical operation once. This corroborates, rather than replaces, the [prior custody crosswalk](2026-12-19-rq2-rq3-pending-effect-custody-crosswalk.md), [idempotency contract review](2026-12-23-rq2-idempotency-namespace-window.md) and [Alpaca review](2026-12-26-p294-alpaca-restart-progress-boundary.md). Input replay/freshness remains a separate question: a later sensor read or model response need not equal the original, even when the data structure is consistent.

## Small-sample sensitivity calculation (not an experiment)

Section 7.1 reports a chi-square p=0.05 for DS. With the printed Table 2 counts (3 failures, 7 nonfailures versus 0 failures, 11 nonfailures), a two-sided Fisher exact test yields approximately 0.09022556 under independent exchangeable trials and fixed margins. Executed locally with Python standard library only:
```python
from math import comb
p = [comb(10,i)*comb(11,3-i)/comb(21,3) for i in range(4)]
print(sum(x for x in p if x <= p[3]+1e-12))
```
Output: 0.09022556390977443. This is a post-hoc sensitivity check on aggregate counts, not a reproduction or a correction to the paper; pairing, trial selection and the original test variant are unverified. It illustrates why an observed zero count or one asymptotic test cannot establish a general reliability guarantee.

## PDC interpretation (untested)

An application may restore its internal document and task state while losing an acknowledgment for an external action; blindly replaying may duplicate it, while skipping may omit it. Require explicit semantics for durable local work, stable input identity (or declared refresh semantics), pending intent and authoritative external results. Treat ambiguous completion as unresolved unless an applicable authority contract resolves it. These are diagnostic distinctions already consistent with H2/H3, not a new acceptance criterion or a change to the fixed H3 M0–M2 public fixture. No candidate adoption, application execution, independent reproduction or formal proof by PDC.
