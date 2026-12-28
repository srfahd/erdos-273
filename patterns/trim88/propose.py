"""Produce a candidate fractional point for the finite SS relaxation."""

import json

P = 10**11


def solve(a, ws):
    # Rebuild for the second word to give it the same initial bank of tests.
    result = {}
    for number, w in enumerate(("0000100", "0001100")):
        if number:
            a = ws.Full()
            a.fix({28: 0, 40: 0})
            for m in (162, 486):
                for z in (0, 1):
                    a.opt.changeColBounds(a.lv[m][z], 0, 0)
            for k in initial:
                if k[0] == "p":
                    a.add(
                        k[1],
                        k[3:6],
                        ws.np.array([a.ids[v] for v in k[-1]], ws.np.int32),
                    )
            a.opt.setOptionValue("presolve", "on")
            a.opt.setOptionValue("solver", "ipm")
        else:
            initial = list(a.keys)
        a.fix(ws.fix(w))
        for it in range(60):
            v = a.primal()
            a.opt.setOptionValue("presolve", "off")
            a.opt.setOptionValue("solver", "simplex")
            floor = 10
            for z in a.live:
                x = a.x[a.mcols[z]]
                o = ws.np.argsort(-x, kind="stable").astype(ws.np.int32)
                menu = set(a.cap0)
                for k in a.keys:
                    if k[0] == "p" and k[1] == z:
                        menu.add(k[3:6])
                vals = []
                for c in sorted(menu):
                    r, b = a.lowbase(z, *c)
                    val = sum(q * a.x[j] for j, q in r.items()) - b - v
                    if val < 0.08:
                        val += x @ a.eval((z, *c, 5, 0), o)
                    vals.append((val, c))
                floor = min(floor, min(vals)[0])
                for gap, c in sorted(vals)[:8]:
                    if gap < 0.01:
                        a.add(z, c, o)
            print(w, it + 1, v, floor, flush=True)
            if floor > 0.01:
                break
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
                p = max(0, round(float(r / a.units) * P * 0.999))
                for f in ws.rows.forms():
                    if f[-1][0] == i:
                        p = max(p, -sum(X[z][j] * s for j, s in f[:-1]))
                X[z].append(p)
        result[w] = [out, X]
    (ws.folder / "points.json").write_text(
        json.dumps(result, separators=(",", ":")) + "\n"
    )
