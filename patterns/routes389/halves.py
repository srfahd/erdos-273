"""Diagnostic with separate binary halves on the paths where 70 serves the small parity."""

from pathlib import Path
import sys

word = sys.argv.pop(4)
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from force389 import search
from high389 import prices

search.screen.K, search.screen.E = prices.table(search.update, search.screen)
search.init(6)
search.probe.U = search.U
search.probe.C = search.C
assert word in ("0100130", "0100133", "0101130")
commands = " ".join(
    word + b + (":18" if b == "-11" and word != "0100130" else ":6")
    for b in ("", "-00", "-01", "-10", "-11")
)
search.run("two", commands)
