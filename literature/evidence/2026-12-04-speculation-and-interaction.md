# Speculation and interactive analysis — 2026-12-04

Milestone ID: 1. Starting revision: `55b054b6bcf5ce99465461c82cb9165cc722eb88`. Source access date: 2026-12-04. Bounded targeted search, not an exhaustive systematic review. Inclusion: distinct published primary research with relevant method/result text accessible, pertinent to RQ1 or RQ2. Deduplication against 86 indexed works by canonical title and DOI (where present); no metadata-only lead or alternate version counted.

## Search queries

- optimistic user interface latency hiding distributed application speculative execution user interface remote display research paper
- asynchronous task execution user interface latency interactive system human computer interaction study progress parallel tasks waiting latency paper
- Outatime speculative execution cloud gaming microsoft research paper latency
- The Effects of Interactive Latency on Exploratory Visual Analysis Liu Heer full text pdf DOI 2014
- Lange Dinda Rossoff experiences with client based speculative remote display USENIX 2008 DOI

## 1. P087 — Experiences With Client-based Speculative Remote Display

[Proceedings](https://www.usenix.org/legacy/event/usenix08/tech/lange.html); [published HTML](https://static.usenix.org/events/usenix08/tech/full_papers/lange/lange_html/index.html). Sections 1, 4, 5.1–5.6 and 6 reviewed. DOI not confirmed. Markov prediction applies prospective screen events client-side, repairs them when authoritative updates differ. The VNC prototype uses spare client cycles; RDP traces were analyzed, not a deployed RDP predictive client. Six Victoria and seven Northwestern students tested three of four emulated network conditions each. Three five-minute scenarios per application; 100 MB cache and 2,000 predictor states. Users rated comfort, responsiveness and display errors. Most considered artifacts acceptable, but responsiveness ratings varied. Small student sample, heterogeneous testbeds, few predictions because of VNC predictability and model resets; document completion was not required. Therefore not a measured equivalent-quality task-completion advantage. This is an existing non-generative latency-hiding technique.

## 2. P088 — The Effects of Interactive Latency on Exploratory Visual Analysis

[Author institutional record](https://idl.uw.edu/papers/latency); [PDF](https://idl.cs.washington.edu/files/2014-Latency-InfoVis.pdf); [bibliography](https://pubmed.ncbi.nlm.nih.gov/26356926/). DOI 10.1109/TVCG.2014.2346452. Sections 3–4 and abstract reviewed (PDF page 4 inspected visually). Sixteen participants with data-analysis experience, 32 sessions, counterbalanced order and datasets. Added 500 ms for querying operations in one condition; selected purely local operations unchanged. Debouncing can drop redundant events. Table 2: brush/select 20→520 ms, pan 100→600 ms, zoom 1000→1500 ms. Mixed-effects analysis found less activity and reduced coverage; session duration not significantly different. Initial high latency also affected later low-latency performance according to authors. Open-ended analysis and two datasets limit generalization; participants were not required to verify insights. No AI or network-specific causal claim.

## 3. P089 — Distributed Speculative Execution for Resilient Cloud Applications

[Official proceedings](https://www.usenix.org/conference/osdi26/presentation/li-tianyu); [published PDF](https://www.usenix.org/system/files/osdi26-li-tianyu.pdf). Sections 5–6 and artifact appendix inspected, PDF page 12 visually reviewed. Paper DOI not confirmed; archive DOI 10.5281/zenodo.20059348 is separate. libDSE tracks dependencies and delays persistence until needed; rollback/replay repairs failures. An external irreversible operation requires a barrier until upstream dependencies commit. Evaluation uses Azure AKS, ten D8s_v3 nodes with premium SSDs, default 10 ms group commit; 120-second workloads, travel reservation chain at 10 workflows/s in latency test. Authors report roughly order-of-magnitude gains for long persistence-bound workflows against non-speculative approaches; speculation-disabled comparator helps isolate mechanism. Travel reservation benchmark excludes reads; Temporal uses a different persistence stack. No user interaction, mobile disconnection, or device transfer measurements. Artifact listed with raw data; license and build not checked, not adopted or executed. Exact cloud reproduction conflicts with current zero-budget constraints.

## Deferred leads and synthesis

Outatime technical report (2014) surfaced again; peer-reviewed identity/version and methods not reconciled in this pass, excluded. Server-centric speculative display updating (DOI 10.1016/j.jnca.2013.12.003) surfaced but method not extracted, excluded. The three works distinguish provisional UI feedback, human behavior under delay, and durable execution latency. They constrain novelty and motivate comparison candidates; they do not establish H1–H3. No new experiment or independent reproduction. Expected count 89 after indexing (70 published text, 19 author manuscripts). See [gap candidates](../research_gaps/2026-12-04-speculation-and-interaction-gaps.md).
