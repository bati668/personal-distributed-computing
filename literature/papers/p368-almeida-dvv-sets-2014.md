# P368 — Scalable and Accurate Causality Tracking for Eventually Consistent Stores

- Authors: Almeida, Baquero, Gonçalves, Preguiça, Fonte.
- Venue: DAIS 2014, LNCS 8460, pp. 67–81; DOI [10.1007/978-3-662-43352-2_6](https://link.springer.com/chapter/10.1007/978-3-662-43352-2_6).
- Access: free archived manuscript relevant sections and publisher metadata; publisher-byte equivalence not established.
- Method: Dotted Version Vectors and DVV Sets distinguish the new event from its observed causal history without allocating an entry to each client.
- Author evaluation: two equivalent five-node Riak clusters, Erlang integration, two clients alternately perform 50 write/read cycles each on one key. After 100 writes, ordinary server-ID vectors retain 100 siblings, DVV Sets retain two. One scripted workload, not 100 independent samples.
- Limits: durable non-Byzantine servers, single-key semantics, no tested arbitrary server retirement or offline client-only custody; byte and latency measurements not established. Artifact license and executability not verified.
- Relevance: RQ2/H2, RQ3/H3; provisional include. No PDC reproduction or comparator adoption.

[Evidence](../evidence/2027-01-02-p368-client-server-causality-boundary.md).
