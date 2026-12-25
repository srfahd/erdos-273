"""One-command replay of the conditionally excluded pairs and new restrictions."""

import argparse
from pathlib import Path
import subprocess
import sys

here = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("note25", type=Path)
parser.add_argument("--fast", action="store_true")
a = parser.parse_args()
stages = [
    "case339/roots.py",
    "adaptive339/check.py",
    "case339/pairs.py",
    "even339/check.py",
    "mixed339/check.py",
    "meet339/check.py",
    "mandatory339/check.py",
    "cut60/check.py",
    "parity339/check.py",
    "odd108/check.py",
    "cut339/check.py",
    "halves339/check.py",
    "enclosed339/check.py",
    "residual339/count.py",
    "mode0/check.py",
    "mode0/extend.py",
]
for stage in stages:
    print("Checking", stage, flush=True)
    args = [sys.executable, "-Bu", str(here.parent / stage), str(a.note25.resolve())]
    if a.fast:
        args.append("--fast")
    if stage.startswith("mode0/"):
        args.append("--compact")
    subprocess.run(args, check=True)
for script in ("independent.py", "relabel.py"):
    subprocess.run([sys.executable, "-B", str(here / script)], check=True)
print("All stages passed")
