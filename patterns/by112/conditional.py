"""Verify 330 and 550 only under the restriction on the location of 96."""

import sys
from check import here, run
from by112.audit import run as audit

if __name__ == "__main__":
    folder = here / "outside96"
    if "--audit" in sys.argv:
        assert sys.argv[1] in ("330", "550")
        audit(folder)
    else:
        run(folder, outside96=True)
