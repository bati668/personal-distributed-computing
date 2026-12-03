#!/usr/bin/env python3
"""Fail-closed Linux candidate execution; no unsandboxed fallback exists.

Only the explicit ``run`` command executes candidate code. ``probe`` executes a
trusted control probe inside the same sandbox configuration. This module does
not provision an independent evaluator or authorize access to private holdout.
"""

from __future__ import annotations

import argparse
import errno
import hashlib
import json
import math
import os
from pathlib import Path
import platform
import selectors
import signal
import stat
import struct
import subprocess
import sys
import tempfile
import time
from datetime import datetime, timezone


SCHEMA_VERSION = 1
BWRAP = Path("/usr/bin/bwrap")
PYTHON = Path("/usr/bin/python3")
MAX_INPUT_BYTES = 65_536
MAX_SOURCE_BYTES = 8 * 1024 * 1024
MAX_FILE_BYTES = 1024 * 1024
MAX_ENTRIES = 256
MAX_DEPTH = 12
SCRATCH_BYTES = 16 * 1024 * 1024
SAFE_ENV = {"PATH": "/usr/bin", "LANG": "C.UTF-8"}
NAMESPACES = ("user", "mnt", "pid", "net", "ipc", "uts")

# Linux x86-64 syscall ABI only. An architecture guard kills other ABIs, and the
# x32 syscall range is rejected. This is a deny list, not a general syscall
# allow-list. The mount/user/PID/network namespaces are the primary boundary.
DENIED_SYSCALLS = {
    29, 30, 31,  # SysV shared memory
    41, 42, 43, 44, 45, 46, 47, 48, 49, 50, 51, 52, 53, 54, 55,  # sockets
    56, 57, 58,  # clone, fork, vfork (also disallows Python threads)
    64, 65, 66, 67, 68, 69, 70, 71,  # SysV semaphores/messages/shmdt
    101,  # ptrace
    155, 161, 165, 166, 167, 168, 169,  # pivot_root/chroot/mount/swap/reboot
    172, 173, 175, 176,  # iopl, ioperm, init_module, delete_module
    220, 240, 241, 242, 243, 244, 245,  # semtimedop and POSIX mqueue
    246, 248, 249, 250,  # kexec_load, add_key, request_key, keyctl
    272, 298, 299, 303, 304, 307, 308, 310, 311, 313, 320, 321, 323,
    # unshare, perf_event_open, recvmmsg, name/open_by_handle_at, sendmmsg,
    # setns, process_vm_readv/writev, finit_module, kexec_file_load, bpf,
    # userfaultfd
    319, 447,  # memfd_create, memfd_secret (anonymous file backing)
    425, 426, 427, 435, 438, 440,  # io_uring, clone3, pidfd_getfd, process_madvise
}

_LIMIT_EXEC = """import json,os,resource,sys
v=json.loads(sys.argv[1])
for key, limit in v.items():
    resource.setrlimit(getattr(resource,key),(limit,limit))
os.execve(sys.argv[2],sys.argv[2:],{'PATH':'/usr/bin','LANG':'C.UTF-8'})
"""

_BOOTSTRAP = (
    "import runpy,sys;sys.path.insert(0,'/candidate');"
    "sys.argv=['/candidate/main.py'];"
    "runpy.run_path('/candidate/main.py',run_name='__main__')"
)

