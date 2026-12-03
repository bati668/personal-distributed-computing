# Formal reasoning

Status: an executable bounded task-custody model and a corresponding TLA+ source specification are available. Python state exploration has been executed; TLC and Lean have not been executed. There is no unbounded proof or demonstrated simulator-to-model refinement.

- [Lean](lean/README.md): mathematical properties when a precise model makes a proof useful.
- [TLA+](tla/README.md): protocol specifications, state transitions, and failure scenarios when applicable.

## Executable model

[check_custody.py](check_custody.py) explores every reachable state in a configured finite task-custody model. It checks recoverability of acknowledged work, capacity, and idempotent authoritative acceptance, including lost confirmations and repeated submissions. The [model guide](tla/README.md) states the assumptions, state mapping, commands, and negative controls. These properties clarify one narrow part of [H3](../hypotheses/proposed/H3.md); they do not validate H3 or establish a new contribution.

From the repository root:

```sh
python3 formal/check_custody.py --tasks 3 --capacity 2
python3 -m unittest formal.test_custody -v
```

Every artifact must state its hypothesis, model assumptions, checked properties, tool/version, exact command, output, and limits. Proofs about a model do not establish that an implementation conforms to it. Link implementation correspondence and experiments separately. No scientific acceptance threshold is introduced by the finite exploration bounds.
