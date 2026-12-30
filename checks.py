"""Offline release checks. Run from the repository root with ./verify.sh."""

import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys


def require(condition, label):
    if not condition:
        raise SystemExit(f"FAIL: {label}")


def digest(data):
    return hashlib.sha256(data).hexdigest()


def check_tree():
    names = subprocess.check_output(["git", "ls-files", "-z"]).decode().split("\0")[:-1]
    require(not subprocess.check_output(["git", "ls-files", "--others", "-z"]),
            "untracked files")
    manifest = []
    for name in sorted(names):
        path = Path(name)
        require(path.is_file() and not path.is_symlink(), f"expected regular file {name}")
        data = path.read_bytes()
        require(not re.search(rb"/(?:home|Users)/", data), f"home path in {name}")
        if name != "SHA256SUMS":
            manifest.append(f"{digest(data)}  {name}\n")
    require("".join(manifest) == Path("SHA256SUMS").read_text(), "checksum coverage")
    print("PASS tracked files, home paths and checksum coverage")


def check_statement():
    data = Path("reference/458.lean").read_bytes()
    require(digest(data) == "893fc8921c806d79a3822d1f99d215e519dece4bb73e48b614f95908673622f2",
            "pinned Formal Conjectures file")
    text = " ".join(data.decode().split())
    require("def lcm_upto (n : ℕ) : ℕ := (Finset.Icc 1 n).lcm id" in text,
            "LCM definition")
    require("theorem erdos_458 : ∀ k : ℕ, lcm_upto ((k + 1).nth Prime - 1) "
            "< k.nth Prime * lcm_upto (k.nth Prime) := by sorry" in text,
            "consecutive prime statement")
    print("PASS pinned statement (text only)")


def run(script, *args, status=0):
    proc = subprocess.run([sys.executable, "-IB", str(script), *args], stdout=subprocess.PIPE)
    require(proc.returncode == status,
            f"{script} {args} exited {proc.returncode}, expected {status}: {proc.stdout!r}")
    return proc.stdout


def check_suite(name, cases):
    script = Path(name)
    folder = script.parent
    output = run(script)
    values = json.loads(output.splitlines()[-1])
    constants = json.loads((folder / "constants.json").read_text())
    require(constants["script"] == script.name and
            constants["script_sha256"] == digest(script.read_bytes()), f"{name} source binding")
    if folder == Path("windows"):
        require(constants["range_sha256"] == digest((folder / "range.cpp").read_bytes()),
                "separator source binding")
    require(json.dumps(values, sort_keys=True) == json.dumps(constants["constants"], sort_keys=True),
            f"{name} recomputed constants")
    report = (folder / "report.md").read_text()
    pairs = re.findall(r"<!-- const:(\w+) -->([^<]+)<!-- /const -->", report)
    require(sorted(pairs) == sorted((k, str(v)) for k, v in values.items()),
            f"{name} report bindings")
    receipt = json.loads((folder / "gate0_receipt.json").read_text())
    require(receipt == dict(script_sha256=constants["script_sha256"], stdout_sha256=digest(output),
                            exit_code=0, fault_cases=list(cases)), f"{name} receipt")
    for case, message in cases.items():
        args = [] if case == "strict_bound" else [case]
        fault = run(script, "--self-test", "fault", *args, status=10)
        require(fault.decode().strip() == "VIOLATION: " + message, f"{name} {case} fault")
        restored = run(script, "--self-test", "control", *args)
        require(restored.decode().split() == ["CONTROL_OK", *args], f"{name} {case} control")
    print(f"PASS {name}: {len(values)} constants, faults rejected = {len(cases)}, controls restored = {len(cases)}")


if __name__ == "__main__":
    check_tree()
    check_statement()
    check_suite("patterns/verify.py", {
        "strict_bound": '{"p": 7, "P": 11, "R": 6, "strict_bound": 6}',
    })
    check_suite("frontier/verify_458_frontier.py", {
        "scan": "scan (7, 11)",
        "gap": "gap 6/7",
        "threshold": "threshold margin 0",
    })
    check_suite("windows/verify.py", {
        "equality": "E458-B: 1 prime gaps with R >= p",
        "maximum": "E458-B planted claim: max R/p = 6/7, not 2/3",
        "window": "E458-C: windows [(107, 128, 110, 1, 2)] != []",
    })
