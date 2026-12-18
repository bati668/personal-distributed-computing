# P233 — Garbage Collection in a Causal Message Logging Protocol

Chung, Yu and Park. HPCC 2005, LNCS 3726, pp. 123–132. DOI [10.1007/11557654_18](https://link.springer.com/chapter/10.1007/11557654_18). Conference peer review is described in the proceedings preface.

Screened: 2026-12-19 JST. Relevant published-format text excerpts inspected via a third-party indexed proceedings copy; page-image retrieval failed and copy byte identity/license not verified. Publisher metadata confirmed; no purchase. See [evidence](../evidence/2026-12-19-p233-lazy-gc-knowledge-lag.md).

Relevance: RQ2/RQ3, separate reclamation of message payload and event-order metadata. The work gives deletion rules based on checkpoints and a modified antecedence graph (MAG), with checkpoint knowledge carried on existing messages. The illustrative three-process history and author proofs are not a benchmark; no quantitative runtime/storage measurement established in the inspected chapter. Delayed reclamation and larger messages are explicit limitations. The source's stable-storage recovery premise is not a guarantee against permanent loss of the storage domain.

Identity: canonical title and DOI absent from the 232-entry starting index; a related 2001 Korean journal entry was located in the institutional bibliography but its relationship is not fully resolved; not separately counted. No code/data acquired, reproduction, PDC validation or baseline adoption.
