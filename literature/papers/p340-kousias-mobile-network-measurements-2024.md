# P340 — A Large-Scale Dataset of 4G, NB-IoT, and 5G Non-Standalone Network Measurements

Kousias et al. IEEE Communications Magazine 62(5), 44–49 (May 2024). DOI: 10.1109/MCOM.011.2200707. Accessed 2026-12-31 JST. Relevant to RQ1/RQ3. Institutionally hosted accepted/early version, Sections III–IV and page images 3–5 inspected; publication identity confirmed by Sapienza metadata. Dataset DOI 10.5281/zenodo.8224890 is a companion artifact, not a second paper.

Sources: <https://iris.uniroma1.it/handle/11573/1702273> ; <https://iris.uniroma1.it/retrieve/713757bd-3c46-4b6e-9f21-06711adf797c/Kousias_A%20Large%20Scale_2024.pdf> ; <https://zenodo.org/records/8224890> ; <https://doi.org/10.1109/MCOM.011.2200707>.

Authors report a seven-week campaign (Dec 2020–Jan 2021), two Rome operators, smartphone active measurements in static, walking and driving scenarios. 555 roughly 60-second multi-connection TCP throughput sessions and 1,158 ten-second UDP gaming sessions at 0.1–1 Mbps. The gaming test classified packets not received within 100 ms as lost. Active rows are event-driven; ? means unchanged feature, not a failed probe. Table II describes packet counts and summary delay/variation measures rather than establishing availability of individual packet outcomes. Do not infer physical outage from deadline loss or zero throughput. The old NSA deployment, proprietary test behavior, separate test types and unknown completeness of failed session logs limit transfer to PDC.

Raw CSV, detailed feature file, dataset-specific license and final-version equivalence not verified. No trace adopted, no raw data republished, no reproduction or PDC experiment. See [source and gap analysis](../evidence/2026-12-31-p340-deadline-loss-semantics.md).
