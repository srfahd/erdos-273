"""Compare the oneFull transcripts and reproduce them in isolated processes."""
from argparse import ArgumentParser
from concurrent.futures import ThreadPoolExecutor, as_completed
from difflib import unified_diff
from pathlib import Path
import subprocess
import sys

import cases

if not __debug__:
    raise RuntimeError("Enable assertions")


def compare(group, script, output, *args):
    folder = cases.root / group
    name = f"{group}/{output}.txt"
    expected = (folder / (output + ".txt")).read_bytes()
    actual = subprocess.check_output(
        [sys.executable, "-B", script + ".py", *args], cwd=folder
    )
    if expected != actual:
        diff = unified_diff(expected.decode().splitlines(), actual.decode().splitlines(),
                            name, "computed", lineterm="")
        raise ValueError("\n".join(diff))
    return name


def jobs(inputs):
    groups = cases.enumerate_cases()
    # Longest comparisons first so other processes can run in parallel.
    for group in sorted(groups, key=lambda g: -len(groups[g])):
        if inputs:
            for mode in ("fast", "signed"):
                yield group, "check", mode, *inputs, "--" + mode
            if group == "sixQuarters":
                yield group, "split", "split", *inputs, "--signed"
        yield group, "audit", "audit"
        if group in ("side280", "joint378", "right420", "thirds270",
                     "thirds420", "odd88R0", "together"):
            yield group, "physical", "physical"
        if group == "together":
            yield group, "prefix", "prefix"


def main():
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--parallel", type=int, default=2)
    parser.add_argument("--full", nargs=2, type=Path, metavar=("NOTE25", "UPDATE"),
                        help="also reevaluate every weighted comparison in both modes")
    args = parser.parse_args()
    inputs = [p.resolve(strict=True) for p in (args.full or ())]
    print("MATCH", compare("oneFull", "cases", "cases"), flush=True)
    with ThreadPoolExecutor(max_workers=args.parallel) as pool:
        futures = [pool.submit(compare, *job) for job in jobs(inputs)]
        for future in as_completed(futures):
            print("MATCH", future.result(), flush=True)
    print("PASS", 1 + len(futures), "transcripts")


if __name__ == "__main__":
    main()
