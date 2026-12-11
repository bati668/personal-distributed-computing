# P189 — Intelligent Mobile Handover Prediction for Zero Downtime Edge Application Mobility

- Authors: Uniyal et al. (University of Bristol and Samsung R&D Institute UK).
- Venue: IEEE GLOBECOM 2021; institutional record gives publication date 2022-02-02. Conference year used for index identity.
- DOI: [10.1109/GLOBECOM46510.2021.9685282](https://doi.org/10.1109/GLOBECOM46510.2021.9685282).
- Sources: [institutional metadata](https://research-information.bris.ac.uk/en/publications/intelligent-mobile-handover-prediction-for-zero-downtime-edge-app/); [peer-reviewed accepted manuscript](https://research-information.bris.ac.uk/ws/files/360455962/Globecom_2021_Mobility_Prediction_Camera_ready_version_.pdf).
- Accessed: 2026-12-11. Relevant full-text sections inspected in accepted manuscript, not publisher version. RQ2/RQ3; distinct from P188.
- Method: predict radio signal strength from historical samples, then classify future serving cell. Simulation and two-cell outdoor radio testbed validation; four-cell scalability simulation.
- Evidence: 300 synthetic trajectories (200 training, 100 validation), 2/8/16-second forecast horizons, 10 testbed validation repeats for signal regression. Serving-cell F1 is a predictor metric, not a service-continuity result.
- Limits: event-conditioned recall, deadline success, application downtime and cost under the predictor not established. No raw data/code license or independent reproduction verified.
- [Source audit](../evidence/2026-12-11-p189-cell-prediction-vs-service-continuity.md).
