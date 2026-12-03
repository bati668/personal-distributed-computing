#!/usr/bin/env python3
"""Foundation tests, not independent evaluation or proof of isolation.

Snapshot and process-limit tests use real filesystem/process operations. Tests
with ``mock_`` in their names explicitly simulate controls/child output. The
real probe reports whether all isolation controls are supported by this host.
"""

import hashlib
import json
import os
from pathlib import Path
import struct
import sys
import tempfile
import unittest
from unittest import mock

sys.path.insert(0, str(Path(__file__).resolve().parent))
import sandbox


class SnapshotTests(unittest.TestCase):
    def setUp(self):
        self.work = tempfile.TemporaryDirectory(prefix="pdc-snapshot-test-")
        self.root = Path(self.work.name)
        self.source = self.root / "source"
        self.source.mkdir()
        (self.source / "main.py").write_text("print('{}')\n")
        self.destination = self.root / "snapshot"
        self.destination.mkdir()

    def tearDown(self):
        self.work.cleanup()

    def snapshot(self):
        return sandbox._snapshot(self.source, self.destination)

    def test_stable_content_hash_and_real_copy(self):
        first = self.snapshot()
        (self.source / "main.py").write_text("raise RuntimeError('source changed later')\n")
        self.assertEqual((self.destination / "main.py").read_text(), "print('{}')\n")
        self.assertEqual(first["files"][0]["sha256"], hashlib.sha256(b"print('{}')\n").hexdigest())
        self.assertEqual(first["sha256"], hashlib.sha256(sandbox._json_bytes(first["files"])).hexdigest())

    def test_reject_missing_or_empty_entrypoint(self):
        (self.source / "main.py").write_text("")
        with self.assertRaises(sandbox.CandidateRejected):
            self.snapshot()

    def test_reject_symlink_file_without_reading_target(self):
        (self.source / "link.py").symlink_to("/not/a/real/target")
        with self.assertRaises(sandbox.CandidateRejected):
            self.snapshot()

    def test_reject_symlink_directory_component(self):
        alias = self.root / "alias"
        alias.symlink_to(self.source, target_is_directory=True)
        with self.assertRaises(sandbox.CandidateRejected):
            sandbox._snapshot(alias, self.destination)

    def test_reject_hardlink(self):
        os.link(self.source / "main.py", self.source / "linked.py")
        with self.assertRaises(sandbox.CandidateRejected):
            self.snapshot()

    def test_reject_fifo_without_waiting_for_a_writer(self):
        os.mkfifo(self.source / "pipe")
        with self.assertRaises(sandbox.CandidateRejected):
            self.snapshot()

    def test_reject_large_file_before_reading(self):
        with (self.source / "large").open("wb") as stream:
            stream.truncate(sandbox.MAX_FILE_BYTES + 1)
        with self.assertRaises(sandbox.CandidateRejected):
            self.snapshot()

    def test_reject_too_many_entries(self):
        (self.source / "extra.py").write_text("x=1\n")
        with mock.patch.object(sandbox, "MAX_ENTRIES", 1):
            with self.assertRaises(sandbox.CandidateRejected):
                self.snapshot()

    def test_reject_nested_holdout_before_contents_are_read(self):
        holdout = self.source / "evaluation" / "holdout"
        holdout.mkdir(parents=True)
        with self.assertRaisesRegex(sandbox.CandidateRejected, "Holdout"):
            self.snapshot()

    def test_detect_change_during_snapshot(self):
        original_read = os.read
        changed = False

        def mutate(fd, count):
            nonlocal changed
            data = original_read(fd, count)
            if data and not changed:
                changed = True
                with (self.source / "main.py").open("ab") as stream:
                    stream.write(b"# changed while read\n")
            return data

        with mock.patch.object(sandbox.os, "read", side_effect=mutate):
            with self.assertRaises(sandbox.CandidateRejected):
                self.snapshot()


