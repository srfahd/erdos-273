# The classes at 40 and 16 must be disjoint in 339

**Fahd AfwAllah** · 25 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

**Conditional result.** In configuration 339 any covering must have $a_{40}\not\equiv 2\pmod 8$ in translated coordinates. As before, this assumes the comparison inequalities and finite data in the [Pérez archive](https://github.com/sergiopereez/erdos-273/releases/tag/notes-1-25-v1) used in the [adaptive test](../adaptive339/README.md). We have not independently derived all these inputs.

## Proof

Use the [initial restrictions](../case339/README.md) and [the extension at 22](../adaptive339/README.md). The five starting residues at 4, 6, 12, 16, 18 are 1, 1, 3, 2, 5 respectively. The classes at 10, 22, 28, 30, 40, 42, 60 have even residues, and 36 and 72 are essential. By [the even-even exclusion](../even339/README.md) and [the mixed exclusion](../mixed339/README.md), 112 pairs remain. The checker enumerates all essential pairs and groups these survivors by their compressed profiles and pure prices, as in those proofs.

Consider a class with residue $c$ at 40 which intersects the class at 16. Then $c\equiv2\pmod 8$. On the domain outside the class at 16 we have the exact equivalence

```math
x\equiv c\pmod{40}\quad\Longleftrightarrow\quad
x\equiv 10\pmod{16}\ \text{ and }\ x\equiv c\pmod 5 .
```

Indeed the two lifts of 2 modulo 8 are 2 and 10 modulo 16. Only the second is available. The [elementary check](geometry.py) also verifies this identity modulo 720 for all five possible values of $c$.

Consequently the low label 40 has binary depth four on this domain. Retain the same label, its one assignment and its depth one at 5. This is simply the address of the original class restricted to the free domain. It introduces no new modulus in the covering, and neither the unlisted remainder nor the high data change. The cap markers are 28 and 88. The change to 40 affects neither, and its ternary depth is still zero, so the permutation of regions that transports a signature still transports all prices. Within each even region the joint discount for six pure moduli applies as in the [even-even proof](../even339/README.md). The checker verifies the six unchanged individual maxima before using the discount on the larger domain.

Insert an arbitrary class at 88 if absent. For each of its two parities the [certificate](cert.json.gz) has one weighted test sum per signature. Each permits arbitrary remaining assignments subject to the given parities and arbitrary high charges satisfying the indicated bounds. Here are the floors of the margins multiplied by $10^{15}$.

| Representative | Pairs | Even 88 | Odd 88 |
|---|---:|---:|---:|
| (0,11) | 36 | 93993290418 | 33739466823 |
| (11,0) | 54 | 277225835089 | 62170795087 |
| (11,2) | 18 | 929543762231 | 572377534682 |
| (11,35) | 4 | 75060558293 | 63843321615 |

All eight are strictly positive. This excludes every intersection with 16 under the stated inputs.

## Replay

Set `NOTE25` as in the [375 calculation](../case375/README.md#replay). In this directory run

~~~sh
python3 -B geometry.py
python3 -Bu check.py "$NOTE25" --fast
~~~

Compare with [replay.txt](replay.txt). Omit `--fast` for pure Python. The optional [search](search.py) uses the [same dependencies](../even339/README.md#replay) and takes the path to the archive and an output path as in that calculation.