_PROBE = """import errno,json,os,socket,sys
config=json.loads(sys.argv[1])
checks={}
for name, expected in config['host_namespaces'].items():
    checks['separate_'+name]=os.readlink('/proc/self/ns/'+name)!=expected
checks['host_marker_hidden']=not os.path.exists(config['host_marker'])
checks['environment_clean']=dict(os.environ)=={
    'PATH':'/usr/bin','LANG':'C.UTF-8','HOME':'/tmp/home','TMPDIR':'/tmp'}
for label,path in [('candidate_readonly','/candidate/.pdc-write-probe'),
                   ('root_readonly','/.pdc-write-probe')]:
    try:
        with open(path,'xb') as f: f.write(b'x')
    except OSError as exc:
        checks[label]=exc.errno==errno.EROFS
    else:
        checks[label]=False
        os.unlink(path)
try:
    s=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
except OSError as exc:
    checks['socket_denied']=exc.errno==errno.EPERM
else:
    s.close()
    checks['socket_denied']=False
try:
    pid=os.fork()
except OSError as exc:
    checks['fork_denied']=exc.errno==errno.EPERM
else:
    if pid==0: os._exit(0)
    os.waitpid(pid,0)
    checks['fork_denied']=False
with open('/proc/self/status') as f:
    status=dict(line.split(':',1) for line in f if ':' in line)
checks['no_new_privs']=status.get('NoNewPrivs','').strip()=='1'
checks['no_capabilities']=all(int(status.get(k,'-1').strip(),16)==0
    for k in ('CapInh','CapPrm','CapEff','CapBnd','CapAmb'))
checks['seccomp_filter']=status.get('Seccomp','').strip()=='2'
open_fds=[]
for value in os.listdir('/proc/self/fd'):
    try: os.readlink('/proc/self/fd/'+value)
    except FileNotFoundError: continue
    open_fds.append(int(value))
checks['no_extra_fds']=set(open_fds)<={0,1,2}
print(json.dumps({'checks':checks},sort_keys=True))
"""


class CandidateRejected(ValueError):
    """An untrusted source tree cannot safely be snapshotted."""


def _sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _json_bytes(value: object) -> bytes:
    return json.dumps(value, sort_keys=True, separators=(",", ":"),
                      ensure_ascii=True, allow_nan=False).encode("utf-8")


def _strict_json(data: str | bytes) -> object:
    def pairs(items):
        result = {}
        for key, value in items:
            if key in result:
                raise ValueError("Duplicate JSON object keys are forbidden.")
            result[key] = value
        return result

    def reject_constant(value):
        raise ValueError("Nonfinite JSON numbers are forbidden: " + value)

    def finite_float(value):
        number = float(value)
        if not math.isfinite(number):
            raise ValueError("JSON numeric overflow is forbidden.")
        return number

    return json.loads(data, object_pairs_hook=pairs, parse_constant=reject_constant,
                      parse_float=finite_float)


def _is_holdout_path(path: Path) -> bool:
    parts = path.parts
    return any(parts[i:i + 2] == ("evaluation", "holdout")
               for i in range(len(parts) - 1))


def _open_directory_without_symlinks(path: Path) -> int:
    """Resolve components with directory FDs, never following a symlink."""
    path = Path(os.path.abspath(path))
    if _is_holdout_path(path):
        raise CandidateRejected("Holdout paths are forbidden candidate sources.")
    fd = os.open("/", os.O_RDONLY | os.O_DIRECTORY | os.O_CLOEXEC)
    try:
        for component in path.parts[1:]:
            new_fd = os.open(component, os.O_RDONLY | os.O_DIRECTORY |
                             os.O_NOFOLLOW | os.O_CLOEXEC, dir_fd=fd)
            os.close(fd)
            fd = new_fd
        return fd
    except OSError as exc:
        os.close(fd)
        raise CandidateRejected("Candidate directory missing or contains a symlink.") from exc


