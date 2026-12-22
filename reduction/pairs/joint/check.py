"""Reproduce the two unrestricted tables and the conditional counts."""

import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent


def run():
    with tempfile.TemporaryDirectory() as work:
        tmp = Path(work)
        exe = tmp / "sieve"
        subprocess.run(
            [
                os.environ.get("CXX", "c++"),
                "-O3",
                "-std=c++17",
                "-ftrapv",
                str(ROOT / "sieve19.cpp"),
                "-o",
                str(exe),
            ],
            check=True,
        )
        for flag in [False, True]:
            reference = ROOT / ("placement.txt" if flag else "uniform.txt")
            if flag:
                shutil.copyfile(ROOT.parents[1] / "test/prices.txt", tmp / "prices.txt")
            for p in (13, 17, 113, 117, 119, 19):
                cmd = [str(exe), str(p)] + (["weighted"] if flag else [])
                print("sieving", reference.name, p, flush=True)
                b = subprocess.check_output(cmd, cwd=tmp)
                (tmp / f"tbl{p}").write_bytes(b)
            out = subprocess.check_output(
                [sys.executable, "-B", str(ROOT / "joint.py")], cwd=tmp
            )
            assert out == reference.read_bytes()
            print("PASS", reference.name, flush=True)
            if "--direct" in sys.argv:
                (tmp / "joint.txt").write_bytes(out)
                subprocess.run(
                    [sys.executable, "-B", str(ROOT / "control.py")],
                    cwd=tmp,
                    check=True,
                )
        actual = subprocess.check_output(
            [sys.executable, "-B", str(ROOT / "count.py")], cwd=tmp
        )
        assert actual == (ROOT / "count.txt").read_bytes()
        print("PASS count.txt", flush=True)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    run()
