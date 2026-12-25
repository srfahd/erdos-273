# An odd pure class in profile (0, 11) of configuration 339

**Fahd AfwAllah** · 25 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

**Conditional result.** Use translated coordinates, with 10 even and residues 1, 1, 3, 2, 5 at 4, 6, 12, 16, 18. Suppose that 36 has residue divisible by four and 72 has odd residue. In a covering, **at least one of the classes at 108, 432, 576, 1152 must meet the remaining odd domain** after these five initial classes, 36 and 72 have been removed. Such a class has residue 5 modulo 6. This is a restriction on the remaining assignments. It does not exclude this profile.

We assume the same rank comparisons, 96-cell estimates, assignment inequalities and remainder bounds as the [adaptive proof](../adaptive339/README.md), from the [Pérez archive](https://github.com/sergiopereez/erdos-273/releases/tag/notes-1-25-v1). We have not independently derived all of these estimates. There is no upper bound on the moduli and no prescribed vector of high charges.

## Proof

The [initial tests](../case339/README.md) and [adaptive comparison](../adaptive339/README.md) give the classes at 22, 28, 30, 40, 42, 60 with even residues. The classes at 36 and 72 are essential. In particular each must meet the free domain after the other and the five initial classes have been removed. The [checker](check.py) enumerates 36 residue pairs under the stated conditions. Each gives the same signature as (0, 11), with region sizes 17, 21, 21, 0, 0, 6 for the representative modulo 144. As in the [even-even comparison](../even339/README.md), the signature matches the compressed profiles and all individual pure prices by a permutation within each parity. This permutation preserves the assignments that only specify parity. The unique nonempty odd region is always region 5.

Assume that all four specified pure classes miss the remaining odd domain. An absent class from this list can be inserted with even residue. An odd class on this list is covered by the seven removed classes and can be moved to any even residue. These choices do not affect the seven classes or the parity assumptions. We can therefore require all four to be even. In each weighted comparison we set their prices in region 5 to zero, along with those of 30, 42 and 60.

We apply the [six-label deduction](../even339/README.md#keeping-the-six-label-deduction-after-changing-the-domain) in the even regions. As there, all six individual prices agree with the prices in the larger rectangle, which the checker verifies. The six labels involved are disjoint from the four being tested. The demand and all other prices use the reduced domain. The [adaptive caps](../adaptive339/README.md) at 28 and 88 are unchanged.

Insert 88 if absent, then split on its parity. Each tree assigns 30 and, where needed, 42 and 66. The checker verifies that every choice is included up to relabeling unused regions of identical signature in the same parity. At every leaf it checks the [two maxima and assignment bounds](../case375/README.md#verifying-a-weighted-test) with arbitrary admissible high charges. The table gives positive lower bounds for the normalized demand less the upper prices, proving the claim by contradiction.

| Parity of 88 | Leaves | Region tests | Adaptive tests | Minimum margin times $10^{15}$ rounded down |
|---|---:|---:|---:|---:|
| Even | 7 | 337 | 92 | 8861286052 |
| Odd | 7 | 340 | 80 | 588064160 |

## Replay

Set `NOTE25` to the absolute path of the extracted `expanded/note-25` directory as in the [375 calculation](../case375/README.md#replay). Use Python 3.10 or later. Run here and compare with [replay.txt](replay.txt).

~~~sh
python3 -Bu check.py "$NOTE25" --fast
~~~

Omit `--fast` for pure Python. The [certificate](cert.json.gz) has one tree per parity of 88 in the format of the adaptive proof. Verification is separate from the optional [search](search.py), which uses floating point, the accelerator and the [priorities dependencies](../priorities/README.md#replay). To generate candidates in a new file, run

~~~sh
c++ -O3 -std=c++17 -fPIC -shared ../priorities/quick.cpp -o ../priorities/quick.so
python3 -Bu search.py "$NOTE25" /tmp/new-mandatory339.json.gz
~~~

Solver choices may vary by platform. To check a new candidate place it under the name `cert.json.gz` beside a copy of the checker in a sibling directory.
