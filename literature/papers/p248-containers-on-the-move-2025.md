# P248: Containers on the Move: An Experimental Analysis of Container Migration in Kubernetes

- Authors: Rinchen Kolodziejczyk, Anthony Mamaril, Wissem Soussi, Gürkan Gür.
- Venue: IEEE ICC 2025, June 8–12; institutional publication date September 26, 2025.
- DOI: 10.1109/icc52391.2025.11161983 (PDF, institution, DBLP); repository DOI 10.21256/zhaw-34245 is the same work.
- Screened: 2026-12-21 JST.
- Evidence depth: full_text_relevant_sections; relevant PDF text and rendered pages checked.
- Independent reproduction: no.
- Evidence: [matched cost and denominator](../evidence/2026-12-21-p248-kubernetes-migration-matched-cost-and-denominator.md).

Provisional inclusion for RQ2: CRIU-based cross-cluster container checkpoint/restore offers matched image-size and stage-time observations. Comparable image sizes need not imply comparable migration cost; registry preparation, destination start and excluded failures matter. The available source and retained Redis CSV were inspected; no candidate was executed. No approved comparator or PDC validation.

## Sources
- https://digitalcollection.zhaw.ch/server/api/core/bitstreams/0a215d62-b3cc-4221-b58b-165c1b31358e/content
- https://digitalcollection.zhaw.ch/items/9811d5b7-17d2-4158-93c5-ac54b7341f7d
- https://dblp.dagstuhl.de/rec/conf/icc/KolodziejczykMSG25.html
- https://doi.org/10.1109/icc52391.2025.11161983
- https://github.com/RinchenKolo/ContMigration/tree/cc57abba94954a350cfa80fa9b38246133b46c32
