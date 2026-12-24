"""Cross-check the suffix calculation at a small cutoff, without editing the sources."""

import os
import subprocess as sp
from pathlib import Path
from tempfile import TemporaryDirectory

here = Path(__file__).resolve().parent
profile = (here.parents[1] / "adaptive/stages.cpp").read_text()
original = "constexpr I N = 400000000000LL;"
assert profile.count(original) == 1
with TemporaryDirectory() as work:
    tmp = Path(work)
    (tmp / "stages.cpp").write_text(profile.replace(original, "constexpr I N = 64;"))
    (tmp / "extra.cpp").write_text(
        (here / "extra.cpp")
        .read_text()
        .replace("../../adaptive/stages.cpp", "stages.cpp")
    )
    (tmp / "audit.cpp").write_text((here / "extra-audit.cpp").read_text())
    sp.run(
        [
            os.environ.get("CXX", "c++"),
            "-std=c++17",
            "-O3",
            "-ftrapv",
            "audit.cpp",
            "-o",
            "audit",
        ],
        cwd=tmp,
        check=True,
    )
    sp.run([tmp / "audit"], cwd=tmp, check=True)