class RunnerControlTests(unittest.TestCase):
    def setUp(self):
        self.work = tempfile.TemporaryDirectory(prefix="pdc-runner-test-")
        self.source = Path(self.work.name)
        (self.source / "main.py").write_text("print('{}')\n")

    def tearDown(self):
        self.work.cleanup()

    def test_reject_invalid_limits_and_nonfinite_input_before_launch(self):
        with mock.patch.object(sandbox, "_capture_bounded") as capture:
            for limits in ({"wall_seconds": float("nan")}, {"wall_seconds": 0},
                           {"memory_bytes": 1}, {"output_limit_bytes": 0}):
                self.assertEqual(sandbox.run_candidate(self.source, {}, **limits)["status"], "invalid_request")
            self.assertEqual(sandbox.run_candidate(self.source, {"bad": float("nan")})["status"], "invalid_request")
            self.assertEqual(sandbox.run_candidate(self.source, {"large": "x" * 70_000})["status"], "invalid_request")
            capture.assert_not_called()

    def test_mock_failed_preflight_never_launches_candidate(self):
        with mock.patch.object(sandbox, "_check_runtime"), \
                mock.patch.object(sandbox, "_preflight", return_value={"passed": False}), \
                mock.patch.object(sandbox, "_capture_bounded") as capture:
            result = sandbox.run_candidate(self.source, {})
        self.assertEqual(result["status"], "sandbox_unavailable")
        self.assertFalse(result["candidate_execution_attempted"])
        capture.assert_not_called()

    def test_mock_success_still_uses_bubblewrap_only(self):
        output = {"returncode": 0, "stdout": b'{"value": 3}\n', "stderr": b"",
                  "cause": None, "wall_seconds": 0.01}
        with mock.patch.object(sandbox, "_check_runtime"), \
                mock.patch.object(sandbox, "_preflight", return_value={"passed": True}), \
                mock.patch.object(sandbox, "_capture_bounded", return_value=output) as capture:
            result = sandbox.run_candidate(self.source, {"input": 2})
        self.assertEqual(result["status"], "ok")
        self.assertEqual(result["output"], {"value": 3})
        self.assertTrue(result["candidate_execution_attempted"])
        self.assertEqual(capture.call_args.args[0][0], str(sandbox.BWRAP))
        self.assertEqual(capture.call_count, 1)

    def test_mock_reject_invalid_json_or_nonobject_output(self):
        for data in (b"not json", b"[]", b"{} {}", b'{"x":NaN}', b"\xff",
                     b'{"x":1e999}', b'{"x":[{"y":-1e999}]}', b'{"x":1,"x":2}'):
            output = {"returncode": 0, "stdout": data, "stderr": b"", "cause": None, "wall_seconds": 0}
            with mock.patch.object(sandbox, "_check_runtime"), \
                    mock.patch.object(sandbox, "_preflight", return_value={"passed": True}), \
                    mock.patch.object(sandbox, "_capture_bounded", return_value=output):
                self.assertEqual(sandbox.run_candidate(self.source, {})["status"], "invalid_output")

    def test_no_unsafe_command_options_or_repository_mount(self):
        command = sandbox._command(Path("/synthetic/snapshot"), 7, ["-c", "pass"])
        for required in ("--unshare-user", "--unshare-net", "--unshare-pid", "--new-session",
                         "--clearenv", "--cap-drop", "--seccomp", "--disable-userns",
                         "--assert-userns-disabled", "--remount-ro"):
            self.assertIn(required, command)
        for forbidden in ("--share-net", "--not-a-security-boundary", "--bind", "--dev-bind",
                          "--bind-try", "--ro-bind-try", "--unshare-user-try"):
            self.assertNotIn(forbidden, command)
        mounts = [(command[i + 1], command[i + 2]) for i, word in enumerate(command) if word == "--ro-bind"]
        self.assertEqual(mounts[-1], ("/synthetic/snapshot", "/candidate"))
        self.assertTrue(all(b in ("/usr", "/lib", "/lib64") and a == str(Path(b).resolve())
                            for a, b in mounts[:-1]))

    def test_seccomp_filter_has_architecture_and_x32_guards(self):
        data = sandbox._seccomp_bytes()
        instructions = [struct.unpack("=HBBI", data[i:i + 8]) for i in range(0, len(data), 8)]
        self.assertEqual(instructions[1][3], 0xC000003E)
        self.assertEqual(instructions[4][3], 0x40000000)
        for number in (29, 30, 31, 41, 56, 57, 58, 64, 101, 165, 220, 240,
                       272, 308, 319, 425, 435, 438, 447):
            self.assertIn((0x15, 0, 1, number), instructions)

    def test_mock_probe_requires_all_boolean_controls(self):
        output = {"returncode": 0, "stdout": b'{"checks":{"socket_denied":true}}',
                  "stderr": b"", "cause": None, "wall_seconds": 0}
        with mock.patch.object(sandbox, "_capture_bounded", return_value=output):
            result = sandbox._preflight(self.source, 7, self.source / "marker")
        self.assertFalse(result["passed"])

    def test_real_probe_is_honest_about_host_support(self):
        result = sandbox.probe()
        self.assertIn(result["status"], ("ready", "sandbox_unavailable"))
        self.assertFalse(result["candidate_execution_attempted"])
        self.assertFalse(result["independent_evaluation"])
        self.assertFalse(result["holdout_accessed"])
        if result["status"] == "ready":
            self.assertTrue(result["isolation_preflight"]["passed"])
        else:
            self.assertTrue(result.get("reason") or not result["isolation_preflight"]["passed"])


