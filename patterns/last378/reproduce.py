"""Recompute the archived stages for the selected words with both price engines and compare archived transcripts."""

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
    "--word", choices=("0101000", "0101103", "0100103", "0100000", "remaining"),
    default="0101000", help="remaining checks the new restrictions for 0100100 and 0101100"
)
parser.add_argument(
    "--placements-only",
    action="store_true",
    help="Recheck the 0100103 placement comparisons and their union",
)
args = parser.parse_args()
if args.placements_only and args.word != "0100103":
    parser.error("--placements-only requires --word 0100103")
if args.parallel < 1:
    parser.error("--parallel must be positive")
inputs = [str(args.note25.resolve()), str(args.update.resolve())]


def replay(job):
    folder, transcript, script, flags = job
    cwd = root / folder
    if folder == "row270/quarters":
        cwd = cwd.parent
    cmd = [sys.executable, "-Bu", script + ".py"]
    if isinstance(flags, tuple):
        cmd.extend(flags)
    elif flags is not None:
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
            ("join210", "replay", "check", "2 --fast --paired"),
            ("join210", "audit", "audit", None),
            ("join210", "thirds", "thirds", None),
            ("join210", "restore", "restore", "--fast"),
            ("thirds0103", "replay", "check", "1 --fast"),
            ("close210", "transfer", "transfer", "1 --fast"),
        ]
    )
    for folder in ("digit210", "join210"):
        speed = " --paired" if folder == "join210" else ""
        jobs.append((folder, "555T/replay", "check", "2 --fast --555T" + speed))
        jobs.append((folder, "555T/audit", "audit", ("--555T",)))
    for mode in ("distinct", "shared", "trimdistinct", "trimshared"):
        speed = " --paired" if mode.endswith("shared") else ""
        jobs.append(("more210", mode + "/replay", "check", mode + " 2 --fast" + speed))
        jobs.append(("more210", mode + "/audit", "widths", (mode,)))
    for grid in ("333T", "555T"):
        sub = "" if grid == "333T" else grid + "/"
        flags = ("--555T",) if sub else ()
        fast = "2 --fast --paired " + " ".join(flags)
        for folder in ("half70", "third420"):
            jobs.append((folder, sub + "replay", "check", fast))
            jobs.append((folder, sub + "audit", "audit", ("--fast",) + flags))
        jobs.append(("third420", sub + "density", "density", flags))
        jobs.append(("private40", grid + "/replay", "check", fast))
        jobs.append(
            ("private40", grid + "/octaves", "octaves", ("--fast", "--paired") + flags)
        )
        jobs.append(("private60", grid + "/replay", "check", fast))
        jobs.append(
            ("private60", "../private30/" + grid + "/replay", "check", fast + " --30")
        )
    jobs.extend(
        [
            ("private60", "audit", "audit", None),
            ("private60", "../private30/audit", "audit", ("--30",)),
            ("more70", "full", "check", "2 --fast --paired"),
            ("more70", "rows", "check", "2 --fast --paired --rows"),
            ("more70", "cross", "cross", ("shared",)),
        ]
    )
    jobs.extend(
        [
            ("more70", "density", "density", None),
            ("private60", "more/replay", "check", "2 --fast --paired --more"),
            ("private60", "more/audit", "audit", ("--more",)),
            (
                "private60",
                "../private30/more/replay",
                "check",
                "2 --fast --paired --more --30",
            ),
            ("private60", "../private30/more/audit", "audit", ("--more", "--30")),
            ("more40", "replay", "check", "2 --fast --paired"),
            ("more420", "replay", "check", "2 --fast --paired"),
            ("more420", "audit", "audit", None),
            ("more420", "projections", "projections", None),
            ("more420", "restore", "restore", ("--fast",)),
            ("thirds0103", "example", "example", None),
        ]
    )
    for folder, cuts in (
        ("full331", ("331B", "335B", "551B", "553B")),
        ("by112", ("333B", "555B", "00", "01", "LSX")),
    ):
        for cut in cuts:
            jobs.append((folder, cut + "/replay", "check", cut + " --fast --paired"))
            jobs.append((folder, cut + "/audit", "audit", (cut,)))
    for cut in ("330", "550"):
        jobs.append(
            (
                "by112",
                "outside96/" + cut + "/replay",
                "conditional",
                cut + " --fast --paired",
            )
        )
        jobs.append(
            ("by112", "outside96/" + cut + "/audit", "conditional", (cut, "--audit"))
        )
    for cut in ("35X", "53X", "0S", "10", "11", "1S"):
        jobs.append(("small96", cut + "/replay", "check", cut + " --fast --paired"))
        jobs.append(("small96", cut + "/audit", "audit", (cut,)))
    for cut in ("0S", "10", "11", "1S"):
        jobs.append(
            (
                "small96",
                "large108/" + cut + "/replay",
                "check",
                cut + " --fast --paired --108",
            )
        )
        jobs.append(("small96", "large108/" + cut + "/audit", "audit", (cut, "--108")))
    for pair in ("33", "35", "53", "55"):
        jobs.append(("smallpair", pair + "/replay", "check", pair + " --fast --paired"))
        jobs.append(("smallpair", pair + "/audit", "audit", (pair,)))
    for pair in ("35", "53"):
        jobs.append(("opposite", pair + "/replay", "verify", pair + " --fast --paired"))
    sys.path.insert(0, str(root))
    from opposite.coverage import stages, extensions, last, vertical, pairs, short

    for g in extensions + last + vertical + pairs + short:
        jobs.append(("extend355", g + "/replay", "confirm", g + " --fast --paired"))
    for g in ("K", "W", "M"):
        jobs.append(("extend355", g + "/replay", "refine", g + " --fast --paired"))

    for folder, cuts in stages.items():
        for cut in cuts:
            flag = () if folder == "by112" else ("--" + folder,)
            prefix = ("" if not flag else "../" + folder + "/") + cut + "/"
            jobs.append(
                (
                    "by112",
                    prefix + "replay",
                    "check",
                    " ".join((cut, "--fast", "--paired", *flag)),
                )
            )
            jobs.append(("by112", prefix + "audit", "audit", (cut, *flag)))
    jobs.extend(
        [
            ("opposite", "columns", "columns", None),
            ("opposite", "coverage", "coverage", None),
            ("opposite", "transfer", "transfer", "--fast --paired"),
            ("t355", "replay", "check355", "--fast --paired"),
            ("trials355", "probe", "probe", "--fast --paired"),
            ("t355", "probe", "probe", "--fast --paired"),
            ("t355", "joint", "joint", "--fast --paired"),
            ("t355", "aligned/replay", "aligned/align", "--fast --paired"),
            ("wide33", "ten16/replay", "ten16", "--fast --paired"),
            ("wide33", "replay", "replay", "--fast --paired"),
            ("fine70", "cross/replay", "cross", "--fast --paired"),
            ("fine70", "D/replay", "short", "--fast --paired"),
            ("fine70", "W/replay", "replay", "--fast --paired --vertical"),
            ("fine70", "direct", "direct", ("--fast",)),
            ("fine70", "direct150", "direct150", ("--fast",)),
            ("fine70", "replay", "replay", "--fast --paired"),
            ("fine70", "partition", "partition", None),
            ("m396", "replay", "confirm", "--fast --paired"),
            ("oct240", "replay", "confirm", "--fast --paired"),
        ]
    )
    jobs.extend(
        [
            ("force112", "replay", "check", "--fast --paired"),
            ("quarters1103", "barrier", "barrier", ""),
            ("thirds0103", "remaining", "remaining", None),
        ]
    )
    final = "thirds0103"
