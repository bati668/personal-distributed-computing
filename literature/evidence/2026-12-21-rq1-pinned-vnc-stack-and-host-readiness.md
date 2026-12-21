# RQ1 — pinned VNC stack and host readiness

Date: 2026-12-21 JST. Milestone ID: 1 (open). Starting revision: `c5b140dddc401183db12dc542df3f46325854a32`. Additional spending JPY 0. Static artifact and host-inventory audit, not execution or selection of a scientific comparator.

## Search and selection

Targeted public searches on 2026-12-21: "TigerVNC Xvnc noVNC websockify localhost local server VNC release license GitHub noVNC websockify network latency tc netem Linux capabilities"; "site:github.com/TigerVNC/tigervnc/releases TigerVNC release 2026"; "site:github.com/novnc/noVNC/releases noVNC release 2026"; "site:github.com/novnc/websockify releases license websockify 0.13"; "Linux tc netem man page delay network emulation CAP_NET_ADMIN capabilities man7"; "x11vnc 0.9.17 github license LibVNC Xvfb display existing X server". Include upstream release records, fixed source/license documents and OS documentation for an already proposed graphical interactive comparator. Not exhaustive; no new paper or DOI added. Extends the [December 6 comparator audit](2026-12-06-h1-comparator-artifact-audit.md) with full commit identities, launcher dependency behavior, and actual package/permission observations. The [RQ1 outcome crosswalk](2026-12-21-rq1-matched-latency-outcome-crosswalk.md) remains applicable.

## Immutable source identity and license screening

Resolved the release tags through GitHub's commits endpoint and fetched the specified files at the resolved commits. These are candidate versions, not an assertion of the newest available software, verified build provenance or an approved lockfile.

