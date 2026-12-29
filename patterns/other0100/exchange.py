"""Verify the 420 exchange on all possible traces, halves and old 420 classes."""

from itertools import permutations

if not __debug__:
    raise RuntimeError("Enable assertions")


def residue(m, a):
    return sum(1 << x for x in range(a, 420, m))


def run():
    full = (1 << 420) - 1
    old_6 = residue(6, 1)
    pairs = trials = 0
    for r0, r1 in permutations((3, 5)):
        for digit in range(5):
            traces = [a for a in range(r1, 210, 6) if a % 5 == digit]
            assert len(traces) == 7
            for a, b in permutations(traces, 2):
                A, B = residue(210, a), residue(210, b)
                assert not A & B and a % 7 != b % 7
                for D, E in ((a, b), (b, a)):
                    moved_70 = residue(70, E % 70)
                    assert moved_70 & residue(6, r1) == residue(210, E)
                    for h in range(2):
                        fixed_28 = residue(28, (D + 210*h) % 28)
                        new_420 = residue(420, D + 210*(1-h))
                        assert not new_420 & fixed_28
                        assert not residue(210, D) & ~(new_420 | fixed_28)
                        pairs += 1
                        for old in range(-1, 420):
                            was = 0 if old < 0 else residue(420, old)
                            moved_210 = 0 if old < 0 else residue(210, old % 210)
                            # The untouched labels cover at least this set,
                            # since the old 70 can be omitted throughout R0.
                            unchanged = (full & ~(A | B | was)) | fixed_28 | old_6
                            assert unchanged | was | A | B == full
                            assert unchanged | new_420 | moved_70 | moved_210 == full
                            assert not residue(6, r0) & ~(unchanged | new_420 | moved_210)
                            if old >= 0 and old % 210 in (a, b):
                                assert unchanged | new_420 | moved_70 == full
                            if old >= 0 and old % 6 == r1 and old % 5 == digit:
                                assert (old % 7 in (a % 7, b % 7)) == (old % 210 in (a, b))
                            trials += 1
    print("traces and halves", pairs, "relocations", trials)
    assert pairs == 2*5*7*6*2*2 and trials == pairs*421
    print("PASS")


if __name__ == "__main__":
    run()
