# RQ3 — Incremental maximization and prefix utility

2026-12-07 JST. Milestone ID 1 (open). Starting revision 5819868803c01d8e12e0003092b201f2c3ffa7b1. JPY 0. Focused literature review, not a PDC experiment.

Searches: "incremental knapsack unknown interruption incremental maximization sequencing competitive ratio complementary set union knapsack"; "anytime scheduling unknown deadline incremental maximization accountable objectives cardinality knapsack Bernstein Disser Groß". Inclusion: distinct relevant peer-reviewed works with accessible theoretical sections; conference/journal versions counted once. All 144 index identities checked, including ICALP 2017 antecedent. Not exhaustive.

## 1. P145: General bounds for incremental maximization

[Publisher text](https://link.springer.com/article/10.1007/s10107-020-01576-0). [DOI](https://doi.org/10.1007/s10107-020-01576-0). Mathematical Programming 191 (2022), 953–979; online 2020-10-20. ICALP 2017 antecedent counted once. Introduction, Figure 1 discussion, Theorem 1, Corollary 1 and Section 2 opening inspected. All elements known, irrevocable cardinality prefixes compared with a separate optimum for each cardinality. Theorem 1 gives 1+golden ratio (~2.618) for monotone accountable objectives. The introductory flow example already exhibits an unbounded ratio when a high-value path needs multiple elements before yielding value. Optimum computation may be expensive; no practical runtime guarantee. Theoretical result, no empirical experimental conditions applicable to reviewed claims. No code/build audit, PDC measurements or independent reproduction.

## 2. P146: Incremental Maximization for a Broad Class of Objectives

[Publisher text](https://drops.dagstuhl.de/storage/00lipics/lipics-vol351-esa2025/html/LIPIcs.ESA.2025.92/LIPIcs.ESA.2025.92.html). [DOI](https://doi.org/10.4230/LIPIcs.ESA.2025.92). ESA 2025, LIPIcs 351, 92:1–92:13, published 2025-10-01. Section 1 Definition 1, Theorems 2–3; Section 2 scaling algorithm and Theorem 6; Section 3.1 Proposition 8 inspected. For monotone beta-accountable objectives every finite set admits an ordering with prefix value at least beta*i/|S| of full value. Theorem 3 bounds the ratio for monotone subadditive objectives by 2+sqrt(2) (~3.414). Requires stated function assumptions, cardinality rather than byte costs, and access to optimum solutions. Article CC BY 4.0, software license unverified. Theoretical result, no empirical experimental conditions applicable to reviewed claims. No code/build audit, PDC measurements or independent reproduction.

## 3. Implications

All-required dependency utility can violate subadditivity and positive beta-accountability. Existing guarantees cannot be imported unconditionally. See [provisional gap](../research_gaps/2026-12-07-rq3-prefix-utility.md). This is a restatement of known incremental optimization limitations in a PDC setting, not a new theorem. Alternative recovery paths, prepositioning, graded task outputs or warning may change the utility class. Do not replace recoverable task utility with bytes without semantic evidence. No comparator adopted. Next lead: incremental knapsack with fractionally subadditive utility (10.1137/23M1569265; abstract lead only, not counted), randomized/bicriteria models and actual partial recovery semantics.