| Candidate | Resolved revision (commit date UTC) | Source and license evidence |
|---|---|---|
| TigerVNC v1.16.2 | b555312d70d7ff017f866649a7e7167af4eb8fca (2026-03-26) | [GPL v2 text](https://github.com/TigerVNC/tigervnc/blob/b555312d70d7ff017f866649a7e7167af4eb8fca/LICENCE.TXT), [Xvnc manual](https://github.com/TigerVNC/tigervnc/blob/b555312d70d7ff017f866649a7e7167af4eb8fca/unix/xserver/hw/vnc/Xvnc.man). Xvnc combines an X server and a VNC server; localhost binding is available and default listening is not limited to localhost. Release notes explicitly say v1.16.1 omitted the intended security fix for x0vncserver; v1.16.2 is the corrective release. This is not a complete vulnerability assessment. |
| noVNC v1.7.0 | 63107bd06d9e1f6136ff21aeda8cd62cbf0d433e (2026-04-28) | [License](https://github.com/novnc/noVNC/blob/63107bd06d9e1f6136ff21aeda8cd62cbf0d433e/LICENSE.txt), [README](https://github.com/novnc/noVNC/blob/63107bd06d9e1f6136ff21aeda8cd62cbf0d433e/README.md). Core MPL 2.0; HTML/CSS BSD-2-Clause, font OFL 1.1, images CC BY-SA 3.0; additional vendor-specific terms. Requires WebSocket transport. |
| websockify v0.13.0 | e81894751365afc19fe64fc9d0e5c6fc52655c36 (2025-02-12) | [LGPL v3 text](https://github.com/novnc/websockify/blob/e81894751365afc19fe64fc9d0e5c6fc52655c36/COPYING), [setup.py](https://github.com/novnc/websockify/blob/e81894751365afc19fe64fc9d0e5c6fc52655c36/setup.py). Declares numpy, requests, jwcrypto and redis dependencies without exact versions. Not a dependency-closed release. |
| x11vnc 0.9.17 | e2b726a8c0464051afda01648072af6835aaa5f7 (2025-05-01) | [GPL v2 text](https://github.com/LibVNC/x11vnc/blob/e2b726a8c0464051afda01648072af6835aaa5f7/COPYING), [README](https://github.com/LibVNC/x11vnc/blob/e2b726a8c0464051afda01648072af6835aaa5f7/README.md) explicitly flags lack of maintenance. Different server architecture (attaches to existing X display); not an interchangeable performance baseline. |

Release records: https://github.com/TigerVNC/tigervnc/releases/tag/v1.16.2 ; https://github.com/novnc/noVNC/releases/tag/v1.7.0 ; https://github.com/novnc/websockify/releases/tag/v0.13.0 ; https://github.com/LibVNC/x11vnc/releases/tag/0.9.17. No binary signature or transitive license review, source package build, download of complete artifacts, or security audit. No licensing/adoption decision.

## New reproducibility finding: pinning the browser client is insufficient

At the pinned noVNC commit, [utils/novnc_proxy lines 172–210](https://github.com/novnc/noVNC/blob/63107bd06d9e1f6136ff21aeda8cd62cbf0d433e/utils/novnc_proxy#L172-L210) first checks a local websockify directory, then a system executable, then attempts a git clone with no revision specified. Consequently, even two runs with the same noVNC revision can execute different proxy code; the same release tag does not freeze the transport stack or dependency resolution. The launcher also serves the web assets and starts the proxy. Merely pinning a browser library does not establish equivalence of the interactive path.

A future permitted fixture should explicitly identify the executable/package and its dependencies, fail closed on a version mismatch or missing proxy, and prevent automatic network fetching. Record binary/source hashes, browser and server versions, geometry, encoding, quality, security settings, and actual measured path RTT. No launcher invoked and no patches made. Do not bypass the sandbox.

## Observed host readiness (read-only inventory)

Executed only command/path and package metadata inspection, effective capability parsing, and git ls-remote for the PDC repository. No candidate code, services, network impairment, package installs, or real workload launched.

| Component | Observed |
|---|---|
| TigerVNC Xvnc / Xtigervnc | Absent from PATH; tigervnc-standalone-server package not found |
| noVNC | novnc package not found; /usr/share/novnc/vnc.html not found |
| websockify | /usr/bin/websockify; Debian 0.12.0+dfsg1-4+b1 installed, not the screened v0.13.0 |
| x11vnc | /usr/bin/x11vnc; Debian 0.9.17-1 installed; no binary-to-upstream hash equivalence established |
| Xvfb | /usr/bin/Xvfb; 2:21.1.16-1.3+deb13u1 |
| Chromium | /usr/bin/chromium; 144.0.7559.96-1~deb13u1 |
| tc / ip | PATH present; iproute2 6.15.0-1 |
| CAP_NET_ADMIN | Not effective (read-only /proc/self/status bit 12 check); no privileged netem command attempted |
| bubblewrap | bwrap absent from PATH; no fresh actual preflight |
| PDC local checkout | /mnt/data empty; git ls-remote failed DNS resolution, exit 128 |

Commands: command -v for listed executables; dpkg-query -W with Package, Version and db:Status-Abbrev; parse CapEff in /proc/self/status; ls for noVNC asset path; git ls-remote https://github.com/bati668/personal-distributed-computing.git HEAD. This is not a general claim that network emulation is impossible in all namespaces or that no unlisted copy of a package exists. Historical [sandbox probe](../../experiments/runs/2026-12-03-runtime-v1/sandbox_probe.json) failed; current inventory does not replace that preflight. A candidate run remains prohibited until the actual isolation controls pass.

## Measurement implications and disposition

The [netem manual](https://www.man7.org/linux/man-pages/man8/netem.8.html) describes packet-level delay, loss and related impairments. A later experiment must distinguish a packet-level intervention from an application-level proxy delay; the latter need not reproduce TCP congestion, retransmission, packet timing or real WAN behavior. Place any intervention on the client-to-remote path, not solely between a co-located WebSocket proxy and VNC server, and verify both directions and unaffected control paths. A local machine inventory is not evidence of smartphone/AR suitability. An x11vnc/Xvfb substitute would be an explicitly different exploratory fixture and not a reproduction of TigerVNC or the prior TeCLA study. Do not weaken the desktop comparator merely because the weaker implementation is installed.

No scientific experiment, independent reproduction, new proof, threshold, hypothesis change, new registered work, or result promotion. No source dependency was installed or run; no additional cost. Human decisions remain M1 closure, H3 protocol/comparator/license and safe execution boundary, and later independent evaluation. No new H3 prerequisite.
