"""Recompute the seven stages with both price engines and compare archived transcripts."""

from argparse import ArgumentParser
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import subprocess
import sys

root = Path(__file__).resolve().parents[1]
parser = ArgumentParser(description=__doc__)
parser.add_argument("note25", type=Path)
parser.add_argument("update", type=Path)
parser.add_argument("--parallel", type=int, default=2, help="concurrent replay commands")
args = parser.parse_args()
if args.parallel < 1:
    parser.error("--parallel must be positive")
inputs = [str(args.note25.resolve()), str(args.update.resolve())]


def replay(job):
    folder, transcript, script, flags = job
    cwd = root / folder
    if folder == "row270/quarters":
        cwd = cwd.parent
    cmd = [sys.executable, "-Bu", script + ".py"]
    if flags is not None:
        cmd.extend(inputs + flags.split())
    proc = subprocess.run(cmd, cwd=cwd, check=True, stdout=subprocess.PIPE, text=True)
    file = root / folder / (transcript + ".txt")
    if proc.stdout.splitlines() != file.read_text().splitlines():
        raise ValueError(f"Different transcript for {file}")
    print("verified", file.relative_to(root), flush=True)


jobs = [
    ("regions1000", "replay", "check", "1 --fast"),
    ("lift270", "replay", "check", "--fast"),
    ("rows180", "confirm", "confirm", "1"),
    ("regions1000", "confirm", "confirm", "1 --fast"),
    ("row270", "replay", "check", "1 --fast"),
    ("row270", "confirm", "check", "1"),
    ("row270/quarters", "replay", "quarters", "--fast"),
    ("row270/quarters", "confirm", "quarters", "--confirm --fast"),
    ("rows180", "replay", "check", "--fast"),
    ("all270", "replay", "check", "1 --fast"),
    ("all270", "confirm", "check", "1 --signed"),
    ("lift270", "confirm", "confirm", "1 --fast"),
    ("last378", "replay", "check", "--fast"),
    ("last378", "confirm", "confirm", "1 --fast"),
    ("regions1000", "audit", "audit", ""),
    ("all270", "audit", "audit", None),
]
with ThreadPoolExecutor(max_workers=args.parallel) as pool:
    list(pool.map(replay, jobs))
replay(("last378", "audit", "audit", None))
print("PASS")