def _snapshot(candidate_dir: Path, destination: Path) -> dict:
    """Copy bounded regular files through directory FDs, rejecting races/links."""
    manifest: list[dict] = []
    total = 0
    entries = 0
    root_fd = _open_directory_without_symlinks(candidate_dir)

    def visit(source_fd: int, target: Path, relative: Path, depth: int) -> None:
        nonlocal total, entries
        if depth > MAX_DEPTH:
            raise CandidateRejected("Candidate exceeds the directory-depth limit.")
        with os.scandir(source_fd) as children:
            for entry in children:
                entries += 1
                if entries > MAX_ENTRIES:
                    raise CandidateRejected("Candidate exceeds the entry-count limit.")
                name = entry.name
                if name in (".", "..") or "/" in name or len(os.fsencode(name)) > 200:
                    raise CandidateRejected("Invalid candidate entry name.")
                child_relative = relative / name
                if _is_holdout_path(child_relative):
                    raise CandidateRejected("Holdout paths must never be snapshotted.")
                try:
                    entry_stat = os.stat(name, dir_fd=source_fd, follow_symlinks=False)
                    if not (stat.S_ISREG(entry_stat.st_mode) or stat.S_ISDIR(entry_stat.st_mode)):
                        raise CandidateRejected("Only regular files and directories are accepted.")
                    fd = os.open(name, os.O_RDONLY | os.O_NONBLOCK |
                                 os.O_NOFOLLOW | os.O_CLOEXEC, dir_fd=source_fd)
                except OSError as exc:
                    raise CandidateRejected("Candidate contains an unreadable entry or symlink.") from exc
                try:
                    before = os.fstat(fd)
                    if stat.S_ISDIR(before.st_mode):
                        (target / name).mkdir(mode=0o700)
                        visit(fd, target / name, child_relative, depth + 1)
                    elif stat.S_ISREG(before.st_mode):
                        if before.st_nlink != 1:
                            raise CandidateRejected("Hardlinked candidate files are forbidden.")
                        if before.st_size > MAX_FILE_BYTES:
                            raise CandidateRejected("Candidate file exceeds the size limit.")
                        chunks = bytearray()
                        while True:
                            block = os.read(fd, min(65_536, MAX_FILE_BYTES + 1 - len(chunks)))
                            if not block:
                                break
                            chunks.extend(block)
                            if len(chunks) > MAX_FILE_BYTES:
                                raise CandidateRejected("Candidate file grew beyond the size limit.")
                        after = os.fstat(fd)
                        signature = lambda s: (s.st_dev, s.st_ino, s.st_size,
                                               s.st_mtime_ns, s.st_ctime_ns)
                        if signature(before) != signature(after) or len(chunks) != before.st_size:
                            raise CandidateRejected("Candidate changed while being snapshotted.")
                        total += len(chunks)
                        if total > MAX_SOURCE_BYTES:
                            raise CandidateRejected("Candidate exceeds the total source-size limit.")
                        data = bytes(chunks)
                        (target / name).write_bytes(data)
                        (target / name).chmod(0o444)
                        manifest.append({"path": child_relative.as_posix(),
                                         "bytes": len(data), "sha256": _sha(data)})
                    else:
                        raise CandidateRejected("Only regular files and directories are accepted.")
                finally:
                    os.close(fd)
    try:
        visit(root_fd, destination, Path(), 0)
    finally:
        os.close(root_fd)
    manifest.sort(key=lambda item: item["path"])
    main = next((item for item in manifest if item["path"] == "main.py"), None)
    if not main or not main["bytes"]:
        raise CandidateRejected("A nonempty regular main.py entrypoint is required.")
    return {"sha256": _sha(_json_bytes(manifest)), "files": manifest,
            "total_bytes": total, "hash_definition": "sha256 of canonical JSON file manifest"}


def _seccomp_bytes() -> bytes:
    """Classic BPF program: check ABI, then reject named syscall numbers."""
    if platform.system() != "Linux" or platform.machine() != "x86_64":
        raise RuntimeError("This initial backend supports Linux x86_64 only.")
    # struct sock_filter: code (u16), jt (u8), jf (u8), k (u32).
    instructions = [
        (0x20, 0, 0, 4),            # LD seccomp_data.arch
        (0x15, 1, 0, 0xC000003E),   # JEQ AUDIT_ARCH_X86_64
        (0x06, 0, 0, 0x80000000),   # RET KILL_PROCESS
        (0x20, 0, 0, 0),            # LD seccomp_data.nr
        (0x35, 0, 1, 0x40000000),   # JGE x32 syscall base
        (0x06, 0, 0, 0x80000000),
    ]
    for number in sorted(DENIED_SYSCALLS):
        instructions.extend([(0x15, 0, 1, number),
                             (0x06, 0, 0, 0x00050000 | errno.EPERM)])
    instructions.append((0x06, 0, 0, 0x7FFF0000))  # RET ALLOW
    return b"".join(struct.pack("=HBBI", *row) for row in instructions)


