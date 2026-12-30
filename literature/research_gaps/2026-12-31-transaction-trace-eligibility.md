# Provisional trace eligibility checklist — RQ1/RQ3

Date: 2026-12-31 JST. Milestone ID: 1 (Open). Starting revision: 3f3087c660e4abc1a104d7649cc2248c66f48ebb. Additional spending: JPY 0.

Evidence synthesis of [P338](../evidence/2026-12-31-p338-handover-transport-recovery.md), [P339](../evidence/2026-12-31-p339-network-trace-feasibility.md), [P340](../evidence/2026-12-31-p340-deadline-loss-semantics.md), [P341](../evidence/2026-12-31-p341-probe-connected-missingness.md), [P342](2026-12-31-measurement-overhead-confounding.md), [P343](2026-12-31-resource-conditioned-trace-selection.md), and [P344](../evidence/2026-12-31-p344-monroe-transaction-trace-eligibility.md). This is a documentary screen, not a new evaluation gate or protocol.

| Dimension | Ask before reuse | MONROE 1287752 documentary status |
|---|---|---|
| Identity and rights | Version, attribution, file checksum, code rights | CC BY 4.0 dataset; listed MD5; payload unverified; code rights unknown |
| Measurement semantics | Path capacity vs transport or application outcome | Fixed-size client transaction; not exogenous link bandwidth |
| Failure semantics | Separate timeout, send error, failed ACK, absent observation | Status documented; physical outage not identified |
| Timing and selection | Intended schedule, actual start, reporting, excluded rounds | Schedule described; timestamp/skew fields documented; raw opportunity coverage unknown |
| Context | Endpoint load, protocol, radio, observation overhead | Radio/protocol yes; CPU/battery not listed |
| Dependence | Preserve joint paths, session grouping and temporal correlation | Experiment/bus/interface fields; raw alignment unverified |
| Leakage | No future-derived features in online policy | Best/availability aggregates must be excluded from online predictors |
| Transferability | Match deployment, payload, protocol and outcome semantics | Legacy 3G/LTE, vehicular 5.6 KB upload; not general PDC |

For a later approved replay, keep identical exogenous inputs across methods, distinguish local recoverable work from authoritative acceptance, preserve session-level grouping and report missingness rather than filling it with outages. Correlated samples are not independent. A counterexample to the concern would be complete and correctly aligned opportunity logs with semantics matching the tested workload, or robustness of an approved comparison to defensible alternate missingness models. Do not apply new thresholds, use this as a holdout, or adopt the dataset without approval. No raw data examined.
