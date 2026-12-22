"""Alternative validation of row payments, the search and its residual forests."""

from collections import Counter
import subprocess as sp
from .replay_forest import verify


def replay(build, stages, data, leaves):
    pay = build("replay_pay")
    for record in stages.split("END\n"):
        if record.strip():
            sp.run([pay], text=True, input=record, check=True)
    again = sp.check_output(
        [build("replay"), "0", "1"], text=True, input=data
    ).splitlines()
    assert sorted(again) == sorted(leaves)
    print("replayed", len(again), Counter(map(verify, again)), flush=True)
