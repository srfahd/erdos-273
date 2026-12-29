"""Regional comparisons under the four remaining destinations in second88."""

from pathlib import Path

here = Path(__file__).resolve().parent
cuts = ("333D", "333T", "555D", "555T")


def cases():
    # Assume F0 and omit 88 only in region 1.
    for cut in cuts:
        yield cut, "352", {352: (3,)}
        yield cut, "396", {352: (0,), 396: (1, 3, 5)}
        yield cut, "462", {352: (0,), 462: (1, 3, 5)}
        yield cut, "180", {352: (0,), 396: (0,), 462: (0,), 180: (3, 5)}

        fixed = {352: (0,), 396: (0,), 462: (0,)}
        for m in (112, 448, 196):
            yield cut, str(m), {**fixed, m: (3,)}
        yield cut, "330", {**fixed, 330: (1, 3, 5)}
        for m in (126, 378, 210, 336):
            yield cut, str(m), {**fixed, m: (0, 3, 5)}
