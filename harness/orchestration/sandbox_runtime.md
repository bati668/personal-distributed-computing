# Candidate sandbox runtime

Status: executable initial backend and control tests implemented. On the current
host, the real namespace preflight fails; submitted candidate execution is
blocked. This is not a completed independent evaluation environment.

## Run it

From the repository root:

```sh
python3 -B harness/orchestration/sandbox.py probe
python3 -B harness/orchestration/test_sandbox.py
```

The probe prints JSON. Exit code `0` means every required preflight control
passed on that invocation; exit code `3` means the sandbox is unavailable.
There is no flag or fallback that executes a candidate without the controls.
Do not work around a blocked probe by removing namespace, mount, or seccomp
options.

An explicitly submitted candidate is a directory containing a nonempty
`main.py`. It reads one JSON object from stdin and writes exactly one JSON
object to stdout. Source files can import other files inside the candidate
directory. Duplicate JSON keys, nonfinite numbers, numeric overflow, malformed
UTF-8 output, extra JSON documents, and nonobject output are rejected.

```sh
python3 -B harness/orchestration/sandbox.py run /absolute/path/to/candidate < public-input.json
```

The `run` command first snapshots the candidate, then runs the trusted
preflight, and launches the candidate only if all preflight controls pass. Use
only intended, public candidate files and public development inputs here. Do
not submit a whole home directory or repository as a candidate. This command
neither provisions nor authorizes access to private holdout data.

The Python API is:

```python
run_candidate(
    candidate_dir: Path,
    input_data: dict,
    *,
    wall_seconds=5,
    memory_bytes=268435456,
    output_limit_bytes=65536,
) -> dict
```

The result identifies `status`, whether candidate execution was attempted,
source-manifest and input hashes, the preflight record, limits, and bounded
stdout/stderr with hashes. `ok` means the process returned a valid protocol
response. It does not mean the response is correct or that any scientific
acceptance criterion passed. `timeout`, `output_limit`, `candidate_error`,
`invalid_output`, `invalid_candidate`, `invalid_request`, and
`sandbox_unavailable` remain distinct outcomes. Candidate launch errors also
have a `sandbox_error` status. Nonzero candidate exits can include failures
after sandbox startup; inspect the preserved diagnostics.

## Implemented boundary

The initial backend supports an unprivileged account on Linux x86-64, with
installed `/usr/bin/bwrap` and `/usr/bin/python3`. Other architectures and
unsupported host controls fail closed. Runtime binaries and their directory
chain up to a filesystem mount must be non-writable by the runner, non-setuid,
and free of group/other write permission. A container image can map system
ownership to a nonzero UID; a specific UID is not assumed. The host kernel,
administrator, and installed runtime tree are trusted.

The command uses mandatory user, mount, PID, network, IPC, and UTS separation,
disables further user namespaces, drops capabilities, clears the environment,
creates a new session, and requests termination when the parent dies. Only the
installed `/usr` runtime, its resolved library directories, and a candidate
snapshot are bound read-only. The root and device filesystem are read-only.
The sandbox has its own `/proc` and device nodes. Scratch space is a separate
16 MiB `/tmp` mount; no host output directory is writable by the candidate.
Results leave through the bounded pipes.

Neither the host home directory, the full repository, evaluation code,
criteria, credentials, nor a holdout directory is mounted. The environment is
restricted to a fixed `PATH`, `LANG`, synthetic `HOME`, and `TMPDIR`.
The trusted Python launcher also receives a cleared environment. No shell is
used, no caller-supplied executable is selected, and additional file descriptors
are closed.

An architecture-checked seccomp filter denies socket operations, process and
thread creation, namespace changes, ptrace and cross-process memory operations,
module loading, keyrings, io_uring, SysV IPC, POSIX message queues, and anonymous
memory-file creation. This is a defense-in-depth deny list, not a complete
syscall allow-list. The Python candidate contract therefore excludes network
access, subprocesses, multiprocessing, and threads.

The preflight checks actual namespace identities, environment, absence of a
synthetic host-only marker, read-only candidate and root mounts, socket/fork
denial, no-new-privileges, empty capability sets, active seccomp filtering, and
the absence of extra inherited file descriptors. Every named check must be
present and boolean `true`; malformed or partial probe output fails.

