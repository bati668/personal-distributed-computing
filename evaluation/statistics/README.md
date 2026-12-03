# Statistical evaluation

Status: executable descriptive paired analysis for public exploratory observations. No confirmatory effect-size threshold or population sampling design has been approved by this implementation.

## Implemented analysis

[`paired.py`](paired.py) exposes:

```python
paired_summary(pairs, seed=0, resamples=2000, confidence=0.95)
```

`pairs` is a nonempty list of records with a unique `workload_id`, finite numeric `baseline`, and finite numeric `candidate`. Both observations must come from the same workload and outcome definition. The caller is responsible for ensuring this matching and the meaning of each measurement. The function rejects duplicate IDs, nonfinite values, boolean values disguised as numbers, invalid resampling options, and differences outside the floating-point range. Resource limits bound computation; they do not select scientifically favorable observations.

The difference is candidate minus baseline. Its sign does not automatically mean improvement: higher completion may be desirable while higher energy may be undesirable. The report retains every supplied pair, including zero and negative differences, and computes the mean baseline, mean candidate, and mean paired difference.

The bootstrap resamples complete workload pairs with replacement. For each resample it computes the mean paired difference. The reported interval uses the two central percentile endpoints, with linear interpolation between sorted resample means. The seed, number of resamples, confidence parameter, raw pairs, and interpolation rule are all recorded. These parameters define a descriptive calculation; a 0.95 interval is not a newly approved pass/fail threshold.

Tasks and time slots within a workload are not counted as independent experimental units. A synthetic scenario grid, repeated seeds, or related traces do not establish representative independent sampling from real users, devices, or networks. Accordingly the report always records `population_inference_supported: false`, `acceptance_threshold_applied: false`, and `analysis_status: descriptive_exploratory`. One pair or constant differences produce a degenerate interval; this cannot establish general uncertainty or validate a hypothesis. The function performs no hypothesis test, multiplicity correction, outlier exclusion, or optional stopping decision.

## Run and test

From the repository root:

```sh
python3 evaluation/statistics/paired.py PATH_TO_PUBLIC_PAIRS_JSON --seed 17 --resamples 2000
python3 -m unittest evaluation.statistics.test_paired -v
```

The CLI prints JSON and exits with status 1 for invalid input. It refuses paths containing `evaluation/holdout`, including resolved symlink targets, before opening the input. This accidental-access check is not credential separation and cannot identify arbitrary externally stored private data. [`test_paired.py`](test_paired.py) checks known constant differences, preserved losses, seeded reproducibility, degenerate data, finite numerical extremes, duplicate workload IDs, malformed input, and nonfinite measurements.

Before confirmatory experiments, the existing approval process must fix the experimental unit, sampling and randomization, primary outcomes, meaningful effect size, sample-size rationale, uncertainty analysis, exclusions, and multiple-comparison handling. Preserve raw data, seeds, code, failures, and analysis under the corresponding [experiment record](../../experiments/README.md). This helper does not read holdout material or authorize researcher access to it.
