"""Recompute the archived stages for one word with both price engines and compare archived transcripts."""

from argparse import ArgumentParser
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
import subprocess
import sys

root = Path(__file__).resolve().parents[1]
parser = ArgumentParser(description=__doc__)
parser.add_argument("note25", type=Path)
parser.add_argument("update", type=Path)
parser.add_argument(
    "--parallel", type=int, default=2, help="concurrent replay commands"
)
parser.add_argument(
    "--word", choices=("0101000", "0101103", "0100103"), default="0101000"
)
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
final = "last378"
if args.word == "0101103":
    jobs = [
        ("regions1103", "replay", "check", "2 --fast"),
        ("quarters1103", "replay", "check", "--fast"),
        ("regions1103", "confirm", "confirm", "1 --fast"),
        ("rows1103", "replay", "check", "1 --fast"),
        ("rows1103", "confirm", "check", "1 --signed"),
        ("quarters1103", "confirm", "confirm", "1 --fast"),
        ("regions1103", "audit", "audit", ""),
        ("rows1103", "audit", "audit", None),
    ]
    final = "quarters1103"
elif args.word == "0100103":
    jobs = []
    for stage in ("close210", "quarters250", "close150"):
        jobs.append((stage, "replay", "check", "--fast"))
    for stage in ("force126", "force100", "locate210", "case150", "case250"):
        jobs.extend(
            [
                (stage, "replay", "check", "2 --fast"),
                (stage, "confirm", "confirm", "1 --fast"),
                (stage, "audit", "audit", "" if stage == "locate210" else None),
            ]
        )
    for stage in ("close150", "close210", "quarters250"):
        jobs.extend(
            [
                (stage, "confirm", "confirm", "1 --fast"),
                (stage, "audit", "audit", ""),
            ]
        )
    jobs.extend(
        [
            ("strong250", "replay", "check", "2 --fast"),
            ("strong250", "confirm", "confirm", "--fast"),
            ("strong250", "audit", "audit", None),
            ("digit210", "replay", "check", "2 --fast"),
            ("digit210", "audit", "audit", None),
            ("digit210", "exchange", "exchange", None),
            ("join210", "replay", "check", "2 --fast"),
            ("join210", "audit", "audit", None),
            ("join210", "thirds", "thirds", None),
            ("join210", "restore", "restore", "--fast"),
            ("thirds0103", "replay", "check", "1 --fast"),
            ("close210", "transfer", "transfer", "1 --fast"),
        ]
    )
    final = "thirds0103"
with ThreadPoolExecutor(max_workers=args.parallel) as pool:
    list(pool.map(replay, jobs))
replay((final, "audit", "audit", None))
print("PASS")
