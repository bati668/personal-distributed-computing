# Foundational literature screening — 2026-12-03

Milestone ID: 1
Status: preliminary screening; no independent experiments.

Search queries: Amoeba distributed operating system experiences processor pool personal workstation Tanenbaum; CMU case for VM based cloudlets mobile computing 2009 Satyanarayanan limitations latency; Microsoft MAUI making smartphones last longer with code offload 2010 paper.

## Included records (4 distinct papers)

1. Tanenbaum et al., Experiences with the Amoeba Distributed Operating System (1990), https://www.scs.stanford.edu/nyu/03sp/sched/amoeba.pdf — location-independent capability-based objects; authors identify nonpreemptive threads and a custom window system as design mistakes. Relevant to resource transparency and compatibility. Adoption causality not established.
2. van Renesse et al., Performance of the Amoeba Distributed Operating System (1989), https://doi.org/10.1002/spe.4380190303 — reported RPC latency 1–4 ms on historical hardware. Not comparable directly to modern WAN workloads.
3. Satyanarayanan et al., The Case for VM-Based Cloudlets in Mobile Computing (2009), https://www.cs.cmu.edu/~satya/docdir/satya-ieeepvc-cloudlets-2009.pdf — nearby trusted compute and dynamic VM synthesis prototype; addresses WAN latency and mobile resource constraints. Does not establish ubiquitous commercial availability.
4. Cuervo et al., MAUI: Making Smartphones Last Longer with Code Offload (2010), https://www.microsoft.com/en-us/research/publication/maui-making-smartphones-last-longer-with-code-offload/ — runtime method-level offloading using connectivity and energy profiles; authors report order-of-magnitude energy improvement for face recognition and doubled game refresh rate. Managed runtime and specific workloads limit generalization.

## Preliminary inference
Resource transparency, nearby execution and adaptive placement are established prior art. None of these screened records establishes why dedicated PC ownership persists. Do not claim novelty from combining these ideas alone.

## Candidate hypotheses (unverified)
H1: asynchronous AI workloads reduce sensitivity to interactive network latency compared with conventional remote desktops.
H2: a portable task-state representation reduces migration overhead relative to full VM migration for selected knowledge-work tasks.
H3: local fallback improves completion rates under intermittent connectivity at a measurable resource cost.

Next: screen Plan 9, Sprite, CloneCloud, and modern remote-work/edge systems; seek adoption and total-cost evidence, including counterexamples. Establish workload classes and operational definition of dedicated-PC nonownership. No spending or experiments performed.