def _command(snapshot: Path, filter_fd: int, payload: list[str]) -> list[str]:
    command = [str(BWRAP), "--unshare-all", "--unshare-user", "--unshare-pid",
               "--unshare-net", "--unshare-ipc", "--unshare-uts",
               "--disable-userns", "--assert-userns-disabled",
               "--die-with-parent", "--new-session", "--cap-drop", "ALL",
               "--clearenv", "--setenv", "PATH", "/usr/bin", "--setenv", "LANG", "C.UTF-8",
               "--setenv", "HOME", "/tmp/home", "--setenv", "TMPDIR", "/tmp"]
    for runtime in ("/usr", "/lib", "/lib64"):
        if Path(runtime).exists():
            command.extend(["--ro-bind", str(Path(runtime).resolve()), runtime])
    command.extend(["--proc", "/proc", "--dev", "/dev", "--size", str(SCRATCH_BYTES),
                    "--tmpfs", "/tmp", "--dir", "/tmp/home",
                    "--ro-bind", str(snapshot), "/candidate", "--chdir", "/candidate",
                    "--remount-ro", "/dev", "--remount-ro", "/",
                    "--seccomp", str(filter_fd), "--",
                    str(PYTHON), "-I", "-S", "-B", *payload])
    return command


def _capture_bounded(command: list[str], data: bytes, *, wall_seconds: float,
                     memory_bytes: int, output_limit_bytes: int,
                     pass_fds: tuple[int, ...] = ()) -> dict:
    """Run trusted launcher code; drain both pipes without unbounded buffering."""
    limits = {"RLIMIT_AS": memory_bytes, "RLIMIT_CPU": max(1, math.ceil(wall_seconds)),
              "RLIMIT_FSIZE": SCRATCH_BYTES, "RLIMIT_CORE": 0, "RLIMIT_NOFILE": 32}
    wrapped = [str(PYTHON), "-I", "-S", "-B", "-c", _LIMIT_EXEC,
               json.dumps(limits), *command]
    started = time.monotonic()
    stdout = bytearray()
    stderr = bytearray()
    cause = None
    with subprocess.Popen(wrapped, stdin=subprocess.PIPE, stdout=subprocess.PIPE,
                          stderr=subprocess.PIPE, env=SAFE_ENV, close_fds=True,
                          pass_fds=pass_fds, start_new_session=True) as process:
        try:
            assert process.stdin and process.stdout and process.stderr
            with selectors.DefaultSelector() as selector:
                for stream, name in ((process.stdout, "stdout"), (process.stderr, "stderr")):
                    os.set_blocking(stream.fileno(), False)
                    selector.register(stream, selectors.EVENT_READ, name)
                pending = memoryview(data)
                if pending:
                    os.set_blocking(process.stdin.fileno(), False)
                    selector.register(process.stdin, selectors.EVENT_WRITE, "stdin")
                else:
                    process.stdin.close()
                while selector.get_map():
                    remaining = wall_seconds - (time.monotonic() - started)
                    if remaining <= 0:
                        cause = "timeout"
                        break
                    for key, _ in selector.select(min(remaining, 0.05)):
                        if key.data == "stdin":
                            try:
                                written = os.write(key.fd, pending[:8192])
                                pending = pending[written:]
                            except BrokenPipeError:
                                pending = memoryview(b"")
                            if not pending:
                                selector.unregister(key.fileobj)
                                key.fileobj.close()
                            continue
                        try:
                            block = os.read(key.fd, min(8192, output_limit_bytes + 1))
                        except BlockingIOError:
                            continue
                        if not block:
                            selector.unregister(key.fileobj)
                            key.fileobj.close()
                            continue
                        available = output_limit_bytes - len(stdout) - len(stderr)
                        (stdout if key.data == "stdout" else stderr).extend(block[:available])
                        if len(block) > available:
                            cause = "output_limit"
                            break
                    if cause:
                        break
                # A process can close both pipes and keep computing. Enforce
                # the original deadline rather than waiting in __exit__.
                if cause is None:
                    try:
                        process.wait(timeout=max(0.001, wall_seconds - (time.monotonic() - started)))
                    except subprocess.TimeoutExpired:
                        cause = "timeout"
        finally:
            # Cleanup also happens on exceptions or cancellation in the parent.
            # Killing bwrap's process group plus its die-with-parent behavior
            # terminates the contained PID namespace.
            if process.poll() is None:
                try:
                    os.killpg(process.pid, signal.SIGKILL)
                except ProcessLookupError:
                    pass
                process.kill()
                process.wait(timeout=2)
    return {"returncode": process.returncode, "stdout": bytes(stdout),
            "stderr": bytes(stderr), "cause": cause,
            "wall_seconds": round(time.monotonic() - started, 6)}


