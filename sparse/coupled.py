"""Join the unrestricted six-row policy through 29 to the pair table from 31 on."""

from fractions import Fraction as F
from math import gcd
from pathlib import Path
from tempfile import TemporaryDirectory
import subprocess as sp
import os
import sys
import transport.check as t
from core import Q
from sparse.check import errors, mult, outside, read, tail, weights

BASE = Path(__file__).resolve().parent
GRID = BASE.parent / "transport"
COUNT = 300
TH = F(1, 50000)
TARGET = F(161758, 10**6)


def compile_tables(directory):
    def build(name, source):
        exe = Path(directory) / name
        file = exe.with_suffix(".cpp")
        file.write_text(source)
        sp.run(
            [
                os.environ.get("CXX", "c++"),
                "-O3",
                "-std=c++17",
                "-ftrapv",
                file,
                "-o",
                exe,
            ],
            check=True,
        )
        return exe

    def change(text, old, new, n=1):
        assert text.count(old) == n
        return text.replace(old, new)

    # Recreate just the q<=29 summands of the first pair table.
    early = change((BASE / "stages.cpp").read_text(), "p <= 709", "p <= 29")
    earlyfile = Path(directory) / "early.txt"
    earlyfile.write_text(sp.check_output([build("early", early), "0"], text=True))
    # Keep both conditional caps equal to the pair profile on the early grid.
    grid = change((GRID / "stages.cpp").read_text(), "193, 194", "191, 191", 2)
    grid = change(grid, "158, 164, 157, 152, 166", "157, 162, 170, 174, 191")
    grid = change(grid, "i <= 18", "i <= 9")
    out = sp.check_output([build("grid", grid)], text=True)
    for record in out.split("END")[:-1]:
        p, a, b, _, _ = map(int, record.split()[:5])
        assert a == b == mult(p) * 100

    # Include the exceptional charge in the lower-bound search at every prefix.
    search = change(
        (GRID / "search.cpp").read_text(),
        "vector<Tag> tags;",
        """
vector<Tag> tags;
struct Penalty { const vector<B>*cells; vector<I> costs; };
vector<Penalty> fees;
I fixedcost;
""",
    )
    search = change(
        search,
        " assert(cin);",
        """
 cin>>fixedcost>>n;
 while(n--){
   int g;cin>>g;
   vector<I> costs(L/g+1);
   for(auto&v:costs)cin>>v;
   fees.push_back({&cols(g),costs});
 }
 assert(cin);
""",
    )
    search = change(
        search,
        "goal-loss;",
        """goal-loss+fixedcost;
 for(auto&fee:fees){
   int top=fee.costs.size()-1;
   int low=top;
   for(auto&m:*fee.cells){
     low=min(low,int((m&U).count()));if(!low)break;
   }
   need+=fee.costs[top-low];
 }
""",
    )
    return read(earlyfile), out, build("search", search)


def later(m):
    for p in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29):
        while m % p == 0:
            m //= p
    return m > 1


def penalties():
    outside()
    active = [(gcd(m, Q), w) for m, w in weights(709) if w > TH and later(m)]
    rows = []
    for g in sorted(set(g for g, w in active)):
        ws = [w for d, w in active if d == g]
        size = Q // g
        costs = [
            -(-sum(max(0, x * k / size - TH) for x in ws) * t.H // 1)
            for k in range(size + 1)
        ]
        rows.append(" ".join(map(str, [g, *costs])))
    assert t.H % 50000 == 0
    return f"{COUNT * t.H // 50000} {len(rows)}\n" + "\n".join(rows) + "\n"


def run():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    with TemporaryDirectory() as directory:
        early, out, exe = compile_tables(directory)
        t.PRIMES = (11, 13, 17, 19, 23, 29)
        t.TARGET = TARGET
        raw, credit, tags, shells = t.tables(out)
        all_first = read(sys.argv[1])
        second = read(sys.argv[2])
        for g in shells:
            x = all_first[g] - early[g]
            assert x >= 0
            raw += x
            n = sum(gcd(i, Q) == g for i in range(Q))
            add = x * t.H // n
            shells[g] = tuple(v + add for v in shells[g])
        raw += sum(second.values()) + sum(errors(709)) + sum(tail())
        print("combined", float(raw), "exception limit", COUNT, flush=True)
        assert raw < 1 + TARGET
        data = t.encode(credit, tags, shells) + penalties()
        leaves = sp.check_output([exe], text=True, input=data).splitlines()
        t.finish(raw, leaves)


if __name__ == "__main__":
    run()
