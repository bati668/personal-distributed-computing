# Provisional RQ3 gap: prefix utility and complementary dependencies

2026-12-07 JST. Unresolved; no novelty or promotion. See [source review](../evidence/2026-12-07-rq3-incremental-maximization.md) and [previous framing review](../evidence/2026-12-07-rq3-alf-rapid.md).

Assume equal-size durably received indivisible objects, known in advance, no recomputation, retransmission, or departure warning. For a task requiring a and b, complete-only utility gives F({a})=F({b})=0 and F({a,b})>0: neither subadditivity nor positive beta-accountability is guaranteed.

Illustrative adaptation of P145's introductory flow example: add an independent object c worth 1; task {a,b} worth M>1. With one slot offline optimum is 1; with two it is M. If a deterministic irrevocable ordering starts with c, two-slot OPT/ALG is M; otherwise one-slot OPT/ALG is infinite. Thus no uniform finite deterministic strict competitive ratio over unrestricted M in this simplified model. The obstruction is already known in incremental maximization; not a novel PDC result. No conclusion about randomized policies, warning, unequal sizes, semantic partial credit, bounded value ratios or real workloads. No formal tool or code executed.

A practical distinction, if any, requires actual workload structure: useful prefixes, cached prerequisites, alternative representations or failure information might permit stronger guarantees without hiding preparation costs. Existing algorithms and simple bundle-aware policies remain competing explanations. Compare identical observable semantics, durable writes and costs under approved protocol. H3 unvalidated. No criteria or baseline change.