elif args.word == "0100000":
    regions = (
        "placeFZ", "second88", "col88", "odd198Z", "odd250Z",
        "loc150Z", "odd150Z", "odd100Z",
    )
    other = ("quarter0000", "expand88", "meet750")
    jobs = [(stage, "replay", "check", "2 --fast") for stage in regions]
    jobs.append(("transfer0000", "replay", "verify", ("--fast",)))
    jobs.extend((stage, "replay", "check", "--fast") for stage in other)
    jobs.extend((stage, "confirm", "confirm", "1 --fast") for stage in regions + other)
    for stage in ("odd150Z", "loc150Z"):
        jobs.append((stage, "orientations", "orientations", "1 --fast"))
    jobs.extend((stage, "audit", "audit", None) for stage in regions + ("expand88",))
    jobs.append(("meet750", "restored", "restore", ("--fast",)))
    jobs.append(("frontier0000", "signed", "compare", "--fast"))
    jobs.append(("frontier0000", "confirm", "confirm", "2 --fast"))
    jobs.append(("meet750", "audit", "audit", None))
    jobs.append(("frontier0000", "audit", "audit", None))
    for stage in ("digit0000", "join0000", "overlap0000"):
        jobs.extend([
            (stage, "replay", "check", "2 --fast"),
            (stage, "confirm", "confirm", "1 --fast"),
            (stage, "audit", "audit", None),
        ])
    jobs.append(("overlap0000", "quarter", "quarter", None))
    for stage in ("chain270Z", "lifts396Z", "both28Z", "merge112Z"):
        jobs.extend([
            (stage, "replay", "check", "1 --fast"),
            (stage, "confirm", "check", "1 --signed"),
            (stage, "audit", "audit", None),
        ])
    for prefix in ("000", "010", "10"):
        jobs.extend([
            ("more198Z", "replay" + prefix, "check", "2 --fast " + prefix),
            ("more198Z", "confirm" + prefix, "check", "2 --signed " + prefix),
        ])
    for script in ("inventory", "widths", "retained_audit"):
        jobs.append(("more198Z", script, script, None))
    final = "more198Z"
