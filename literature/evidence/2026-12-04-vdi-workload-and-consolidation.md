# VDI workload and consolidation — 2026-12-04

Milestone ID: 1. Starting commit: `59f7a221970ba8f8d29148de823734d4ee89fadc`. Search date: 2026-12-04. Bounded targeted screening, not exhaustive.

## Search and inclusion

Queries: "Chang 10.1155/2013/947234 desktop virtualization cost model full text"; "virtual desktop infrastructure actual usage concurrency measurement desktop virtualization workload traces enterprise VDI academic study concurrent users"; "virtual desktop infrastructure cost benefit actual deployment longitudinal study thin client desktop virtualization academic measured"; "VDI virtual desktop workload characterization traces desktop virtualization users concurrency measurement paper virtual desktop infrastructure"; "virtual desktop infrastructure workload characterization real world traces enterprise virtual desktops storage FAST VDI"; "virtual desktop cloud user session workload measurement virtual desktop infrastructure trace paper simultaneous user". Include distinct peer-reviewed publications with relevant accessible methods; do not count vendor guides, abstract-only leads, or alternate versions. Checked the 78-entry index for identity and DOI.

## 1. P079 — consolidation economics

[Publisher](https://onlinelibrary.wiley.com/doi/10.1155/2013/947234), [DOI](https://doi.org/10.1155/2013/947234). Sections 3–5, Tables 2 and 6. Five hypervisors (ESXi, Hyper-V R2, Proxmox VE, KVM, Xen); Windows PassMark 7.0, Linux UnixBench 5.1.3, and hdparm storage tests. The economic model extrapolates from VMware's calculator and vendor/consultancy density assumptions, applying weighted performance and density ratios. In the equal-weight alpha/beta scenario, the reported cost/performance index is 2.5 for Proxmox VE and 8.3 for ESXi. These are model outputs, not longitudinal measured expenditures or equivalent human task outcomes. Old licenses/hardware, composite-score weights, density assumptions, and security exclusion limit transfer. No current prices or actual benefit realization.

## 2. P080 — DaaS workload

[DOI](https://doi.org/10.1109/IC2E.2015.25), [institutional metadata](https://iris.uniroma3.it/handle/11590/404585), [published PDF](https://www.cse.msstate.edu/wp-content/uploads/2019/11/ic6.pdf). Sections IV–V, Fig. 4 (visually checked PDF page index 4), Table II. Six SME clients of one provider observed March 23–June 22, 2014; initial purchased desktop counts 16, 13, 4, 5, 10, 6. For client 1, the reported client-normalized daily average session-duration metric is below 2.5 hours in about half of observations, and above 5 hours in 25%; normalizing by the maximum client size instead puts half below 1 hour. These are aggregate duration measures, not individual task/session measurements. CPU load (one-minute mean number of active jobs) for the two larger clients is best fitted by a lognormal among compared distributions; storage rates also exhibit long tails. Office automation, single provider, old stack, no memory/network characterization or energy/cost or causal productivity measurement. Fitted distributions are not validated for modern AI workloads.

## 3. P081 — production VDI storage traffic

[DOI](https://doi.org/10.1145/3078468.3078479), [published PDF](https://ftp.pdl.cmu.edu/pub/datasets/cacheDatasets/original/new/systor.pdf). Sections 3, 4, 5, 6; Table 2, Figure 11 and discussion (visually checked PDF page index 7). 28 days in Feb–Mar 2016, 321 designated Windows VMs, 262 connected at least once, six hosts, 10,881 connections and 79.8 TiB FC traffic. All VMs remain powered on. Broker and WMI measurements at 30-second intervals classify active as connected, idle as disconnected. Section 6.1 reports 24.5% of VM-level storage traffic from connected VMs and 75.5% from disconnected VMs. This is a traffic share, not a fraction of avoidable cost, power or CPU. Section 6.2 inspects representative idle activity, including antivirus and OS services. Update storms affected active users; staggering update schedules mitigated storms at the observed deployment. Single production installation, proprietary constraints, older Windows stack, no matched PC or suspended-session intervention. No raw trace analysis performed here.

## Deferred and negative evidence

No longitudinal realized economic benefit comparison or modern endpoint experiment was verified this pass. TeCLA (10.1007/s11042-021-10708-3), Capo (FAST 2011), and the IBM desktop workload study (IPDPS 2010) are leads, not counted. Vendor sizing guides are not counted. Nomad not revisited. See [provisional gap](../research_gaps/2026-12-04-idle-capacity-and-demand-gaps.md).

Three new distinct works, 81 total screened (62 published sections, 19 author/institutional manuscripts). No scientific experiment or independent reproduction.
