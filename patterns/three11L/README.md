# The locations of 198, 330 and 396 when 210 lies with 30

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) and word `0101100`. Use the original coordinates and denote the residue at modulus $m$ by $a_m$. Let $R_0,R_1$ be the progressions of 30 and 42 modulo 6 respectively. Assume 210 is in $R_0$.

**The classes at 198, 330 and 396 must all lie in $R_1$ and each has a private point there.** Their digits modulo 11 differ from those of 22 and 66. The digits of 330 and 10 differ modulo 5. If 198 and 396 agree modulo 11 then they differ modulo 9.

## Proof

Use [the placement at 420](../odd420L/README.md) and its prerequisites. In the [35 geometries](../loss0100/README.md#geometry) on 108, 162, 486, 96, 192 and 256, charge 10, 22, 28, 40, 70, 88, 100 and 250 on both large regions. Charge 30, 150 and 210 in region 0, and 42, 60, 66 and 126 in region 1. Charge 420 in either large region.

Suppose some label in the list 198, 330, 396 is absent or outside $R_1$. Charge the first such label in one of regions 0, 3 and 5, with a nominal small destination available for an absent class or one missing the free grid. Earlier labels on the list are in region 1 and later labels are free.

| Filename prefix | 198 | 330 | 396 | Assignments including 420 per geometry tuple |
|---|---|---|---|---:|
| 198 | 0, 3, 5 | any | any | 96 |
| 330 | 1 | 0, 3, 5 | any | 24 |
| 396 | 1 | 1 | 0, 3, 5 | 6 |

Here “any” permits regions 0, 1, 3, 5. Use the [ordinary prices](../digitL/README.md#prices-before-using-the-digits) with compulsory lengths at 5 from 10, 30, 40, 60, 100, 150 and 250. No digit comparison at 70 and 210 is used. There are no additional restrictions at 180, 270, 352, 378 or 462.

All four labels in the table including 420 are divisible by 3. Thus each contributes at most one regional charge after weighting. The [integer implementation](check.py) sets the listed prices of 420 in regions 3 and 5 and those of the first exceptional label in region 1 to zero before taking individual maxima. It retains all their effects on the prices of other labels. The [rational implementation](confirm.py) enumerates the joint assignments in each row of the table and maximizes their combined charge. The [audit](audit.txt) covers all $2048(96+24+6)=258048$ nominal assignments.

The 105 files give 192 checks of 3,845 regional tests and 11,855 shape records. The minimum normalized floors are 3754027297 in the [integer run](replay.txt) and 3754027300 in the [rational run](confirm.txt) in units of $10^{-15}$, both in `396-331T`. Their positivity contradicts the comparison required for a cover.

Deleting any redundant class in the list preserves the word and the location of 210, and would yield an excluded absence. As 22 and 66 divide each of the three moduli and all three are in the same progression modulo 6 as 66, their private points imply the two digit restrictions at 11. The corresponding restriction at 5 follows since 10 divides 330. Finally 198 divides 396, so agreement modulo 198 is impossible. Agreement modulo 11 and 9 would imply agreement modulo 198 by odd parity.

## A consequence at 660

Let $m$ be one of 198, 330 and 396 and $t$ a proper multiple of $m$ with $t+1$ prime. If all private points of $m$ lie in a single class modulo $t$, **the class at $t$ must occur in $R_1$**.

In fact if $t$ were missing, insert it on that single class to make $m$ redundant. If $t$ lies outside $R_1$, it is disjoint from $m$. Put $t$ on that single class and put $m$ on the projection of the old $t$. All points formerly in the two classes stay covered, since nonprivate points of $m$ were covered by unchanged classes. The word and location of 210 stay fixed, but $m$ would now lie outside $R_1$.

If the same hypothesis about private points would remain true after deletion of a redundant $t$, then $t$ also has a private point by the absence case.

For $m=330$ suppose $a_{330}\equiv a_{60}\pmod5$. The half of 330 with the residue of 60 modulo 4 lies in 60 since $\gcd(60,330)=30$. Its private points are therefore on the other half, which is a single class modulo 660, and 661 is prime. In this example a redundant 660 can always be deleted first, since the argument using 60 still applies. Thus **660 must lie in $R_1$ and have a private point**.

## Reproduction

Use the [external inputs](../choice389/README.md#replay) and run in this directory with assertions enabled. Both main commands accept a final `--fast` after building the [optional accelerators](../col88/README.md#reproduction).

~~~sh
python3 -Bu check.py "$NOTE25" "$UPDATE" 2
python3 -Bu confirm.py "$NOTE25" "$UPDATE" 2
python3 -B audit.py
~~~
