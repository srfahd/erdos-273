# A private point of 70 in the half of 28

**Fahd AfwAllah** · 28 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume the [twelve pairs, frame and external estimates](../trim88/README.md#conditional-theorem). Suppose 88 is absent or has an even residue and the geometry is [333T](../digit210/README.md) or [555T](../digit210/555T/README.md). Write $R_0,R_1$ for the progressions of 30 and 42 modulo 6 respectively.

**The class at 70 has a private point in $R_0$ congruent to $a_{28}$ modulo 4. In particular 420 must be present and have a private point.**

The new conclusion strengthens the [two-region result](../join210/README.md) and its [555T version](../join210/555T/README.md). The earlier conditional statements involving absence of 420 therefore have an impossible premise in these two geometries.

## Partial omission

The large parity splits into two halves modulo 4. In transformed coordinates put 28 on the half $q=0$ modulo 2, where the transformed integer is $2q$. Suppose the asserted private point does not exist. Tests in region 0 contained in this half stay covered after deleting 70. Keep 70 on every other test, including whole-region tests.

Use the same [four digits for 40, 60, 100 and 270 and split for 198](../join210/README.md#omission-in-one-region), giving 14 files per geometry. Both 180 and 240 remain unrestricted. Keep the common digit modulo 5 of 70 and 210 and the compulsory double event in region 1. In region 0 the high and pure bounds and the mixed discounts take no benefit from 70. We may drop its own charge on the tests specified above while retaining its position in each order by the [sublist rule](../rederive339/README.md#compression-and-one-hand-calculation).

The [verifier](check.py) uses new weights and orders. First [compute](../join210/check.py) a provisional margin omitting the price of 70 on every test in region 0. Denote the floor in units of $10^{-15}$ by $m$. Let $W$ be the sum of all test weights and $S$ the integer price scale. Let $C$ be the weighted price of 70 in region 0 on whole-region tests and tests in the opposite half. These are precisely the tests with $l=1$ or $u$ odd in that region. The label 70 has binary valuation one and is prime to 3, so every allowed placement on the large parity meets all such tests. Its restored price adds $C$ to the scaled cost. A lower bound on the resulting normalized margin in the same units is

```math
m-\left\lceil \frac{10^{15} C}{S W}\right\rceil .
```

All 28 lower bounds are positive. This contradicts the cover inequality and proves the private-point assertion.

## Consequences

* The residues of 70 and 28 differ modulo 7. Otherwise 28 covers the asserted point. If 60 lies in the same half of $R_0$ as 28, the residues of 70 and 60 also differ modulo 5.
* The intersection of the class of 70 with this half in $R_0$ is one class modulo $\operatorname{lcm}(70,4,6)=420$. If 420 were absent, insert a class there, allowed since 421 is prime. All the private points of 70 in this half in $R_0$ disappear. This leaves 88, the frame and the six defining placements of 108, 162, 486, 96, 192 and 256 unchanged, a contradiction. Removing a redundant 420 would give the excluded case. This proves necessity without specifying a region for 420.
* If 280 is absent, the private points of 70 in this half in $R_0$ must meet both quarters modulo 8. Otherwise insert 280 in the occupied quarter over 70. This is possible since $\operatorname{lcm}(70,8)=280$ and 281 is prime. It again preserves the defining placements and contradicts the assertion.

## Reproduction and limits

Use the [two external paths](../choice389/README.md#replay) and run in this directory.

~~~sh
python3 -Bu check.py "$NOTE25" "$UPDATE" 3
python3 -B audit.py
python3 -Bu check.py "$NOTE25" "$UPDATE" 3 --555T
python3 -B audit.py --555T
~~~

Append `--fast` for the [optional ordinary accelerator](../loss0100/FAST.md).

| Geometry | Tests | Mixed requests | Minimum lower bound | File |
|---|---:|---:|---:|---|
| [333T](replay.txt) | 1,439 | 696 | 2,974,572,689 | `1110Y` |
| [555T](555T/replay.txt) | 1,205 | 587 | 34,636,711,424 | `1111` |

The [audit](audit.py) checks 512 assignments before normalizing the half of 28 in each geometry and reconstructs the charged tests by congruence. It also examines the reverse hypothesis, charging the half of 28 in place of its opposite. With the corresponding cost $C'$, an upper bound on the margin is

```math
m+1-\left\lfloor \frac{10^{15} C'}{S W}\right\rfloor .
```

As a diagnostic it further removes the rank-one term from the price of 70 on whole-region tests by restricting its histogram from 128 to 64 columns on each of the 81 rows. No rounded price changes in the [seven such tests in 333T](audit.txt) or the [three in 555T](555T/audit.txt). All 28 opposite-half upper bounds are negative with these weights and orders. This leaves open the possibility of better estimates or different certificates.
