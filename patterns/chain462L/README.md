# The locations of 270, 462 and 378 when 210 lies with 30

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) and word `0101100`. Use the original coordinates and denote the residue at modulus $m$ by $a_m$. Let $R_0,R_1$ be the progressions of 30 and 42 modulo 6 respectively. Assume 210 is in $R_0$.

**The class at 270 must lie in one of $R_0,R_1$. Both 462 and 378 must lie in $R_1$. Each of the three classes has a private point.**

The digit of 270 modulo 5 differs from that of 10 and, in $R_0$, also from that of 30. Both 462 and 378 differ from 42 modulo 7. The digit of 462 modulo 11 differs from those of 22 and 66. If 378 agrees with 126 modulo 7 then they differ modulo 9.

## Proof

Use [the placement of 198, 330, 396](../three11L/README.md) and its prerequisites. In the [35 geometries](../loss0100/README.md#geometry) on 108, 162, 486, 96, 192 and 256, charge 10, 22, 28, 40, 70, 88, 100 and 250 on both large regions. Charge 30, 150 and 210 in region 0, and 42, 60, 66, 126, 198, 330 and 396 in region 1. Charge 420 in either large region.

In the order 270, 462, 378, consider the first label that is absent or fails the asserted location. Charge an absent label or one missing the free grid nominally in a small region. The following alternatives cover all failures. Here “any” permits regions 0, 1, 3, 5.

| Filename prefix | 270 | 462 | 378 | Assignments including 420 per geometry tuple |
|---|---|---|---|---:|
| 270 | 3, 5 | any | any | 64 |
| 462 | 0, 1 | 0, 3, 5 | any | 48 |
| 378 | 0, 1 | 1 | 0, 3, 5 | 12 |

Use the [ordinary prices](../digitL/README.md#prices-before-using-the-digits) with compulsory lengths at 5 from 10, 30, 40, 60, 100, 150 and 250. No additional discounts are needed from 270 or from the digits of 70 and 210. There are no additional restrictions at 180 or 352.

The [integer implementation](check.py) sets the listed prices of 420 to zero on the small regions. For 270 it sets them to zero on the large regions for prefix 270 and on the small regions otherwise. For prefix 462 or 378 it also sets the corresponding label's price in region 1 to zero. All these moduli are divisible by 3. Thus maximizing each combined price over regions respects the permitted destinations. Contributions to the prices of other labels are retained. The [rational implementation](confirm.py) enumerates all joint assignments in each row of the table and maximizes their combined charge. The [audit](audit.txt) covers all $2048(64+48+12)=253952$ nominal assignments.

The 105 files give 192 checks of 4,295 regional tests and 11,883 shape records. The minimum normalized floors are 99968105 in the [integer run](replay.txt) and 99968106 in the [rational run](confirm.txt) in units of $10^{-15}$, both in `378-555T`. Their positivity contradicts the comparison required for a cover.

Deleting any redundant class in the list preserves the word and the location of 210, and would yield an excluded absence. The digit restrictions follow by divisibility. In particular 126 divides 378, so they cannot agree modulo 126, which agreement modulo 7 and 9 would imply by odd parity.

## Further restrictions

**Suppose 270 agrees with 60 modulo 30 or with 180 modulo 90. Then 540 occurs with odd residue and a private point.** Indeed either agreement puts a whole half of 270, specified by its residue modulo 4, inside the other class. The private points lie in the remaining half, a single class modulo 540. If 540 were absent, put it on that half to make 270 redundant. This insertion is admissible since 541 is prime. A redundant 540 can first be deleted, preserving the agreement. An even 540 would be disjoint from 270. Put 270 on the projection of that even class and 540 on the remaining odd half, again giving a cover. This would put 270 at an excluded even residue.

Each row below gives an implication. Under the agreement in the last column, **the private points of $m$ occupy at least two residues modulo $t$**.

| $m$ | $t$ | Agreement |
|---|---|---|
| 42 | 462 | 462 agrees with one of 28, 70, 126, 378 modulo 7 |
| 42 | 378 | 378 agrees with one of 28, 70, 126 modulo 7 |
| 126 | 378 | 378 agrees with 28 or 70 modulo 7 |
| 66 | 462 | 462 agrees with one of 198, 330, 396 modulo 11 |

Indeed $m$ divides $t$ and these old classes are disjoint by the private point of $t$. If all private points of $m$ were in one class modulo $t$, put $t$ there and $m$ on the projection of the old $t$. All points formerly in the two classes stay covered, since nonprivate points of $m$ had other coverage by unchanged classes. Both new classes are still in $R_1$, preserving the word and the hypothesis on 210. For the first two rows the new 42 would violate [separation modulo 7](../overlapL/README.md) or the just proved difference between 42 and 378. For the third row apply the same separation to the new 126. For the last row the new 66 violates [the restrictions at 11](../three11L/README.md).

## Reproduction

Use the [external inputs](../choice389/README.md#replay) and run in this directory with assertions enabled. Both main commands accept a final `--fast` after building the [optional accelerators](../col88/README.md#reproduction).

~~~sh
python3 -Bu check.py "$NOTE25" "$UPDATE" 2
python3 -Bu confirm.py "$NOTE25" "$UPDATE" 2
python3 -B audit.py
~~~
