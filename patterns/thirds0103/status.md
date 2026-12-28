# What remains of 0100103

**Fahd AfwAllah** · 28 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Scope

Assume [the twelve pairs, frame and estimates](../trim88/README.md#conditional-theorem) and suppose 88 is absent or even. The [previous reduction](../quarters1103/README.md) leaves only `0100103`. Write $R_0,R_1$ for the progressions of 30 and 42 modulo 6 respectively. **Of the four placements of 150, 210 and 250 in the first table, only `F1` remains.** This does not exclude the word. The [other three words](../../README.md#latest-results) have 88 odd.

## What is forced in all 35 geometries

1. [126 lies in region 1](../force126/README.md) and [100 is odd](../force100/README.md). These two earlier comparisons leave 16,384 tuples.
2. [Locating 150, 210 and 250](../locate210/README.md) refines these tuples by the destination of 210. Of the 65,536 resulting tuples, 57,500 are excluded. The rest lie in `P`, `F0`, `C` and `F1`.
3. In `P`, [locate five further classes](../case150/README.md) and [exclude the remaining placements](../close150/README.md) with 30,272 binary and regional extensions. This puts 150 in $R_0$.
4. [Exclude `F0`](../close210/README.md) on all 65,536 extensions of its 2,048 tuples. This puts 210 in $R_1$. Both 70 and 210 have private points there.
5. In `C`, [exclude 198 in region 0](../case150/README.md) and [force six placements](../case250/README.md). The [quarter comparison](../quarters250/README.md) leaves 4,096 tuples with 270 in $R_0$ and two possible orientations. The [final comparison](../strong250/README.md) uses 112 and three simultaneous discounts to exclude them. This forces 250 odd.

All three classes at 150, 210 and 250 have private points. If 750 is absent or even, 250 has a private point in each of $R_0,R_1$.

## Additional results in 333T

* The [joint ternary comparison](README.md) treats all relative thirds of 126, 180 and 198, with 378 and 396 unrestricted. It assumes the stated binary orientation and placements of 180, 198, 240 and 270.
* The [digit comparison](../digit210/README.md) applies in all orientations of `333T`. The residues at 70 and 210 agree modulo 5 and differ modulo 7. The [exchange with 30](../digit210/exchange.md) then forces at least two residues modulo 7 among its private points.
* The [shared digit comparison](../join210/README.md) forces 70 to have a private point in $R_0$ too. In particular 30 cannot have the common digit. When 420 is absent, the private points of 70 and 210 together occupy all six lifts modulo 420 of their three classes modulo 210 in the two regions. If both 420 and 630 are absent, they occupy at least [twelve residues modulo 1260](../join210/README.md#two-consequences-of-the-half-argument).

The comparisons overlap. The [inventory](status.txt) counts archived certificates and tests, including alternative proofs. Those counts do not measure the fraction of cases settled. The [transfer calculation](../close210/README.md#trying-the-same-certificates-in-f1) and the [whole-region obstruction](../quarters1103/octaves.md#a-limit-to-whole-region-tests-even-after-this-saving) explain two limitations of the method.

## Reproduction

Use the [two external directories](../choice389/README.md#replay). Build the [Note 25 helper](../case375/README.md#replay), the [mixed helper](../loss0100/FAST.md) and the [special price helper](../digit210/README.md#exact-checks). From this directory the following commands compare the archive with new exact calculations and recount the tests. The individual stage pages give commands without accelerators.

~~~sh
python3 -Bu ../last378/reproduce.py "$NOTE25" "$UPDATE" --word 0100103 --parallel 4
python3 -B status.py | diff -u status.txt -
~~~

Run the additional independent price comparisons separately for [distinct digits](../digit210/README.md#exact-checks) and [a shared digit](../join210/README.md#reproduction).
