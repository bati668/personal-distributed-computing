# P293 — Recoverable runtime state versus arbitrary application semantics

Date: 2026-12-26 JST. Milestone ID: 1 (open). Starting revision: `95577b994372aa3e1c65340156dea386b6c2b3b0`. Cost: JPY 0. Literature screening only.

## 1. Identity and evidence

Searches: "MAUI code offload correctness"; "MAUI Cuervo 2010 Microsoft research DOI 10.1145/1814433.1814441"; "COMET code offload by migrating execution transparently distributed shared memory USENIX OSDI 2012 fault"; "COMET Gordon Jamshidi 2387890 ACM DL DOI"; exact candidate DOI with COMET. The initial MAUI inspection repeated the topic already covered by [P004](2026-12-19-p004-profiling-policy-overhead.md); no separate evidence credit. Pivot to a distinct omission relevant to the preceding [CloneCloud review](2026-12-26-p011-clonecloud-merge-cost-and-concurrency.md), not count expansion for its own sake. Inclusion: peer-reviewed systems work directly addressing concurrency and recovery. Exclude copies, secondary records, and existing identities as additional works. Index checked for COMET title, author and candidate identifier; only a different Gordon work, Tango (P241), matched the broad author query. Scoped memory/evidence filenames checked; no COMET-specific record located. Exhaustive semantic deduplication not performed.

[USENIX publication](https://www.usenix.org/conference/osdi12/technical-sessions/presentation/gordon); [official proceedings PDF](https://www.usenix.org/system/files/conference/osdi12/osdi12-final-11.pdf); [DBLP](https://dblp.org/rec/conf/osdi/GordonJMMC12). OSDI 2012, pp. 93–106. DOI candidate 10.5555/2387880.2387890 appears in secondary metadata (https://www.rankless.org/hit-papers/10.5555/2387880.2387890); direct DOI resolution failed, and it is not established from the USENIX record, so leave index DOI null. Alternate author PDF is the same work. Sections 3.4, 3.6, 4.6, 5.1–5.3 and 6 inspected in relevant text; PDF pages 8 and 9 (one-based, printed 100–101) visually checked. 

## Published observations

The managed-runtime prototype coordinates concurrent threads through shared-memory updates. Section 4.6 describes client-side recovery by buffering incomplete synchronization or undoing partial updates; the server sends thread stacks with every synchronization. Section 3.6 restricts native routines with unrecoverable hidden state. Prototype supports two endpoints.

Section 5.1: Samsung Captivate, Android 2.3.4/CyanogenMod; Ubuntu 11.10 server, two Xeon X5460 CPUs (8 cores, 3.16 GHz), 16 GB RAM; 802.11g WiFi and commercial 3G; scripted Robotium 3.1 scenarios, five repetitions per benchmark/network. Geometric mean computation speedup for interactive benchmarks: 2.88x WiFi, 1.27x 3G (paper abstract/section 5.3). Table 2 reports 30.9% write-array and 36.7% write-field overhead with heap tracking and scheduling enabled, relative to uninstrumented interpreter. These are separate microbenchmarks, not recovery penalties. User scenarios are scripted rather than sampled from real usage.

## Interpretation and limits

A key counterexample to a novelty claim is that fine-grained, concurrent execution migration with local recovery was already designed in 2012. Receiving a resumable managed stack is not the same as preserving every remote side effect or every unsynchronized unit of progress. The current review did not locate a quantitative fault-injection recovery-time distribution or a durable client-restart evaluation. Do not infer these from normal-path speedup. The benchmark baseline is an interpreter, not optimized whole-VM migration, and no modern hardware or system-wide economic advantage follows.

For RQ2, compare equivalent observable outcomes, including native resources and any recomputation. For RQ3, distinguish recovery with a live client from recovery after loss of both endpoints or client process death. This is a boundary of applicability, not a claim that COMET fails a particular workload. No baseline, license, acceptance threshold, hypothesis status or fixed H3 public fixture changes. No code, experiment, formal proof or independent reproduction. No artifact/license audit.
