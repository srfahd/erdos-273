# An odd class at 420 when 210 lies with 30

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) and word `0101100`. Use the original coordinates and denote the residue at modulus $m$ by $a_m$. Let $R_0,R_1$ be the progressions of 30 and 42 modulo 6 respectively. Assume 210 is in $R_0$.

**The class at 420 must lie in one of $R_0,R_1$ and have a private point.** Its residue differs from those of 10, 28, 30, 42, 60, 70 and 210 modulo the respective moduli.

## Proof

Use [the placement theorem](../pin210L/README.md) and [the location at 126](../loc126L/README.md). In the [35 geometries](../loss0100/README.md#geometry) on 108, 162, 486, 96, 192 and 256, charge 10, 22, 28, 40, 70, 88, 100 and 250 on both large regions. Charge 30, 150 and 210 in region 0, and 42, 60, 66 and 126 in region 1. Suppose 420 is absent or even. Charge it in one of regions 3 and 5, with either nominal destination available for an absent class or one missing the free grid.

Use the [ordinary prices](../digitL/README.md#prices-before-using-the-digits) with compulsory lengths at 5 from 10, 30, 40, 60, 100, 150 and 250. No digit comparison at 70 and 210 is used. There are no additional restrictions at 180, 198, 270, 330, 352 or 396.

The [integer calculation](replay.txt) enumerates the two destinations of 420. The [rational calculation](confirm.txt) maximizes its combined charge over them. The [audit](audit.txt) covers all 4,096 nominal assignments. The 35 files give 128 checks of 1,550 regional tests and 3,966 shape records. The minimum normalized floors are 116776255605 and 116776255607 units of $10^{-15}$ in `330`. Their positivity contradicts the comparison required for a cover.

Deleting a redundant class at 420 preserves the word and the location of 210, and would yield the excluded absence. Its private point is outside the progression covered by 6. The seven restrictions follow by divisibility.

## An exchange at 210

Suppose 420 lies in $R_0$. If all the private points of 210 lie in one residue modulo 420, **420 has the common digit of 70 and 210 modulo 5 and differs from each of 28, 70 and 210 modulo 7**.

Indeed, put 420 on that one residue and 210 on the projection of the old 420. These two old classes are disjoint by the theorem. Thus every point of the old 210 outside its private points remains covered by an unchanged class. The new cover has the same word and 210 still lies in $R_0$. Apply [the common digit theorem](../digitL/README.md) and [separation modulo 7](../overlapL/README.md) to the new 210. This gives the claimed digit at 5 and both differences from 28 and 70 modulo 7. Agreement with the old 210 modulo 7 would now imply agreement modulo 210, which the theorem excludes.

## Reproduction

Use the [external inputs](../choice389/README.md#replay) and run in this directory with assertions enabled. Both main commands accept a final `--fast` after building the [optional accelerators](../col88/README.md#reproduction).

~~~sh
python3 -Bu check.py "$NOTE25" "$UPDATE" 2
python3 -Bu confirm.py "$NOTE25" "$UPDATE" 2
python3 -B audit.py
~~~
