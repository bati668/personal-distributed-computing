# RQ1 — cross-host clock uncertainty and latency-contrast identifiability

Date: 2026-12-21 JST. Milestone ID: 1 (open). Starting revision: `210ef30b338332f0b77676dfa4df0eba350ffed7`. Additional spending JPY 0. Targeted standards review and deterministic algebraic examples, not a scientific experiment, independent reproduction, new method, adopted tool or acceptance criterion.

## Search and provenance

Queries used on 2026-12-21: "RFC 7679 one way delay clock synchronization uncertainty wire time calibration"; "RFC 5905 NTP offset delay four timestamps asymmetry RFC 8915"; "Huygens clock synchronization data center network asymmetry NSDI 2018 clock synchronization"; "Linux clock_gettime CLOCK_MONOTONIC CLOCK_BOOTTIME suspend man pages"; "RFC NTP network asymmetry offset error delay difference one way delay clock synchronization chrony asymmetry official". Include official standards for timestamp semantics and uncertainty and the Linux API reference; this is a known-item technical audit, not a systematic search. [Huygens (NSDI 2018)](https://www.usenix.org/conference/nsdi18/presentation/geng) surfaced as a peer-reviewed adjacent clock-synchronization lead; abstract inspected, not full-method screened or counted. No experiment or software adoption from these sources. RFC identifiers are canonical technical-document identities, not new peer-reviewed paper IDs.

Read the previous [TeCLAe dual-agent review](2026-12-16-rq1-teclae-dual-agent-access-and-clock-boundary.md), [RTT comparison](2026-12-21-p082-p220-rtt-ratio-and-region-confounding.md), [matched latency crosswalk](2026-12-21-rq1-matched-latency-outcome-crosswalk.md), [emulator timing](2026-12-20-p067-latency-emulator-timing-boundaries.md), [notification timing](2026-12-17-p093-notification-clock-and-forced-response.md), [lease clocks](2026-12-09-lease-clock-session-boundaries.md), [AsyncTool](2026-12-21-p242-asynctool-clock-and-quality.md), and [CPU accounting](2026-12-21-rq1-perfetto-loss-cpu-accounting.md). TeCLAe record already derives cancellation of a constant offset in round-trip residuals. This follow-up adds a concrete four-timestamp observational equivalence example, a four-cell contrast uncertainty bound and suspend-sensitive endpoint semantics. No claim of exhaustive duplicate audit of all historical prose.

## Primary sources

- [RFC 7679](https://www.rfc-editor.org/rfc/rfc7679.html), January 2016, sections 3.6–3.8, particularly 3.7.1–3.7.3: one-way packet delay requires accounting for relative synchronization uncertainty, clock resolution and software-versus-wire timestamp differences. The reported calibration interval with 95% coverage is not a deterministic bound or a simultaneous four-cell interval. A packet metric is not a human-visible task metric.
- [RFC 5905](https://www.rfc-editor.org/rfc/rfc5905.html), June 2010, section 8, DOI 10.17487/RFC5905: the four-timestamp offset and round-trip delay formulas. [RFC 9769](https://www.rfc-editor.org/rfc/rfc9769.html), May 2025, sections 1–2, updates RFC 5905 with interleaved modes that convey a previous transmission's more accurate timestamp. Timestamp position asymmetry matters even before considering path delay asymmetry.
- [RFC 10030](https://www.rfc-editor.org/rfc/rfc10030.html), August 2026, sections 1, 3 and 5: NTP encapsulation in PTP can use compatible NIC hardware timestamping and one-step end-to-end transparent-clock corrections. The correction uses both directions; root delay is not reduced by this network correction, and correction fields are not authenticated. The source does not imply that arbitrary phone/WAN paths have compatible equipment or zero residual asymmetry. No PTP network, NIC capability, daemon version, binary, dependency license or live synchronization checked.
- [Linux clock_gettime(2), man-pages 6.20](https://man7.org/linux/man-pages/man2/clock_gettime.2.html): Linux CLOCK_MONOTONIC excludes suspend and is frequency-adjusted; CLOCK_BOOTTIME includes suspend. Neither creates a shared origin across independent boots or hosts. API semantics, not measurements on AR hardware, mobile OSes or this host.

## 1. A round trip does not identify the individual directions

In an ideal request/response with constant server-minus-client clock offset b, equal clock rates, exact event matching and no timestamp noise, let f,r >= 0 denote forward/reverse delays and s the server residence time. From observed stamps T1,T2,T3,T4 (client send, server receive, server send, client receive), set x=T2-T1=f+b and y=T4-T3=r-b. Then s=T3-T2, R=x+y=f+r, and the RFC 5905 offset estimator is (x-y)/2=b+(f-r)/2. Asymmetry therefore contaminates a single exchange's offset estimate. Nonnegative delays alone give -y <= b <= x and 0 <= f <= R. With an independently justified asymmetry bound |f-r| <= a, one obtains |estimated b-b| <= a/2, not a guaranteed bound inferred from RTT alone.

Fictional timestamps in milliseconds: (0,40,50,90). All three worlds below have exactly the same observed stamps, server residence 10 ms, round-trip transport 80 ms and estimated offset 0 ms.

| World | True b (ms) | Forward f (ms) | Reverse r (ms) |
|---|---:|---:|---:|
| Symmetric | 0 | 40 | 40 |
| Reverse-heavy | +30 | 10 | 70 |
| Forward-heavy | -30 | 70 | 10 |

The inferred 40/40 split is only one admissible world. Additional observations or assumptions are needed to identify component delays. This is a hand-derived counterexample under the stated idealization, not a defect report about NTP or TeCLAe. Multi-sample NTP filtering and network corrections may improve estimates; none was executed here.

## 2. Matched latency contrast with bounded measurement error

For a common quality-checked workload, define D=(A_high-A_low)-(I_high-I_low), where A and I are asynchronous and interactive modes and the four cell values denote the same endpoint estimand. If each measured value differs from its true value by at most E_cell, the triangle inequality gives |D_measured-D_true| <= sum(E_cell). This is a worst-case deterministic bound conditional on simultaneous valid cell bounds; it is not a statistical confidence interval. Constant shared additive bias cancels from the appropriate differences; varying route, clock domain, suspension or timestamp boundary can invalidate that cancellation.

Fictional example, observed contrast -12 ms (negative favors asynchronous on this latency-penalty definition). Four independent-of-sign error bounds of 5 ms each allow true contrast [-32,+8] ms, so its sign is not identified. With four deterministic bounds of 2 ms, the corresponding interval is [-20,-4] ms. These values are examples, not thresholds or actual calibration. Correlated or random calibration error and sampling uncertainty require separate analysis; a per-measurement 95% interval cannot simply be promoted into joint certainty. This does not change the approved evaluation criteria, workload or horizon.

## 3. Prefer appropriate endpoint clocks before decomposing the network

For user-visible time until quality acceptance observed at one continuously identifiable client, use a same-clock elapsed measurement with explicit suspend semantics and retained failed tasks. Measure human blocked intervals separately; neither delivery nor task completion proves attention. A same-clock result avoids constant cross-host offset, not frequency errors, reboot, device switching or missing observations. In a hypothetical 60-second elapsed interval with 50 seconds of Linux suspend, CLOCK_MONOTONIC may report 10 seconds of elapsed running time while CLOCK_BOOTTIME reports 60 seconds, assuming ideal rates and no reboot. Neither alone measures human engagement. For cross-host spans, preserve clock domain/boot-session identity (without publishing device identifiers), timestamp boundary, calibration age and error model, matched event IDs, suspend semantics and missingness. Do not fabricate a clock alignment after loss of observation.

The RQ1 implication is to avoid claiming a component-level advantage when plausible measurement uncertainty includes reversal, and to retain quality-checked end-to-end endpoints even if internal decomposition is unresolved. No requirement added to the H3 fixed-version protocol. No timing implementation, source-code execution, live packet probe, sampling, formal-tool proof or empirical validation. No major result to publish.
