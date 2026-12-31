# P344 follow-up — selection denominator and released code

Date: 2026-12-31 JST. Milestone ID: 1 (Open). Starting revision: 3ec9f35a0cca0ffa25b422ce669ad6d260bffffc. Additional spending: JPY 0.

## Source and retrieval
Queries: "bati668 personal-distributed-computing GitHub"; "MONROE cellular network multi access measurements roads Värmland synchronized rounds 10 ms selection". Primary conference paper (DOI 10.23919/TMA.2018.8506551 as previously recorded): https://dl.ifip.org/db/conf/tma/tma2018/11_tma2018_paper45.pdf, Sections III-C/D and IV, Table I; page images 4 and 5 checked (zero-based pages 3 and 4). Dataset record https://zenodo.org/records/1287752 (DOI 10.5281/zenodo.1287752) schema rechecked. Technical report https://arxiv.org/abs/1805.06814 explicitly extends the same work; do not count again. The related MNM workshop paper uses the same dataset; not registered or fully screened in this iteration.

Newly verified software deposit: https://zenodo.org/records/1313826 (DOI 10.5281/zenodo.1313826), version v1, July 17 2018, lists seven shell/Python client, server and metadata files and CC BY 4.0 in Rights. This is deposit-level license evidence, not a code/dependency audit or adoption. No software executed. No new paper.

## Documentary denominator sensitivity
The authors report 60 one-hour runs, 120 scheduled rounds per run, three operators per protocol per round, yielding 21,600 attempted messages per protocol. The source retains rounds whose starts are within 10 ms. Table I reports retained single-access attempt counts and successful counts. Let N=21600, A=retained attempts, S=successful retained attempts. Conditional success=S/A. Under the explicit assumptions that N counts the same attempt unit, the retained observations are a subset of those attempts, and every excluded attempt has a binary success outcome under the same source definition, the full attempted-population success fraction is partially identified by [S/N, (S+N-A)/N]. This is worst-case arithmetic, not a confidence interval, not an estimate of physical availability, and not a claim that omitted attempts failed.

| Protocol | A | S | N-A | Retained % | Conditional success % | Conditional worst-case full-population bounds % |
|---|---:|---:|---:|---:|---:|---:|
| UDP | 14448 | 13770 | 7152 | 66.89 | 95.31 | 63.75–96.86 |
| TCP | 15009 | 14765 | 6591 | 69.49 | 98.37 | 68.36–98.87 |
| HTTPS | 15387 | 15102 | 6213 | 71.24 | 98.15 | 69.92–98.68 |

These are calculations from published aggregate counts (source Table I, 5.6 KB payload, 6 s client timeout and byte acknowledgment semantics); no raw measurement read or PDC experiment. Excluded share is 28.76–33.11%. Do not interpret this share as missing CSV rows or a physical outage rate. The published table repeats its denominators for multi-access; do not count the three copies as independent outcomes or infer group-level statistics without inspecting actual row semantics. For H1/H3, synchrony-conditioned inclusion may select different conditions than a policy encounters. The direction/magnitude of selection bias is unknown. A later approved public replay must disclose the opportunity denominator, group attempts by round/session, distinguish unavailable outcomes from true failures, and avoid future-derived features. This is a supplement to [the provisional eligibility checklist](../research_gaps/2026-12-31-transaction-trace-eligibility.md), not a new evaluation criterion.

## Access and limitations
Local curl -L --connect-timeout 5 --max-time 20 on https://zenodo.org/records/1287752/files/dataset-op.csv?download=1 failed DNS (exit 6); no CSV, no MD5/SHA-256, no schema or missingness audit of payload. No raw locations/identifiers published. Dataset and software adoption remain pending human approval. Local git ls-remote failed DNS; no checkout in /mnt/data; bwrap not found in PATH. No candidate execution or new sandbox preflight. No change to formal evaluation, baselines, scope or protected directories.
