# Provisional gap — identifiability of network and execution state

Date: 2026-12-31. Status: candidate methodological limitation, not a novelty or validation claim. Related RQ1/RQ3. Sources: [P348](../papers/p348-bothra-veritas-2023.md), [P347](../papers/p347-alomar-causalsim-2023.md).

Observed task or transfer duration may not uniquely identify latent resource capacity even when a simplified emission model is known. Example, not measured: let T=max(L,S/B), S=1 Mbit, L=1 s. B=2 or 10 Mbit/s both imply T=1 s. For S=10 Mbit, the predicted times are 5 and 1 s respectively. Therefore accurate factual prediction alone cannot establish counterfactual placement accuracy. This toy model is deliberately not a TCP model.

Candidate falsifiable check in a future approved public experiment: construct matched observational traces with different known resource states, evaluate whether reconstructed states or uncertainty ranges cover the distinct outcomes of changed task sizes, and compare against directly controlled resource conditions. Disconfirmation of the concern in a bounded domain would require evidence that the measurements distinguish states relevant to all specified interventions. If scripted outages are already known and exogenous, do not infer them with an HMM unnecessarily. Separate offline reconstruction from online decision inputs; avoid future-information leakage. Existing H3 durability and authoritative completion obligations remain unchanged.

Not a new formal threshold, selected baseline, hypothesis promotion, experiment, or approved protocol.