def _public_capture(capture: dict) -> dict:
    return {"returncode": capture["returncode"], "cause": capture["cause"],
            "wall_seconds": capture["wall_seconds"],
            "stdout": capture["stdout"].decode("utf-8", errors="replace"),
            "stderr": capture["stderr"].decode("utf-8", errors="replace"),
            "stdout_sha256": _sha(capture["stdout"]),
            "stderr_sha256": _sha(capture["stderr"]),
            "captured_output_bytes": len(capture["stdout"]) + len(capture["stderr"]),
            "output_complete": capture["cause"] is None}


def _check_runtime() -> None:
    if platform.system() != "Linux" or platform.machine() != "x86_64":
        raise RuntimeError("This initial backend supports Linux x86_64 only.")
    if os.geteuid() == 0:
        raise RuntimeError("Run this backend as an unprivileged account, never as root.")
    for executable in (BWRAP, PYTHON):
        details = executable.stat()
        if (not stat.S_ISREG(details.st_mode) or os.access(executable, os.W_OK) or
                details.st_mode & (stat.S_IWGRP | stat.S_IWOTH | stat.S_ISUID | stat.S_ISGID) or
                not os.access(executable, os.X_OK)):
            raise RuntimeError("A non-writable, non-setuid installed system runtime is required.")
        # Some container images map system ownership to a nonzero UID. What
        # matters here is that this account cannot replace the trusted runtime.
        for path in (executable, executable.resolve()):
            for directory in path.parents:
                mode = directory.stat().st_mode
                if os.access(directory, os.W_OK) or mode & (stat.S_IWGRP | stat.S_IWOTH):
                    raise RuntimeError("System runtime directories must not be writable by the runner.")
                # A separate mount is an anchor: a writable ancestor cannot
                # rename this mount point. The host kernel and administrator
                # remain trusted, as they do for bubblewrap itself.
                if directory.is_mount():
                    break


