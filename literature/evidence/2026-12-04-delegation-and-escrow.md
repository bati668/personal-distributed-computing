# Delegation, offline authority and escrow — 2026-12-04

Milestone ID: 1. Starting revision: `4e94e8becfff62e3183ff9f50ca3bf720ea94e3f`. Access date: 2026-12-04. This bounded follow-up to [offline authority](2026-12-04-mobility-and-offline-authority.md) tests competing explanations for RQ2/RQ3, not a novelty claim.

Search strings: "Macaroons cookies with contextual caveats decentralized authorization cloud NDSS 2014 revocation evaluation latency"; "WAVE decentralized authorization OSDI 2019 revocation performance" (official source corrects the venue to USENIX Security); "Extending eventually consistent cloud databases for enforcing numeric invariants bounded counter CRDT 2015 evaluation"; "Exo-leasing escrow synchronization mobile clients commodity storage servers Shrira Tian Terry 2008 DOI evaluation"; exact DOI searches for Macaroons and Bounded Counter. Include peer-reviewed works with traceable identity and accessible relevant method sections; count the longer Bounded Counter technical report and conference publication once. Exclude unsupported claims of current revocation and general external-effect finality.

## 1. P054: Macaroons: Cookies with Contextual Caveats for Decentralized Authorization in the Cloud

NDSS 2014. DOI: 10.14722/ndss.2014.23212. Evidence depth: `full_text_relevant_sections`.

Sections V.E and VII.B: chained MACs permit holders to add restrictions without having the issuer mint a new credential. Third-party conditions may need separate discharge credentials. In a local-network image-sharing prototype, Node.js verification with four conditions added an average 470 microseconds relative to serving files without access checks. This is not an offline mobile benchmark. Expiry, epochs, lists and short-lived discharges still depend on time or authoritative state; delegation does not imply current revocation knowledge.

Sources: [1](https://doi.org/10.14722/ndss.2014.23212), [2](https://research.google/pubs/macaroons-cookies-with-contextual-caveats-for-decentralized-authorization-in-the-cloud/), [3](https://research.chalmers.se/publication/539211/file/539211_Fulltext.pdf). Card: [P054](../papers/p054-macaroons-2014.md).

## 2. P055: WAVE: A Decentralized Authorization Framework with Transitive Delegation

USENIX Security 2019, pp. 1375–1392. DOI: not identified in official citation. Evidence depth: `full_text_relevant_sections`.

Sections 6.1, 8.1–8.4, Tables 1–3: cryptographic transitive delegation with untrusted verifiable storage. Table 2 reports 1.2 ms for one attestation and 3.6 ms for three, versus 0.3 ms for an RSA-signed OAuth2 JWT; these are particular authorization flows, not equivalent offline task benchmarks. Authors used Intel i7-8650U and Raspberry Pi 3 for cryptographic microbenchmarks. Revocation verification normally queries storage; timestamped nonexistence evidence can replace that lookup but cannot reveal a subsequent revocation in isolation. Reported deployment covered over 800 devices in more than 20 buildings; it does not demonstrate personal-work recovery after a disconnected borrowed host disappears.

Sources: [1](https://www.usenix.org/conference/usenixsecurity19/presentation/andersen), [2](https://www.usenix.org/system/files/sec19-andersen.pdf). Card: [P055](../papers/p055-wave-2019.md).

## 3. P056: Extending Eventually Consistent Cloud Databases for Enforcing Numeric Invariants

SRDS 2015, pp. 31–36 (conference year). DOI: 10.1109/SRDS.2015.32. Evidence depth: `preprint_full_text_relevant_sections_published_metadata`.

Author technical report, Sections III–V: bounded counter CRDT partitions decrement rights, permitting local updates within the allocation. A network partition prevents transfer of rights across the partition. Evaluation used three AWS regions with three m1.large server and three client machines per region; Riak 2.0; single-counter runs lasted two minutes with 20% increments and 80% decrements. Client middleware throughput was approximately threefold the particular single-site strong-consistency comparison; batching and topology affect results. The report includes one additional author, Mahsa Najafzadeh, relative to the six-page published version; the published version was not inspected, and only one work is counted. Numeric bounds under cooperative replicas do not imply authorization freshness, resistance to a malicious host, or arbitrary external-effect semantics.

Sources: [1](https://doi.org/10.1109/SRDS.2015.32), [2](https://novaresearch.unl.pt/en/publications/extending-eventually-consistent-cloud-databases-for-enforcing-num/), [3](https://arxiv.org/abs/1503.09052), [4](https://asc.di.fct.unl.pt/~nmp/pubs/tr-corr-1-2015.pdf). Card: [P056](../papers/p056-bounded-counter-2015.md).

## 4. P057: Exo-Leasing: Escrow Synchronization for Mobile Clients of Commodity Storage Servers

Middleware 2008, LNCS 5346, pp. 42–61. DOI: 10.1007/978-3-540-89856-6_3. Evidence depth: `full_text_relevant_sections`.

Sections 2, 5–6: mobile clients can reserve divisible resources before disconnecting, share some reservations with a nearby disconnected collaborator, and validate tentative operations; permanent commit still involves the storage system and lease expiry matters. MobileBuddy evaluation used one server and two clients, 850 MHz Pentium III PCs, 256 MB RAM, Red Hat 9, three warm-cache trials per reported average. The modified OO7 workload accessed 72,182 objects per transaction. Authors report 9% tentative-check penalty in an insufficient-lease case, with a worst-case 62 ms extra for a full scan; reconciliation also has costs. No arbitrary operation, adversarial-host resistance, or modern smartphone performance is established.

Sources: [1](https://doi.org/10.1007/978-3-540-89856-6_3), [2](https://scholarworks.brandeis.edu/esploro/outputs/conferencePaper/Exo-Leasing-Escrow-Synchronization-for-Mobile-Clients/9924140717501921), [3](https://opendl.ifip-tc6.org/db/conf/middleware/middleware2008/ShriraTT08.pdf). Card: [P057](../papers/p057-exo-leasing-2008.md).


## Synthesis and limitations

Authorization scope, freshness, preallocated resource rights and external acceptance are distinct. Existing delegated credentials and escrow already cover many apparently novel features. In a cooperative bounded-counter setting, a local replica can safely consume a preallocated quantity, but no generic cryptographic credential alone establishes that a remote service has accepted an operation. A partition may exhaust rights; leases may expire; a compromised or rolled-back host may violate the assumed local accounting. Do not treat these different trust models as equivalent. See [candidate gap](../research_gaps/2026-12-04-delegation-and-escrow-gaps.md). No code, formal proof or PDC experiment was executed. No baseline adopted.
