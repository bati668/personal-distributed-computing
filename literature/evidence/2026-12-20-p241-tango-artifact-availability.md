# P241 — Tango artifact availability and setup boundary

Date: 2026-12-20 JST. Milestone ID: 1 (open). Starting revision: `bc9bd7a33ee76c4d4da2f7a7dfa0d45fa214f7a4`. Additional spending JPY 0. Documentary review, not reproduction.

## Search and provenance

Known-item queries (2026-12-20): "Mark S. Gordon" Tango github Android replication code; "Tango" "flip-flop replication" source download project Mark Gordon; site:github.com "flip-flop replication" Tango; github msg555 tango dalvik replay Mark Gordon Android. Located the [project home](https://sites.google.com/site/tangoreplication/) and [setup documentation](https://sites.google.com/site/tangoreplication/documentation), which explicitly identify the MobiSys 2015 publication, DOI [10.1145/2742647.2742649](https://doi.org/10.1145/2742647.2742649). The [University of Michigan award announcement dated 2015-05-28](https://cse.engin.umich.edu/stories/two-michigan-papers-share-the-best-paper-award-at-mobisys-2015) corroborates project and publication identity. This is follow-up on existing [P241](../papers/p241-tango-flip-flop-replication-2015.md) and [method evidence](2026-12-20-p241-tango-remote-log-custody.md), not a separate work. The directory listing showed only the earlier P241 method evidence, and the index contains the single P241 work. No complete corpus text audit.

## Artifact access attempts

| Lead | Observation on 2026-12-20 | Interpretation |
|---|---|---|
| [Direct archive](https://www.hongkedavid.com/academic/tango.tar.bz2) linked from project home | Redirected to a hosting-provider not-found page | No archive bytes obtained |
| [Alternate archive](https://drive.google.com/file/d/17UzuY-uh7KuPzu9wcn4QxDWoLT_QlE05/view?usp=sharing) | Viewer title identified tango.tar.bz2; accessible text only presented sign-in | Archive content/access permissions unverified; not proof of deletion |
| [Container listing](https://hub.docker.com/r/msg555/tango) and [tags page](https://hub.docker.com/r/msg555/tango/tags) | Repository page exists; tags view reports no tagged images | No usable tag/digest verified; API tags endpoint not accessible through the retrieval interface; no pull attempted |

The project page's availability statement establishes a documented distribution route, not contemporary artifact availability. No source bytes, immutable revision, image manifest, checksums, complete license or dependency inventory, or build result obtained. Do not infer that Tango has an open-source license merely because its underlying Android distribution does. The artifact is not adopted as a comparator.

## Documented apparatus and preparation obligations

The setup guide identifies CyanogenMod 10.1 and implementation under dalvik/vm/replay. Its historical test environment is Galaxy S3, Android 4.2.2, Ubuntu 14.04 and an i5-3570 desktop with 4 GB RAM. The instructions require a rooted test handset, a custom VM build, installation of VM binaries, server preparation, replication of handset filesystem directories (including /data and /system), and Zygote replay. The guide names an historical CyanogenMod package and describes build resource-overlay errors and suggested manual edits; neither the package nor the corrections were tested here. The server-side filesystem preparation and transferred data are relevant overheads for RQ2; the documented procedure would also require a disposable synthetic test profile with no personal data if ever approved for execution. Do not copy a real user's handset data. The guide is a setup example rather than an immutable, complete experiment manifest; application versions, raw trials, exact toolchain and paper-era archive checksum remain unverified.

## Interpretation and limits

This strengthens historical implementation provenance but does not prove present-day compatibility, practical portability, or replay correctness. Reusing the source would require verified artifact access and license, pinned environment and compatible test hardware, approved execution isolation, and separate application workload/measurement decisions. Preparation may be material to an end-to-end H2 comparison; do not quantify this without measurements. This does not change the existing H3 fixed-version fixture, add a gate, or select Tango. No novel claim, experiment, proof, independent reproduction, or promotion. No archive download, installation, container pull or execution, paid API or cloud provision.