def _preflight(snapshot: Path, filter_fd: int, marker: Path) -> dict:
    try:
        host_namespaces = {name: os.readlink("/proc/self/ns/" + name) for name in NAMESPACES}
        config = {"host_namespaces": host_namespaces, "host_marker": str(marker)}
        capture = _capture_bounded(_command(snapshot, filter_fd, ["-c", _PROBE, json.dumps(config)]),
                                   b"", wall_seconds=3, memory_bytes=268435456,
                                   output_limit_bytes=8192, pass_fds=(filter_fd,))
    except (OSError, RuntimeError, subprocess.SubprocessError) as exc:
        return {"passed": False, "reason": str(exc)}
    result = _public_capture(capture)
    result["passed"] = False
    if capture["returncode"] == 0 and not capture["cause"]:
        try:
            decoded = _strict_json(capture["stdout"])
            expected = {"separate_" + name for name in NAMESPACES} | {
                "host_marker_hidden", "environment_clean", "candidate_readonly",
                "root_readonly", "socket_denied", "fork_denied", "no_new_privs",
                "no_capabilities", "seccomp_filter", "no_extra_fds"}
            checks = decoded["checks"]
            result["checks"] = checks
            result["passed"] = set(checks) == expected and all(value is True for value in checks.values())
        except (ValueError, KeyError, TypeError):
            result["reason"] = "Sandbox probe did not return the required control evidence."
    if not result["passed"] and "reason" not in result:
        result["reason"] = "Required sandbox controls could not be established."
    return result


def _base_result() -> dict:
    return {"schema_version": SCHEMA_VERSION, "backend": "bubblewrap_linux_x86_64",
            "started_at_utc": datetime.now(timezone.utc).isoformat(),
            "candidate_execution_attempted": False, "independent_evaluation": False,
            "holdout_accessed": False, "additional_budget_jpy": 0}


def _validate_limits(wall_seconds: float, memory_bytes: int, output_limit_bytes: int) -> None:
    if (type(wall_seconds) not in (int, float) or not math.isfinite(wall_seconds) or
            not 0.05 <= wall_seconds <= 60):
        raise ValueError("wall_seconds must be between 0.05 and 60.")
    if type(memory_bytes) is not int or not 64 * 1024 * 1024 <= memory_bytes <= 4 * 1024 ** 3:
        raise ValueError("memory_bytes must be between 64 MiB and 4 GiB.")
    if type(output_limit_bytes) is not int or not 128 <= output_limit_bytes <= 1024 * 1024:
        raise ValueError("output_limit_bytes must be between 128 bytes and 1 MiB.")


def run_candidate(candidate_dir: Path, input_data: dict, *, wall_seconds: float = 5,
                  memory_bytes: int = 268435456, output_limit_bytes: int = 65536) -> dict:
    """Execute main.py only after all controls pass; expect one JSON object back.

    Candidate stdin is a canonical JSON object. Output and stderr combined are
    bounded, and no path from the host evaluation repository is mounted. An
    ``ok`` result establishes protocol execution, never scientific correctness.
    """
    result = _base_result()
    try:
        _validate_limits(wall_seconds, memory_bytes, output_limit_bytes)
        if not isinstance(input_data, dict):
            raise ValueError("Candidate input must be a JSON object.")
        data = _json_bytes(input_data) + b"\n"
        if len(data) > MAX_INPUT_BYTES:
            raise ValueError("Candidate input exceeds 64 KiB.")
    except (ValueError, TypeError, OverflowError, RecursionError) as exc:
        return {**result, "status": "invalid_request", "reason": str(exc)}
    result.update({"input_sha256": _sha(data), "limits": {
        "wall_seconds": wall_seconds, "memory_bytes": memory_bytes,
        "output_limit_bytes": output_limit_bytes, "scratch_bytes": SCRATCH_BYTES,
        "new_processes_or_threads": 0}})
    try:
        _check_runtime()
    except (OSError, RuntimeError) as exc:
        return {**result, "status": "sandbox_unavailable", "reason": str(exc)}
    with tempfile.TemporaryDirectory(prefix="pdc-sandbox-") as work:
        work_path = Path(work)
        snapshot = work_path / "candidate"
        snapshot.mkdir(mode=0o700)
        try:
            result["source_snapshot"] = _snapshot(Path(candidate_dir), snapshot)
        except (CandidateRejected, OSError) as exc:
            return {**result, "status": "invalid_candidate", "reason": str(exc)}
        marker = work_path / "host-only-marker"
        marker.write_text("public synthetic isolation fixture\n")
        with tempfile.TemporaryFile() as seccomp:
            seccomp.write(_seccomp_bytes())
            seccomp.flush()
            seccomp.seek(0)
            preflight = _preflight(snapshot, seccomp.fileno(), marker)
            result["isolation_preflight"] = preflight
            if not preflight["passed"]:
                return {**result, "status": "sandbox_unavailable"}
            seccomp.seek(0)
            result["candidate_execution_attempted"] = True
            try:
                capture = _capture_bounded(_command(snapshot, seccomp.fileno(), ["-c", _BOOTSTRAP]),
                                           data, wall_seconds=wall_seconds,
                                           memory_bytes=memory_bytes,
                                           output_limit_bytes=output_limit_bytes,
                                           pass_fds=(seccomp.fileno(),))
            except (OSError, RuntimeError, subprocess.SubprocessError) as exc:
                return {**result, "status": "sandbox_error", "reason": str(exc)}
    result["execution"] = _public_capture(capture)
    if capture["cause"]:
        return {**result, "status": capture["cause"]}
    if capture["returncode"] != 0:
        return {**result, "status": "candidate_error"}
    try:
        output = _strict_json(capture["stdout"].decode("utf-8"))
        if not isinstance(output, dict):
            raise ValueError("Candidate output must be exactly one JSON object.")
    except (ValueError, TypeError, UnicodeError, RecursionError) as exc:
        return {**result, "status": "invalid_output", "reason": str(exc)}
    return {**result, "status": "ok", "output": output}


