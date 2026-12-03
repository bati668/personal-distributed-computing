# Correctness evaluation

Status: executable trace replay for the public exploratory custody simulator. This is not an independent evaluation service, protected holdout evaluation, task-output quality assessment, or validation of H3.

## Implemented contract

[`checks.py`](checks.py) exposes `validate_workload(workload)` and `validate_result(result)`. The latter returns `passed`, a list of `errors`, and an independently reconstructed `derived_summary`; it never trusts the supplied summary as evidence of completion. The checker does not import the simulator or candidate policy.

An input result has integer `schema_version: 1`, policy `remote_only` or `local_fallback`, a workload, a trace, and a summary. The workload identifies an integer seed, unique task IDs with boolean `input_cached` flags, discrete slots with boolean `online` flags, and a nonnegative integer `local_capacity`. Capacity counts locally pending task results; it does not count bytes, input cache storage, energy, or process memory. A task is an abstract, atomic, deterministic computation, not an external side effect.

Each trace event identifies a slot, a task, and one of the following actions:

| Event | Required conditions | State change |
|---|---|---|
| `remote_commit` | Online; task has not completed; no other computation attempt in the slot | Accept the task authoritatively |
| `local_complete` | Offline local fallback; cached input; available local result capacity; task has not completed | Retain a durable local result |
| `reconcile` | Online local fallback; previously pending local result; before the slot's computation attempt | Move local pending result to authoritative acceptance |
| `cache_miss` | Offline local fallback; input not cached; task has not completed | Record a blocked attempt without completion |
| `local_capacity_block` | Offline local fallback; cached input; no local result capacity; task has not completed | Record a blocked attempt without completion |

An online slot may reconcile multiple prior results before one computation attempt. An offline slot permits at most one local attempt, including blocked attempts. Idle slots are legal. The checker enforces event legality and durable custody, but does not require an optimal scheduler, a particular task ordering, or a productive action in every slot. The simulator's policy tests must separately establish its scheduling behavior.

The replay derives all ten fields: `task_count`, `authoritative_count`, `recoverable_count`, `local_pending_count`, `local_completions`, `remote_commits`, `reconciliations`, `local_capacity_blocks`, `cache_misses`, and `peak_local_results`. Recoverable tasks are the union of authoritatively accepted tasks and locally pending durable results. Local completion does not count as authoritative acceptance. Duplicate acceptance, double reconciliation, capacity overflow, unavailable input, invalid ordering, and fabricated summaries are rejected.

The model assumes the carried device and its durable storage survive. It does not establish behavior under device loss, malicious hosts, corrupted task outputs, or arbitrary external effects. The trace format has no loss transition; a claimed implementation that can lose acknowledged data needs a richer model and evaluator before it can be assessed.

## Run and test

From the repository root:

```sh
python3 evaluation/correctness/checks.py PATH_TO_PUBLIC_RESULT_JSON
python3 -m unittest evaluation.correctness.test_checks -v
```

The CLI prints a JSON report and exits with status 1 for invalid input or a rejected trace. It rejects paths containing `evaluation/holdout`, including resolved symlink targets, before opening the input. This prevents accidental use of those paths; it is not a credential or process-isolation boundary and cannot identify arbitrary externally stored private data. Input-size and list-size limits bound evaluator resource use; they are not scientific acceptance thresholds. Tests in [`test_checks.py`](test_checks.py) include deliberately corrupted event traces and summaries, incomplete inputs, boolean/integer confusion, cache failures, capacity failures, duplicate acceptance, and reconciliation ordering.

This infrastructure was implemented under the user's explicit maintenance/implementation authorization. Ordinary research still must not edit protected evaluators in response to a failed candidate. The [existing acceptance criteria](../../ssots/acceptance_criteria.yaml) and [promotion policy](../../harness/policies/promotion.md) remain in force. No holdout content is needed or accessed by this checker.