elif args.word == "remaining":
    jobs = []
    for stage in (
        "near0100", "trace100", "lifts100", "odd100L", "point70L", "odd150L", "odd210L",
    ):
        jobs.extend([
            (stage, "replay", "check", "2 --fast"),
            (stage, "confirm", "confirm", "1 --fast"),
            (stage, "audit", "audit", None),
        ])
    jobs.extend([
        ("lift555T", "check", "check", None),
        ("lift555T", "direct", "direct", None),
        ("lift555T", "real", "real", ""),
    ])
    final = "lift555T"
recent = [
    ("tail355", "audit", "audit", None),
    ("tail355", "replay", "replay", "--fast --paired"),
    ("third180", "normal", "normal", None),
    ("third180", "replay", "verify", "--fast --paired"),
    ("odd180", "replay", "confirm", "--fast --paired"),
    ("extra180", "replay", "confirm", "--fast --paired"),
    ("double1111", "replay", "verify", "--fast --paired"),
    *[
        ("pairs550", g + "/replay", "plain", g + " --fast --paired")
        for g in ("331D", "335D", "550T", "551D", "553D")
    ],
    ("pairs550", "finish", "finish", "--fast --paired"),
    ("pairs550", "others", "others", "--fast --paired"),
    ("lift1111", "replay", "confirm", "--fast --paired"),
    ("lift331", "replay", "confirm", "--fast --paired"),
    ("lift331", "transfer", "transfer", "--fast --paired"),
    ("lift335", "replay", "confirm", "--fast --paired"),
    ("next180", "contrast", "contrast", "--fast --paired"),
    *[
        ("next180", g + "/replay", "verify", g + " --fast --paired")
        for g in ("331D", "553D", "335D")
    ],
    ("mark336", "replay", "confirm", "--fast --paired"),
    ("private256", "replay", "verify", "--fast --paired"),
    ("mark100", "replay", "confirm", "--fast --paired"),
    ("g333", "replay", "confirm", "--fast --paired"),
    ("g333", "same", "same", "--fast --paired"),
    ("g333", "direct", "direct", "--fast --paired"),
    ("mark100", "partition", "partition", None),
    ("all1111", "replay", "confirm", "--fast --paired"),
    ("all1111", "twin/replay", "twin", "--fast --paired"),
    ("odd333", "replay", "confirm", "--fast --paired"),
    ("odd333", "diagnose", "diagnose", "--fast --paired"),
    ("odd333", "free333", "free333", "--fast --paired"),
    ("case000", "replay", "confirm", "--fast --paired"),
    ("case000", "contrast", "contrast", "--fast --paired"),
    ("case555", "replay", "confirm", "--fast --paired"),
    ("freeT", "replay", "confirm", "--fast --paired"),
    ("pure576", "replay", "confirm", "--fast --paired"),
    ("allT", "exchange", "exchange", None),
    ("pure576", "profiles", "profiles", None),
    ("pure576", "transfer", "transfer", "--fast --paired"),
    ("pure576", "wide/replay", "narrow", "wide --fast --paired"),
    ("pure576", "strip/replay", "narrow", "strip --fast --paired"),
    ("pure576", "next", "next", "--fast --paired"),
    ("pure576", "triple", "triple", None),
    ("pure576", "joint", "joint", "--fast --paired"),
    ("pure576", "companions", "companions", "--fast --paired"),
    ("pure576", "mandatory88", "mandatory88", "--fast --paired"),
    ("pair330", "replay", "confirm", "--fast --paired"),
    ("pair330", "locate", "locate", "--fast --paired"),
    ("pair330", "thirds", "thirds", "--fast --paired"),
    ("marks378", "replay", "verify", "--fast --paired"),
    ("all396", "replay", "verify", "--fast --paired"),
    ("all336", "replay", "verify", "--fast --paired"),
    ("pure576", "odd180", "odd180", "--fast --paired"),
    ("pure576", "whole180", "whole180", "--fast --paired"),
    ("pure576", "partition", "partition", None),
    ("pure576", "first", "first", "--fast --paired"),
    ("lifts330", "replay", "verify", "--fast --paired"),
    ("pure576", "remaining333D", "remaining", "333D --fast --paired"),
    ("pure576", "remaining555D", "remaining", "555D --fast --paired"),
    ("pure576", "inside180", "inside180", "--fast --paired"),
    ("pure576", "outside180", "outside180", "--fast --paired"),
    ("pure576", "G180", "G180", "--fast --paired"),
    ("pure576", "G333", "G333", "--fast --paired"),
    ("pure576", "oct400", "oct400", "--fast --paired"),
    ("pure576", "audit400", "audit400", None),
    ("transfer400", "replay", "verify", "--fast --paired"),
    *[
        ("force750T", g + "/replay", "verify", g + " --fast --paired")
        for g in ("333T", "555T")
    ],
    ("odd180T", "555T/replay", "verify", "555T --fast --paired"),
    ("odd180T", "333T/replay", "three", "--fast --paired"),
    ("odd180T", "digits", "digits", None),
    ("last240T", "audit240", "audit240", None),
    *[
        ("last240T", g, "verify", g + " --fast --paired")
        for g in ("333T", "555T")
    ],
    ("locate280T", "replay", "verify", "--fast --paired"),
    *[
        ("locate420T", g + "/replay", "verify", g + " --fast --paired")
        for g in ("333T", "555T")
    ],
    ("odd180T", "end", "end", "--fast --paired"),
    *[
        ("p240T", g + "/" + transcript, script, g + " --fast --paired")
        for g in ("333T", "555T")
        for transcript, script in (("replay", "verify"), ("child", "child"))
    ],
    *[
        (folder, "replay", "verify", "--fast --paired")
        for folder in ("child280T", "hG555T", "bands810T", "g540T", "away810T")
    ],
    *[
        ("last810T", group + "/replay", "verify", group + " --fast --paired")
        for group in ("S", "R")
    ],
    ("in810T", "replay", "verify", "--fast --paired"),
    ("in810T", "audit810", "audit810", None),
    ("next1011", "replay", "verify", "--fast --paired"),
    ("why336Y", "replay", "verify", "--fast --paired"),
    ("why336Y", "audit", "audit", None),
    ("odd180Y", "replay", "verify", None),
    ("parityY", "replay", "verify", "--fast --paired"),
    ("next180Y", "replay", "verify", "--fast --paired"),
    ("next180Y", "audit", "audit", None),
    ("next180Y", "transfer", "transfer", None),
    ("next180Y", "physical", "physical", None),
    ("away750Y", "replay", "verify", "--fast --paired"),
    ("away750Y", "physical", "physical", None),
    ("large600Y", "replay", "verify", "--fast --paired"),
    ("leaves600Y", "replay", "verify", "--fast --paired"),
    ("leaves600Y", "audit", "audit", None),
    ("move600Y", "replay", "verify", "--fast --paired"),
    ("first600Y", "replay", "verify", "--fast --paired"),
    ("next196Y", "replay", "verify", "--fast --paired"),
    ("even240Y", "replay", "verify", "--fast --paired"),
    ("short240Y", "replay", "verify", "--fast --paired"),
    ("out240Y", "replay", "verify", "--fast --paired"),
    ("quarter001Y", "replay", "verify", "--fast --paired"),
    ("opposite810Y", "replay", "verify", "--fast --paired"),
    ("quarter600Y", "replay", "verify", "--fast --paired"),
    ("odd540Y", "replay", "verify", "--fast --paired"),
    ("odd540Y", "audit", "audit", None),
    ("finishESL", "coverage", "coverage", None),
    ("rest333Y", "replay", "verify", "--fast --paired"),
    ("last333Y", "replay", "verify", "--fast --paired"),
    ("row330Y", "replay", "verify", "--fast --paired"),
    ("severalY", "replay", "verify", "--fast --paired"),
    ("end555Y", "replay", "verify", "--fast --paired"),
    ("end555Y", "overlap", "overlap", None),
    ("end1110Y", "coverage", "coverage", None),
    ("nextFour", "replay", "verify", "--fast --paired"),
    ("small270F", "replay", "verify", "--fast --paired"),
    ("small270E", "replay", "verify", "--fast --paired"),
    ("one198F", "replay", "verify", "--fast --paired"),
    ("where270F", "replay", "verify", "--fast --paired"),
    ("large100F", "replay", "verify", "--fast --paired"),
    ("large1102", "replay", "verify", "--fast --paired"),
    ("loc198F", "coverage", "coverage", None),
    ("loc330F", "replay", "verify", "--fast --paired"),
    ("end100F", "replay", "verify", "--fast --paired"),
    ("loc378F", "replay", "verify", "--fast --paired"),
    ("loc396F", "replay", "verify", "--fast --paired"),
    ("quarter112F", "replay", "verify", "--fast --paired"),
    ("last112F", "replay", "verify", "--fast --paired"),
    ("end110F", "replay", "verify", "--fast --paired"),
    ("last112F", "physical", "physical", None),
    ("finish0103", "audit", "audit", None),
    ("finish0103", "digits110", "digits110", None),
    ("even180Y", "replay", "verify", "--fast --paired"),
    ("even180Y", "audit", "audit", None),
    ("lifts330Y", "replay", "verify", "--fast --paired"),
    ("G180Y", "replay", "verify", "--fast --paired"),
    ("G180Y", "direct", "direct", "--fast --paired"),
    ("G270Y", "replay", "verify", "--fast --paired"),
    ("G270Y", "direct", "direct", "--fast --paired"),
    ("digit1110Y", "replay", "verify", "--fast --paired"),
    ("ninth540", "replay", "verify", "--fast --paired"),
    ("ninth540", "audit", "audit", None),
    ("loc1110Y", "replay", "verify", "--fast --paired"),
    ("oddTwins1111", "replay", "verify", "--fast --paired"),
    ("oddTwins1111", "audit", "audit", None),
    ("evenTwins333", "replay", "verify", "--fast --paired"),
    ("last555T", "replay", "verify", "--fast --paired"),
    ("odd1111T", "replay", "verify", "--fast --paired"),
    ("even1111T", "replay", "verify", "--fast --paired"),
    ("even1111T", "extra", "extra", "--fast --paired"),
    ("even1111T", "audit", "audit", None),
    ("twins1111", "replay", "verify", "--fast --paired"),
    ("loc1111", "replay", "verify", "--fast --paired"),
    ("finish1011", "replay", "verify", "--fast --paired"),
    *[
        ("third1011", g + "/replay", "verify", g + " --fast --paired")
        for g in ("333T", "555T")
    ],
    ("finish1011", "audit", "audit", None),
    ("one1011", "replay", "verify", "--fast --paired"),
    ("small1011", "replay", "verify", "--fast --paired"),
    ("zero1011", "replay", "verify", "--fast --paired"),
    ("small1111", "replay", "verify", "--fast --paired"),
    ("zero1111", "replay", "verify", "--fast --paired"),
    ("where180T", "replay", "verify", "--fast --paired"),
    ("inside180T", "partition", "partition", None),
    ("inside180T", "replay", "verify", "--fast --paired"),
    ("outside180T", "partition", "partition", None),
    ("outside180T", "replay", "verify", "--fast --paired"),
    *[
        ("common180T", g + "/replay", "verify", g + " --fast --paired")
        for g in ("330T", "331T", "335T", "551T", "553T")
    ],
    *[
        ("bothD", g + "/replay", "confirm", g + " --fast --paired")
        for g in ("333D", "555D")
    ],
    *[
        ("allT", g + "/replay", "verify", g + " --fast --paired")
        for g in ("330T", "331T", "333T", "335T", "551T", "553T", "555T")
    ],
]
if args.word == "0100103":
    jobs.extend(recent)
if args.placements_only:
    jobs = [
        j
        for j in jobs
        if j[0]
        in (
            "small96",
            "smallpair",
            "opposite",
            "by112",
            "t355",
            "trials355",
            "extend355",
            "oct240",
            "m396",
            "fine70",
            "wide33",
        )
        or j[:2] == ("thirds0103", "remaining")
        or j in recent
    ]
with ThreadPoolExecutor(max_workers=args.parallel) as pool:
    list(pool.map(replay, jobs))
if not args.placements_only:
    replay((final, "audit", "audit", None))
print("PASS")
