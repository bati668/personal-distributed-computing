#!/usr/bin/env python3
"""Descriptive paired bootstrap for public exploratory workload observations."""

from __future__ import annotations

import argparse
import json
import math
import random
import sys
from pathlib import Path
from typing import Any


MAX_PAIRS = 10_000
MAX_RESAMPLES = 100_000
MAX_DRAWS = 20_000_000
MAX_JSON_BYTES = 8 * 1024 * 1024


def _finite_number(value: Any, label: str) -> float:
    if not isinstance(value, (int, float)) or isinstance(value, bool):
        raise ValueError(f"{label} must be a finite number, not a boolean")
    try:
        number = float(value)
    except (OverflowError, ValueError) as exc:
        raise ValueError(f"{label} cannot be represented as a finite float") from exc
    if not math.isfinite(number):
        raise ValueError(f"{label} must be finite")
    return number


def _mean(values: list[float]) -> float:
    try:
        return math.fsum(values) / len(values)
    except OverflowError:
        # Scale only when needed; scaling subnormal observations first can
        # otherwise round all of them to zero.
        return math.fsum(value / len(values) for value in values)


def _percentile(sorted_values: list[float], probability: float) -> float:
    position = probability * (len(sorted_values) - 1)
    lower = math.floor(position)
    upper = math.ceil(position)
    weight = position - lower
    return math.fsum(((1 - weight) * sorted_values[lower], weight * sorted_values[upper]))


def paired_summary(
    pairs: list[dict[str, Any]], *, seed: int = 0, resamples: int = 2000,
    confidence: float = 0.95,
) -> dict[str, Any]:
    """Resample whole workload pairs and preserve all original observations.

    The interval describes this resampling procedure. Generalizing it to a
    population would require a defensible sampling design that this function
    cannot establish. No acceptance threshold or hypothesis test is applied.
    """
    if not isinstance(pairs, list) or not 1 <= len(pairs) <= MAX_PAIRS:
        raise ValueError(f"pairs must contain between 1 and {MAX_PAIRS} workload pairs")
    if not isinstance(seed, int) or isinstance(seed, bool):
        raise ValueError("seed must be an integer, not a boolean")
    if not isinstance(resamples, int) or isinstance(resamples, bool) or not 1 <= resamples <= MAX_RESAMPLES:
        raise ValueError(f"resamples must be an integer in [1, {MAX_RESAMPLES}]")
    if len(pairs) * resamples > MAX_DRAWS:
        raise ValueError(f"requested bootstrap exceeds the {MAX_DRAWS} draw resource bound")
    level = _finite_number(confidence, "confidence")
    if not 0 < level < 1:
        raise ValueError("confidence must be strictly between zero and one")
    normalized: list[dict[str, Any]] = []
    seen: set[str] = set()
    differences: list[float] = []
    for index, pair in enumerate(pairs):
        if not isinstance(pair, dict):
            raise ValueError(f"pairs[{index}] must be an object")
        workload_id = pair.get("workload_id")
        if not isinstance(workload_id, str) or not 0 < len(workload_id) <= 256:
            raise ValueError(f"pairs[{index}].workload_id must be a nonempty string")
        if workload_id in seen:
            raise ValueError(f"duplicate workload_id: {workload_id}")
        seen.add(workload_id)
        baseline = _finite_number(pair.get("baseline"), f"pairs[{index}].baseline")
        candidate = _finite_number(pair.get("candidate"), f"pairs[{index}].candidate")
        difference = candidate - baseline
        if not math.isfinite(difference):
            raise ValueError(f"pairs[{index}] difference exceeds finite float range")
        differences.append(difference)
        normalized.append({"workload_id": workload_id, "baseline": baseline,
                           "candidate": candidate, "difference": difference})
    rng = random.Random(seed)
    n = len(differences)
    means = sorted(_mean([differences[rng.randrange(n)] for _ in range(n)])
                   for _ in range(resamples))
    alpha = (1 - level) / 2
    return {
        "schema_version": 1,
        "analysis_status": "descriptive_exploratory",
        "experimental_unit": "whole workload pair",
        "n_pairs": n,
        "mean_baseline": _mean([pair["baseline"] for pair in normalized]),
        "mean_candidate": _mean([pair["candidate"] for pair in normalized]),
        "mean_difference": _mean(differences),
        "difference_direction": "candidate minus baseline; no improvement direction assumed",
        "bootstrap": {
            "method": "paired percentile bootstrap of mean difference",
            "resamples": resamples, "seed": seed, "confidence": level,
            "interval": [_percentile(means, alpha), _percentile(means, 1 - alpha)],
            "percentile_interpolation": "linear over sorted resample means",
        },
        "pairs": normalized,
        "acceptance_threshold_applied": False,
        "population_inference_supported": False,
        "caveats": [
            "The entire workload pair is resampled; tasks and slots are not independent samples.",
            "A synthetic scenario grid or related seeds do not establish representative independent sampling.",
            "The interval is descriptive for the supplied pairs and does not validate a PDC hypothesis.",
            "With one pair or constant differences the interval is degenerate and cannot establish uncertainty.",
            "Confirmatory analysis requires its approved design, effect size, and uncertainty plan.",
        ],
    }


def public_input_path(path: Path) -> Path:
    """Reject accidental holdout paths; this is not credential isolation."""
    expanded = path.expanduser()
    candidates = (expanded.absolute(), expanded.resolve())
    for candidate in candidates:
        if any(left == "evaluation" and right == "holdout"
               for left, right in zip(candidate.parts, candidate.parts[1:])):
            raise ValueError("public-input CLI refuses evaluation/holdout paths")
    return candidates[1]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pairs", type=Path, help="JSON list of public paired observations")
    parser.add_argument("--seed", type=int, default=0)
    parser.add_argument("--resamples", type=int, default=2000)
    parser.add_argument("--confidence", type=float, default=0.95)
    args = parser.parse_args()
    try:
        with public_input_path(args.pairs).open("rb") as handle:
            raw = handle.read(MAX_JSON_BYTES + 1)
        if len(raw) > MAX_JSON_BYTES:
            raise ValueError(f"input exceeds {MAX_JSON_BYTES} bytes")
        result = paired_summary(json.loads(raw), seed=args.seed, resamples=args.resamples,
                                confidence=args.confidence)
    except (OSError, ValueError, UnicodeError, RecursionError) as exc:
        print(json.dumps({"status": "error", "error": str(exc)}, sort_keys=True))
        return 1
    print(json.dumps(result, indent=2, sort_keys=True, allow_nan=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
