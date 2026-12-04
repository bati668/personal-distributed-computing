# Plan 9 published-method review — 2026-12-04

Milestone ID: 1. Starting revision: `752182d7eba11473023cbd6d5880cff08bbeb59f`. Existing P007 only; no new distinct paper. Search queries: "Plan 9 from Bell Labs Pike 1995 computing systems paper 8 3 performance 9p namespace CPU server"; "Plan 9 distributed operating system 1995 Pike Presotto Dorward Flandrena Thompson Trickey Winterbottom USENIX computing systems"; "Plan 9 from Bell Labs 1995 DOI computing systems 8 3". Access date: 2026-12-04. Inclusion: existing relevant journal publication; manual and HTML variants are not additional works.

## 1. P007 — Plan 9 from Bell Labs

Pike et al., Computing Systems 8(3), Summer 1995, pp. 221–254. [Publisher issue](https://www.usenix.org/publications/compsystems/computing-systems-1995-1); [published PDF](https://www.usenix.org/legacy/publications/compsystems/1995/sum_pike.pdf). DOI not located in inspected publication metadata; no DOI invented. Evidence depth: full_text_relevant_sections. Inspected published sections on remote execution, administration, performance and limitations; visually checked printed pp. 232, 249, 252.

The cpu command starts a new remote process and makes terminal devices available within its resource namespace. The authors distinguish this from live execution migration: the discussion on p. 252 says reconstruction from login configuration omits subsequent local namespace modifications. Recovery of client state following server failure remained experimental work. Section 6 also identifies the main file server as an availability dependency.

Section 20, Table 2: identical SGI Challenge M hardware (100 MHz MIPS R4400, 1 MB secondary cache), Alef program and compiler; Plan 9 compared with IRIX 5.3. Context switching: 39 vs 150 microseconds; pipe bandwidth: 11678 vs 14545 KB/s. These are local kernel/library microbenchmarks, not WAN task-resumption measurements; repetition counts and uncertainty not specified in the inspected section. Daily use in the authors' laboratory is reported, not a controlled study of adoption or total costs.

Interpretation: namespace equivalence, durable task state, and recovery of live execution are distinct. See [provisional gap](../research_gaps/2026-12-04-namespace-reconstruction-gaps.md). No modern Plan 9 derivative was tested; no PDC experiment or reproduction.
