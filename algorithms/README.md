# Candidate algorithms

Status: [local_fallback.py](local_fallback.py) implements an exploratory policy for the public task-custody model associated with [H3](../hypotheses/proposed/H3.md). It uses preloaded inputs and reliable carried storage during WAN outages, and follows the remote fixture when online. It is an original toy implementation of established offline-computing ideas, not a novel method or a deployed device client.

The candidate assumes one-slot task completion and cost-free reconciliation, so it cannot support end-to-end performance or resource-efficiency claims. The [simulator description](../simulator/README.md) defines all assumptions and event semantics. Arbitrary untrusted candidate programs must use the [mandatory sandbox interface](../harness/orchestration/sandbox_runtime.md), which currently fails closed on this host.

Associate each future implementation with a [proposed hypothesis](../hypotheses/proposed/README.md), explicit assumptions, source provenance, and its allowed inputs/outputs. Keep candidate code separate from protected evaluators and baseline implementations. Record revisions and all executed comparisons in [experiments](../experiments/README.md).
