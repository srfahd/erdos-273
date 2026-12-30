"""Check the nine possible shifts of 270 and both sets of margins."""
if __package__:
    from . import check
else:
    import check
from place111.audit import audit

if not __debug__:
    raise RuntimeError("Enable assertions")


if __name__ == "__main__":
    for j in range(9):
        # 126 fixes third 0. Match the exceptional ninth of 270
        # while preserving this third as a set.
        k = int(j % 3 != 0)
        permutation = [(x % 3 if j % 3 != 2 else (-x) % 3)
                       + 3*((x//3 - j//3) % 3) for x in range(9)]
        assert sorted(permutation) == list(range(9)) and permutation[j] == k
        assert all((x % 3 == 0) == (permutation[x] % 3 == 0) for x in range(9))
    print("positions of 270",9,"representatives",2)
    audit(check,("ninth-0","ninth-1"))
