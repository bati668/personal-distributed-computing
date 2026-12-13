# P092 — notification observation and denominator audit

Date: 2026-12-13 JST. Milestone ID: 1 (open). Starting revision: `5cdb40aeb8d09c35cfdc0a874e5d7f575f333749`. Additional spending: JPY 0. Targeted follow-up, not new discovery or a scientific experiment.

## Provenance and search

Queries: "An In-Situ Study of Mobile Phone Notifications" Pielot 2014 pdf 63.5 notifications response time; "An In-Situ Study of Mobile Phone Notifications" "2628363.2628364" ACM proceedings pdf Pielot. Pielot, Church and de Oliveira, MobileHCI 2014, DOI https://doi.org/10.1145/2628363.2628364. Author copy https://pielot.org/pubs/Pielot2014-MobileHCI-Notifications.pdf (10 PDF pages; visually inspected zero-based pages 3, 4 and 6; text methods and results). DOI redirect and https://dl.acm.org/doi/pdf/10.1145/2628363.2628364 inaccessible this run. Author PDF includes ACM copyright and DOI but exact publisher version remains unconfirmed. Retain index category and do not redistribute PDF. Existing [review](2026-12-04-mobile-notification-field-studies.md) and [adjudication](2026-12-13-m1-relevance-adjudication-p091-p100.md) remain intact.

## Measurement and denominator checks

2013 Android naturalistic study, one week: 15 of 27 starters retained (55.6%), 105 person-days, 97 diary entries (92.4% of 105 possible). The retained logs contain 6,854 filtered events, yielding 65.276 events per person-day (65.3 rounded), consistent with Results and Table 1 but not the abstract's 63.5. Preserve both values; no raw-data reconciliation. Table 1 category counts sum to 6,854. Weekday 5,374/75 person-days = 71.65; weekend 1,480/30 = 49.33. These are pooled descriptive rates, not independent samples or causal contrasts.

PDF page 5 (one-based): first classified viewing route was notification drawer for 4,837 events or direct application opening for 1,966; sum 6,803, leaving 51 of 6,854 (0.74%) unaccounted for by these categories. Do not impute the 51 as unread or failed. Of drawer events, 1,988 continued into app and 2,849 did not (41.1% and 58.9%). The latter is not an ignored or failed-task count. The logging definition marks pending notifications as viewed when opening a drawer or their associated app, not individual verified attention. Actual reply/dismissal was outside the logging scope.

The reported median reception-to-view range includes weekend messenger 3.5 min and weekend email 27.7 min. Diary reports of replying within an hour (roughly 62% messenger, 30% email/social, Results prose) are subjective, not matched timestamps or completed-task outcomes. Do not subtract these estimates from log medians. Ringer mode not randomized; absence of evidence of slower viewing in silent mode is not equivalence or a causal policy result. Repeated events/days cluster within only 15 retained people; missing diaries, compliance filtering, and application filtering limit generalization. No dataset, license, or executable artifact verified.

## RQ1 relevance

Distinguish completion of remote execution, notification receipt, inferred viewing, actual attention, decision, and verified task completion. A PDC asynchronous system might replace network wait with a human review queue, or interrupt other work. Compare task quality and matched network conditions and retain unresolved review events; actual human review effort and time to authoritative completion are not identified by these notification logs. This is a measurement caution for the existing H1, not a new criterion, hypothesis status, or approved protocol. No new indexed paper, experiment, proof, independent reproduction or novelty claim.