def probe() -> dict:
    """Check actual controls without running any submitted candidate."""
    result = _base_result()
    try:
        _check_runtime()
    except (OSError, RuntimeError) as exc:
        return {**result, "status": "sandbox_unavailable", "reason": str(exc)}
    with tempfile.TemporaryDirectory(prefix="pdc-probe-") as work:
        work_path = Path(work)
        candidate = work_path / "candidate"
        candidate.mkdir()
        (candidate / "main.py").write_text("# trusted probe placeholder; not executed\n")
        marker = work_path / "host-only-marker"
        marker.write_text("public synthetic isolation fixture\n")
        with tempfile.TemporaryFile() as seccomp:
            seccomp.write(_seccomp_bytes())
            seccomp.flush()
            seccomp.seek(0)
            check = _preflight(candidate, seccomp.fileno(), marker)
    return {**result, "status": "ready" if check["passed"] else "sandbox_unavailable",
            "isolation_preflight": check}


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    subparsers = parser.add_subparsers(dest="command", required=True)
    subparsers.add_parser("probe", help="Run actual isolation controls, no submitted code.")
    run = subparsers.add_parser("run", help="Read one JSON object from stdin; run candidate main.py.")
    run.add_argument("candidate_dir", type=Path)
    run.add_argument("--wall-seconds", type=float, default=5)
    run.add_argument("--memory-bytes", type=int, default=268435456)
    run.add_argument("--output-limit-bytes", type=int, default=65536)
    args = parser.parse_args(argv)
    if args.command == "probe":
        result = probe()
    else:
        raw = sys.stdin.buffer.read(MAX_INPUT_BYTES + 1)
        try:
            if len(raw) > MAX_INPUT_BYTES:
                raise ValueError("Candidate input exceeds 64 KiB.")
            value = _strict_json(raw)
        except (ValueError, UnicodeError, RecursionError) as exc:
            result = {**_base_result(), "status": "invalid_request", "reason": str(exc)}
        else:
            result = run_candidate(args.candidate_dir, value, wall_seconds=args.wall_seconds,
                                   memory_bytes=args.memory_bytes, output_limit_bytes=args.output_limit_bytes)
    print(json.dumps(result, sort_keys=True, indent=2, allow_nan=False))
    if result["status"] in ("ok", "ready"):
        return 0
    return 3 if result["status"] == "sandbox_unavailable" else 2


if __name__ == "__main__":
    raise SystemExit(main())