class RealProcessLimitTests(unittest.TestCase):
    """Trusted child scripts test the bounded collector, not namespace isolation."""

    def launch(self, source, wall=1, limit=256, data=b""):
        return sandbox._capture_bounded([str(sandbox.PYTHON), "-I", "-S", "-c", source], data,
                                        wall_seconds=wall, memory_bytes=128 * 1024 * 1024,
                                        output_limit_bytes=limit)

    def test_combined_stdout_and_stderr_limit(self):
        result = self.launch("import os;os.write(1,b'a'*160);os.write(2,b'b'*160)")
        self.assertEqual(result["cause"], "output_limit")
        self.assertEqual(len(result["stdout"]) + len(result["stderr"]), 256)

    def test_wall_timeout_after_child_closes_output_pipes(self):
        result = self.launch("import os,time;os.close(1);os.close(2);time.sleep(30)", wall=0.15)
        self.assertEqual(result["cause"], "timeout")
        self.assertLess(result["wall_seconds"], 2)

    def test_wall_timeout_with_open_pipes(self):
        result = self.launch("import time;time.sleep(30)", wall=0.15)
        self.assertEqual(result["cause"], "timeout")
        self.assertLess(result["wall_seconds"], 2)
        self.assertFalse(sandbox._public_capture(result)["output_complete"])

    def test_nonblocking_input_larger_than_pipe_capacity(self):
        data = b"x" * 60_000
        result = self.launch("import sys;data=sys.stdin.buffer.read();print(len(data))", data=data)
        self.assertIsNone(result["cause"])
        self.assertEqual(result["returncode"], 0)
        self.assertEqual(result["stdout"].strip(), b"60000")

    def test_actual_address_space_limit(self):
        result = self.launch("try:\n b=bytearray(256*1024*1024)\nexcept MemoryError:\n print('bounded')")
        self.assertEqual(result["returncode"], 0)
        self.assertEqual(result["stdout"].strip(), b"bounded")

    def test_environment_credentials_not_inherited_by_launcher(self):
        with mock.patch.dict(os.environ, {"PDC_SYNTHETIC_SECRET": "synthetic-test-only"}):
            result = self.launch("import os;print('PDC_SYNTHETIC_SECRET' in os.environ)")
        self.assertEqual(result["stdout"].strip(), b"False")

    def test_real_seccomp_filter_loads_and_denies_socket_and_fork(self):
        # Trusted, bounded child only. It adds restrictions to itself and never
        # attempts a connection or executes submitted candidate code.
        source = """import ctypes,errno,json,os,socket,sys
class Program(ctypes.Structure):
    _fields_=[('length',ctypes.c_ushort),('filter',ctypes.c_void_p)]
data=bytes.fromhex(sys.argv[1])
buffer=ctypes.create_string_buffer(data)
program=Program(len(data)//8,ctypes.cast(buffer,ctypes.c_void_p))
libc=ctypes.CDLL(None,use_errno=True)
libc.prctl.argtypes=[ctypes.c_int,ctypes.c_ulong,ctypes.c_void_p,ctypes.c_ulong,ctypes.c_ulong]
if libc.prctl(38,1,None,0,0) or libc.prctl(22,2,ctypes.byref(program),0,0):
    print(json.dumps({'unsupported_errno':ctypes.get_errno()}))
    sys.exit(0)
checks={}
try: s=socket.socket(socket.AF_INET,socket.SOCK_STREAM)
except OSError as e: checks['socket_denied']=e.errno==errno.EPERM
else:
    s.close()
    checks['socket_denied']=False
try: pid=os.fork()
except OSError as e: checks['fork_denied']=e.errno==errno.EPERM
else:
    if pid==0: os._exit(0)
    os.waitpid(pid,0)
    checks['fork_denied']=False
print(json.dumps(checks))
"""
        result = sandbox._capture_bounded(
            [str(sandbox.PYTHON), "-I", "-S", "-c", source, sandbox._seccomp_bytes().hex()],
            b"", wall_seconds=1, memory_bytes=128 * 1024 * 1024, output_limit_bytes=1024)
        self.assertEqual(result["returncode"], 0, result["stderr"])
        decoded = json.loads(result["stdout"])
        if "unsupported_errno" in decoded:
            self.skipTest("Host refused additional seccomp filter: errno " + str(decoded["unsupported_errno"]))
        self.assertEqual(decoded, {"socket_denied": True, "fork_denied": True})


if __name__ == "__main__":
    unittest.main(verbosity=2)
