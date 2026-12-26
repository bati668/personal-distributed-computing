# P294 — Alpaca: restart safety versus forward progress

Date: 2026-12-26 JST. Milestone ID: 1 (open). Starting revision: `570378d6e6464a357dbd8255431bb7ae473a9164`. JPY 0. Literature extraction only.

## 1. Source identity and search

Queries (web, 2026-12-26): `durable execution crash recovery workflow`; `intermittent computing Alpaca task based crash recovery OOPSLA 2017`; `intermittent computing DINO programming model power failure task consistency PLDI 2015`. Selected Alpaca because its reboot model complements the previous COMET live-client recovery review. [Conference record](https://2017.splashcon.org/details/splash-2017-OOPSLA/44/Alpaca-Intermittent-Execution-without-Checkpoints); [publication-format PDF](https://kiwanmaeng.com/papers/oopsla17-oopsla54.pdf); [institutional record](https://pure.psu.edu/en/publications/alpaca-intermittent-execution-without-checkpoints/); DOI 10.1145/3133920 printed and corroborated. Read sections 2.2, 4.3, 5.2–5.6, 6, 7.1 and 7.5.2; inspected PDF page images 18, 23 and 24 (one-based). Index title/DOI/author search and evidence filename search found no Alpaca entry. DINO is an uncounted lead, not a second screened paper. No exhaustive retrieval denominator or semantic duplicate audit.

## Method and observations

Alpaca retries tasks using persistent shared data and a recovery-safe publication phase, rather than restoring the volatile stack. Section 4.3 distinguishes failure before publication from failure during it. Sections 5.3–5.4 explicitly limit guarantees: repeated irreversible output must be tolerable; nondeterministic input requires disciplined handling; progress requires a task that fits the available energy. The prototype has no dynamic checkpoint fallback.

Sections 6–7.1: TI MSP430FR5969 development board on continuous power; WISP5 under harvested RF, measured with EDB, reader distance 20 cm. Six applications, compared with Chain and DINO at matched task/input settings. For larger-than-64-bit RSA keys the existing Chain task decomposition could not progress, so common tests used 64 bits. Reported runtime on harvested energy: Alpaca 1.7–7.1x faster than Chain and 1.2–16.6x faster than DINO. Figure 9a normalizes to plain C; 9b to Alpaca, omitting unsafe plain C. No pooled effect calculated; independent repeat counts and raw run-time distributions not established here. Section 7.5.2/Figure 14 shows a task-granularity overhead tradeoff, not a portable numerical threshold.

## PDC interpretation (untested)

Distinguish persistent recoverability from liveness: a task can be safe to retry yet never finish if available execution windows cannot accommodate a commit. A durable record must survive the actual fault domain; retained local NVM in this work is not evidence of recovery after device loss, host migration, or external authority acceptance. Compare with P293's surviving mobile runtime; neither alone establishes PDC task semantics. If later approved, report useful completed work, aborted work, commit cost and noncompletion under disclosed resource windows; do not condition performance solely on completed runs. This is a conceptual diagnostic, not a proposed change to the fixed H3 M0–M2 fixture, acceptance criteria, or baseline. No PDC experiment, reproduction, formal proof, or adoption; H1–H3 unchanged.
