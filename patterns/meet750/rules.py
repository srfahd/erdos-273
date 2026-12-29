"""Remaining assignments after the location restrictions of expand88."""


def cases():
    fixed = {m: (0,) for m in (112, 196, 330, 352, 396, 448, 462)}
    fixed.update({m: (1,) for m in (126, 210, 336, 378)})
    fixed[180] = (0, 1)
    for cut in ("333D", "333T", "555D", "555T"):
        for digits in ((0,), (1,), (3, 5)):
            label = "".join(map(str, digits))
            yield cut, label, {**fixed, 750: digits}
