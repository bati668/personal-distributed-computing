# Cloudlet synthesis and edge VM migration — method follow-up, 2026-12-04

Milestone ID: 1. Starting revision: `69fc4f98b69de4796a6a5f11d51896121fa83929`. Access date: 2026-12-04. Queries: "Satyanarayanan case for VM based cloudlets mobile computing 2009 dynamic VM synthesis 100 seconds DOI pdf"; "Chaufournier fast transparent virtual machine migration distributed edge clouds 2017 pdf evaluation MPTCP". Inclusion: two already indexed published works with accessible primary PDFs; alternate versions do not add identities. Relevant text and page images inspected; not exhaustive verification.

## 1. P003 — The Case for VM-Based Cloudlets in Mobile Computing

[DOI](https://doi.org/10.1109/MPRV.2009.82); [institutional metadata](https://research.lancaster-university.uk/en/publications/the-case-for-vm-ased-cloudlets-in-mobile-computing/); [author-hosted IEEE-formatted PDF](https://www.cs.cmu.edu/~satya/docdir/satya-ieeepvc-cloudlets-2009.pdf). Table 1 and Fig. 7 (PDF pages 7–8, one-based; PDF printed pagination differs from bibliographic pagination) visually inspected.

Kimberley uses Nokia N810/Maemo 4.0, Ubuntu desktop and VirtualBox. A compressed memory/disk delta reconstructs a launch VM from an existing base. Six Linux applications: compressed deltas 63.7–196.6 MB for an 8 GB virtual disk (null control 5.9 MB). Figure 7, at 100 Mbps, shows approximately 47–102 s startup (visual readings); decompression and application dominate most cases. This includes synthesis, not a measurement of live handoff after a host crash. The compatible base must already exist, and the model presumes trusted nearby infrastructure. The paper discusses prefetching, caching and business deployment as future issues. No modern handset, arbitrary-host compatibility, or total lifecycle cost demonstrated. The paper's prose rounds the size range; Table 1 includes a smaller SnapFind case.

## 2. P012 — Fast Transparent Virtual Machine Migration in Distributed Edge Clouds (SEC 2017)

[DOI](https://doi.org/10.1145/3132211.3134445); [IBM publication record](https://research.ibm.com/publications/fast-transparent-virtual-machine-migration-in-distributed-edge-clouds); [proceedings PDF hosted by University at Buffalo](https://cse.buffalo.edu/faculty/tkosar/cse710_spring19/chaufournier-sec17.pdf). Sections 4.1–4.6, Figs. 8–9 (PDF page 9, one-based) visually inspected.

Authors use KVM migration and MPTCP across IBM SoftLayer sites and a four-server Dummynet testbed, typically ten trials per protocol. 195 public-cloud migrations; mean duration reduced nearly 30% according to authors, but one good TCP path can beat MPTCP. In the lab at 100 Mbps and RTT 60 ms, the comparison is approximately 28 min (TCP) vs 15 min (MPTCP). The gain uses two interfaces rather than one; it is not evidence of a better state representation at matched aggregate throughput. Earlier memory migration tests assume shared disk; separate full-disk copying gives about 15% improvement. Hot-skip's reported >20% gain is from their Python simulator, not a live hypervisor experiment. Bulk migration time differs from application downtime; client network transparency assumes working MPTCP paths/endpoints. No abrupt loss of the source host or application-level external-effect correctness established.

## Interpretation

H2 needs stronger comparisons than a naive full-image upload. H3 cannot inherit planned migration guarantees for source-host disappearance. See [provisional gap](../research_gaps/2026-12-04-cloudlet-and-edge-migration-gaps.md). No PDC experiment or independent reproduction performed.
