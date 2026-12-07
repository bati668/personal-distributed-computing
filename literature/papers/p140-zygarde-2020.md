# P140 — Zygarde (2020)

Zygarde: Time-Sensitive On-Device Deep Inference and Adaptation on Intermittently-Powered Systems. Islam and Nirjon. PACM IMWUT 4(3), article 82, September 2020. DOI [10.1145/3411808](https://doi.org/10.1145/3411808). Published article text retrieved from a third-party PDF mirror; relevant sections 8.1, 8.4–8.5 and 11.5 inspected; screenshot retrieval failed. Not independently reproduced.

Scope: mandatory/optional inference under fluctuating energy. TI MSP430FR5994, four datasets (MNIST, ESC-10, CIFAR-100, VWW), battery/solar/RF conditions, queue capacity three; EDF and EDF-M comparators. The study distinguishes timely completion from correct inference; optional computation may improve accuracy when energy permits. In the least predictable conditions the benefit relative to EDF-M diminishes. The paper does not guarantee meeting all mandatory deadlines. Retained local state and energy interruptions differ from irreversible source-host loss. Code availability, dependencies and licenses not verified. No execution.

[Detailed evidence](../evidence/2026-12-07-rq3-quality-and-unknown-transfer-capacity.md).
