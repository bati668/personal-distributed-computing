# P298 — Mayfly: clock loss, temporal utility and fair comparisons

Date 2026-12-26 JST; Milestone ID 1 (open); starting revision 53dfb83e7466c1f34111c7cd7e994e744a63378f. Cost JPY 0. Literature inspection only.

## 1. Identity, search and selection

Queries: `Mayfly intermittent computing deadlines`; `"Timely Execution on Intermittently Powered Batteryless Sensors" DOI Hester`; `ACM SenSys 2017 Hester Mayfly 3131672.3131673`. Included the conference paper because its explicit expiration and recovery policy bears on RQ2/RQ3; excluded the unrelated browser-hosting product and other homonyms. Checked the 297-row index by normalized title, DOI and Mayfly name; no match. Scoped memory and evidence directory names had no Mayfly match. Not an exhaustive full-text semantic duplicate audit or systematic search denominator.

Sources accessed: [conference paper](https://www.cs.virginia.edu/~bjc8c/class/cs6501-f18/papers/hester17mayfly.pdf), [research group](https://kamoamoa.com/research/intermittent/), DOI printed on PDF p.1: 10.1145/3131672.3131673; direct DOI URL returned an accessibility error. Read §§3.3–3.4, 4.2–4.3, 5.1–5.6; verified images of PDF pp.9–10 (one-based). [P298](../papers/p298-hester-mayfly-2017.md).

## 2. Extracted evidence

The task graph carries developer-declared expiration, sample spacing and collection constraints. Section 4.2 distinguishes recovery with a surviving timekeeper from loss of the timekeeper: the latter discards time-sensitive data whose age cannot be established. Section 3.4.1 explicitly notes starvation under greedy priority ordering. Section 3.4.3 leaves peripheral-state management to the task author.

The setup (§5.1–5.2) uses an 8 MHz WISP/MSP430FR5969, 64 KB FRAM, 2 KB SRAM, external RTC board, RFID energy source and a 25 cm antenna distance for the exercise-recognition traces. The clock board can bridge more than 17 minutes of power failure in the described setup. DINO and Chain are comparators; two applications are exercise recognition (ER) and cold-chain equipment monitoring (CEM).

Table 4 (§5.5): RTC hard reboot 708.5 ms; RTC soft start 144.6 microseconds; full data rollback 23.6 microseconds; single-task rollback 4.6 microseconds. These are component initialization costs, not end-to-end recovery or application completion. Long clock outages were rare in the authors' setup. Table 1 nonvolatile memory (KB): ER 2.9/2.5/4.2; CEM 3.1/4.1/5.8 (Mayfly/Chain/DINO). Thus Mayfly is not uniformly smaller than Chain.

Figs. 8–9 show representative execution traces, not paired trials with a verified common outage sequence or ground-truth classification accuracy. No exact independent repetition count or raw trace dataset was verified. Do not infer a speedup from trace lengths. The §5.6 usability study used 11 students, C first then Mayfly on the same three tasks; order/learning effects and small sample limit causal interpretation (authors acknowledge limitations). It is not an end-user PDC productivity trial.

## 3. Bounded implications, not a new protocol

A carried device can preserve bytes yet lack trustworthy evidence that an input or credential is still timely after a host handoff. A candidate might distinguish a fixed-version immutable input from time-sensitive input with verifiable provenance, and explicitly report inability to establish freshness. Discarding or blocking stale work may reduce apparent throughput but preserve semantics; measure usable results rather than count all attempted or completed tasks as equivalent. A clock-dependent fallback also has costs and may starve work; the paper does not establish progress under arbitrary failures.

This is prior art against novelty based solely on expiration-aware task graphs and selective invalidation. The authors' single-device memory/clock model does not validate cross-host clock trust, network partition handling, external effects, or equivalent knowledge-work completion. A possible comparison would require common task semantics, matched faults, preparation and recovery cost, and accounting for all attempts, including invalidated and unfinished tasks. Not a selected comparator or new acceptance gate. Preserve the existing fixed-version H3 handoff: freshness-sensitive workloads are optional later work, not added to that fixture. H1–H3 remain unvalidated; no new experiment, proof or independent reproduction. No license adoption or code execution.