## Source integrity and bounds

The source reader opens path components and entries through directory file
descriptors without following symlinks. It rejects symlinks, hardlinks, special
files, known `evaluation/holdout` paths, missing/empty entrypoints, excessive
depth, and changed files observed during reads. The limits are 256 entries,
12 nested levels, 1 MiB per file, and 8 MiB of source in total. The execution
snapshot and its ordered path/length/SHA-256 manifest identify the exact copied
bytes; they are not a claim that the source directory was a Git commit. Keep
source input quiescent while it is copied.

Input is at most 64 KiB. Stdout and stderr share the configured output bound;
truncated output is explicitly marked. The collector drains stdin/stdout/stderr
without blocking on a full pipe, enforces its original wall deadline even if
the child closes the output pipes, and kills the process group on timeout,
overflow, exceptions, or cancellation. Bubblewrap's parent-death handling and
PID namespace provide contained-process cleanup.

CPU time, virtual address space, maximum file size, file-descriptor count, and
core dumps are limited in a trusted launcher before bubblewrap starts.
`memory_bytes` is an **address-space cap**, not a cgroup limit on aggregate
kernel memory or a guarantee against all denial of service. The backend does
not provision cgroups, reserve compute capacity, or promise host-level resource
isolation. The fixed scratch bound, blocked process creation and IPC families,
and pipe bounds reduce specific resource risks but do not replace an external
host resource policy.

## Actual verification on 2026-12-03

The installed bubblewrap reports version `0.12.0`. The current host rejects the
real probe with:

```text
bwrap: loopback: Failed to create NETLINK_ROUTE socket: Operation not permitted
```

The runner returns `sandbox_unavailable`, exit code `3`, and
`candidate_execution_attempted: false`. The full candidate sandbox has **not**
successfully executed on this host. No claim that namespace isolation, private
holdout evaluation, or independent reproduction succeeded follows from the
unit tests.

The test suite separates real filesystem and bounded-process checks from
explicitly named mocked tests. The real preflight test accepts either a fully
verified `ready` response or an honestly reported unsupported host; it is a
test of status handling, not a substitute for a successful isolation test.
Source-race, link, special-file, size, timeout, output, address-space, clean
launcher environment, strict protocol, and no-fallback regressions are covered.
The trusted-child seccomp test also successfully loaded the filter in the
current kernel and observed socket/fork rejection. That narrow kernel check
does not establish the unavailable namespace controls.

## Remaining evaluation requirements

The candidate child is the boundary implemented here. Agents that share the
runner's account and repository credentials are not isolated from each other.
A trusted account can replace runner code or alter its temporary snapshot;
therefore researcher/evaluator credential separation and a pinned trusted
runner must be established outside this module. Real holdout storage must stay
outside researcher access, and an independent evaluator must control result
release. Raw candidate stdout/stderr can reveal supplied inputs; do not publish
private evaluation outputs through this public-development runner.

Before using this backend for untrusted evaluation, run the full preflight and
adversarial integration tests on the intended authorized host, pin the runtime
and candidate revisions, and establish the required independent evaluator
credentials and external data custody. A second agent in this workspace does
not satisfy those requirements. No acceptance thresholds were added or changed.

## Dependency identity and primary documentation

Bubblewrap is the upstream `containers/bubblewrap` project. The installed
Debian copyright metadata at `/usr/share/doc/bubblewrap/copyright` identifies
its principal source license as `LGPL-2.1+`. This repository invokes the already
installed executable and does not vendor or redistribute its source/binary.
No installation, paid service, or paid compute was needed.

- [Upstream security model and limitations](https://github.com/containers/bubblewrap/blob/main/README.md).
- [Version 0.12.0 command documentation](https://github.com/containers/bubblewrap/blob/v0.12.0/bwrap.xml).
- [Linux seccomp filter documentation](https://docs.kernel.org/userspace-api/seccomp_filter.html).
- [Linux x86-64 syscall table](https://github.com/torvalds/linux/blob/master/arch/x86/entry/syscalls/syscall_64.tbl).

The upstream documentation states that the caller's command-line policy defines
the protection provided by bubblewrap. The options and probes above are this
repository's initial policy; their existence is not independent security
certification.
