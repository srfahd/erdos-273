"""Propose fractional assignments. Pass NOTE25 UPDATE OUT_DIR and optionally --even66b."""

from pathlib import Path
import json, sys, gzip
from menu import caps, words

focus = sys.argv.pop() if len(sys.argv) > 4 and sys.argv[-1] in words else None

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from loss0100.search import ws, region60, model

P = 10**11
menu = caps()
a = model("J-555T" if region60 else "3-555T")


def adjust(w, out, P):
    # Pick a single destination for every pure label and remainder group.
    moves = {}
    if w == "0100003":
        moves = {
            5: (432, 3456, 3888, 17496, (1, 1), (1, 55), (1, 77)),
            3: (52488, 139968, 209952, 472392, 839808, (1, 5), (1, 7), (1, 11)),
            0: ((1, 35),),
        }
    if w == "0101000":
        moves = {5: (576,), 3: (1152, 2592, 3888)}
    for pair in out:
        m = tuple(pair[0]) if type(pair[0]) == list else pair[0]
        for z, labels in moves.items():
            if m in labels:
                pair[1] = [[z, P]]


def point():
    out = []
    for m, d in a.lv.items():
        weights = {z: max(0, round(P * float(a.x[j]))) for z, j in d.items()}
        weights[max(weights, key=weights.get)] += P - sum(weights.values())
        out.append([m, [[z, t] for z, t in weights.items() if t]])
    X = [[] for _ in range(6)]
    for z in a.live:
        for i, j in a.z0.items():
            r = a.x[a.cs[z // 3][j]] / a.mu[j]
            if i in a.ps:
                r += a.x[a.ys[z][i]] / a.mu[i]
            p = max(0, round(float(r / a.units) * P * 0.99999))
            for f in ws.rows.forms():
                if f[-1][0] == i:
                    p = max(p, -sum(X[z][j] * s for j, s in f[:-1]))
            X[z].append(p)
    adjust(w, out, P)
    return [out, X]


smoothing = 9 if focus == "0100003" else 0
root = Path(__file__).resolve().parents[1]
if focus == "0100003":
    seeds = sorted(
        path
        for folder in ("even66", "even66b", "odd88", "agree")
        for path in (root / folder).glob("*.gz")
        if path.name.endswith(("-555T.gz", "-333T.gz", "-LSX.gz"))
    )
    for path in seeds:
        for record, _ in json.load(gzip.open(path)):
            if record[0] == "p":
                a.add(
                    record[1],
                    tuple(record[3:6]),
                    ws.np.array([a.ids[v] for v in record[-1]], ws.np.int32),
                )
avg = None
for w in ((focus,) if focus else words):
    if int(w[3]) != region60:
        continue
    for m in (30, 42, 22, 60, 66, 70, 88):
        for j in a.lv[m].values():
            a.opt.changeColBounds(j, 0.0, 1.0)
    a.fix(ws.fix(w))
    for it in range(150 if focus else 42):
        v = a.primal()
        if smoothing:
            avg = a.x.copy() if avg is None else avg + (a.x - avg) / smoothing
            a.x = avg.copy()
            v = a.x[0]
        a.opt.setOptionValue("presolve", "off")
        a.opt.setOptionValue("solver", "simplex")
        floor = 10
        for z in a.live:
            x = a.x[a.mcols[z]]
            order = ws.np.argsort(-x, kind="stable").astype(ws.np.int32)
            scores = []
            for c in menu[z]:
                row, b = a.lowbase(z, *c)
                val = sum(q * a.x[j] for j, q in row.items()) - b - v
                if val < 0.08:
                    val += x @ a.eval((z, *c, 5, 0), order)
                scores.append((val, c))
            floor = min(floor, min(scores)[0])
            for gap, c in sorted(scores)[:9]:
                if gap < (0.005 if smoothing else 0.0005):
                    a.add(z, c, order)
        print(w, it + 1, round(float(v), 8), round(float(floor), 8), flush=True)
        if floor > 0.0005:
            (ws.folder / (w + ".json")).write_text(
                json.dumps(point(), separators=(",", ":")) + "\n"
            )
            break
        if v > 0:
            break
