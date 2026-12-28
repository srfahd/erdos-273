# Locating the digit of 420 after ternary row deletions

**Fahd AfwAllah** · 28 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume the [twelve pairs, frame and external estimates](../trim88/README.md#conditional-theorem). Suppose 88 is absent or has an even residue. Write $R_0,R_1$ for the progressions of 30 and 42 modulo 6 respectively. By the [common-digit theorem](../more210/README.md) the classes of 70 and 210 have the same digit $G$ modulo 5, distinct from those of 10 and 30. The class of 420 has a [private point](../more70/README.md).

**If 420 lies in $R_1$ in the half modulo 4 opposite 28, then it has digit $G$ modulo 5 and a digit modulo 7 distinct from those of 42, 70 and 210.** This holds throughout the 35 geometries. If all private points of 210 are in a single half modulo 4, then 420 is in that same half of $R_1$ with digit $G$.

## Comparison

For `333T` and `555T` use the [first comparison](../third420/README.md). For the remaining 33 grids use the [same partition](../more70/README.md#comparison) with 14 orientations per grid, including both splits by 198. This accounts for 1,047,552 assignments, in addition to the 1,024 on the first two grids. Use the same restrictions on the remaining labels as in the [common-digit comparison](../more210/README.md#domain-and-partition). In particular all positions of 180 and 240 remain available.

Assume 420 is in region 1 on the half opposite 28 with a digit $D$ modulo 5 distinct from $G$ and the digit of 10. Apply the [nested events](../third420/README.md#two-nested-events-in-the-mixed-prices) and the [physical discounts](../third420/README.md#physical-comparison) on every retained row. Neither the common event on $G$ nor activation of the target on $D$ depends on any ternary digit beyond the region. All surviving rows in the large regions have full binary width before the binary test is chosen. Thus in a test entirely within that half, all three targets are compulsory on every retained row. In other tests the charge of 420 is the ordinary optional charge, restricted in the final sum to its prescribed position.

Apply the [changes for deleted rows](../more210/README.md#changes-when-a-large-region-loses-rows) to the products with these discounts. For $n$ retained rows of a large region the compressed outer ternary strip has length $n-27$. When 270 is mandatory in the region, 45 of these rows get the ordinary mixed discount and $n-72$ get the larger one. In region 1 take the mixed discount with singleton sum capped at $3/5$ whenever 270 is mandatory there, exactly as in the first comparison. For `1110` use the excess correction of 88 thousandths on $n-72$ marked rows of quarter 1 in region 0. For the high and pure bounds keep the largest $n$ pre-deletion entries in each binary band separately. These comparisons allow the exact rows deleted for 162 and 486 to depend arbitrarily on the other placements.

Every margin in the [exact replay](replay.txt) is positive. The minimum normalized margin rounded down in units of $10^{-15}$ is 68,975,131 in `1S-1111`. Equality with the digit of 10 would give a redundant 420, so only $G$ remains. The three differences modulo 7 follow by containment.

## Private witnesses

The [projection and simultaneous-witness proof](../third420/README.md#simultaneous-projections-of-private-points) applies to these grids. All tests may use the same choice of retained points, since the positions of the six labels defining the grid are unchanged. Deleting any rows or columns only removes possible exceptional points from the test domains. The simultaneous argument uses only the individual lengths of the forbidden rows at 7 after conditioning on the complete coordinates at 2, 3 and 5. This proves the [consequence for a single half of 210](../third420/README.md#a-consequence-for-the-half-of-210) on every grid.

For an original 420 in a small region, the individual projection assertion still holds. Move 420 to the excluded location and charge the projection of its old private points as an exceptional cylinder. The small-region tests are all whole-region tests, so there is no distinction between halves in their exceptional charges. No simultaneous assertion is required in a small region.

For additional restrictions, let $m$ be the recorded margin divided by $10^{15}$. Use the [same budgets](../third420/README.md#a-comparison-with-exceptions) $B_q$ before taking the maximum over the two quarters $q=h,h+2$ of the half of the original 420. The fraction of pairs admitting witnesses is at least $420m/\max(B_h,B_{h+2})$ whenever the denominator is positive. If both budgets vanish the placement is impossible.

In a large region, the projection of all points of 420 restricted to the test domain occupies at most $n/81$ of its possible positions, with half that fraction in each quarter. Indeed all binary columns survive in each retained row before restricting to the chosen test. In a small region the two budgets coincide and the corresponding upper fraction is at most $12A/(256\cdot243)$, where $A$ is the sum of the retained row widths. This uses the mass $1/12$ of the original binary and ternary support of 420, before the frame deletions. The digits at 5 and 7 are prescribed separately. Thus in either case, denoting that upper fraction by $F$, a necessary condition is

```math
 420m\le F\,(B_h+B_{h+2})/2.
```

This comparison uses the [same test inequality with exceptions](../third420/README.md#a-comparison-with-exceptions) restricted to the selected points. It does not require the private points themselves to lie on the selected grid.

### Combining the bounds

Apply the same upper-fraction test to the [partial omission certificates](../more70/density.md) as well. This gives a second test with 420 moved to the half of 28 in $R_0$, and one with 70 removed in that half. For the latter case use $z=h=0$ and sum only over tests omitting 70. Keep the denominator equal to the sum of all test weights. The prescribed part of the class of 70 is itself a class modulo 420. Thus its upper fraction is the same $n/81$ and a contradiction excludes that entire orientation regardless of the location of 420.

For each of 490 orientations the two projection lower bounds for 420 apply together, so use their maximum. For each region and half take the minimum over orientations. The same maximum is valid for simultaneous witnesses when 420 is in a large region with digit $G$. The [projection calculation](projections.py) also provides the set of impossible pairs $(z,h)$ for each orientation via `masks()`. Both small-region halves use the same upper bound. This convention can leave impossible positions in the list of positions still to investigate.

The [combined calculation](projections.txt) gives the following lower bounds in parts per million on the fraction of pairs admitting witnesses for 420. The last column counts orientations excluded for that location by the union of the three upper-fraction tests.

| Region | Half relative to 28 | Lower bound in ppm | Excluded out of 490 |
|---|---|---:|---:|
| 0 | Same | 49,786 | 5 |
| 0 | Other | 50,505 | 8 |
| 1 | Same | 48,634 | 8 |
| 1 | Other | 48,634 | 5 |
| 3 | Either | 49,856 | 393 |
| 5 | Either | 49,883 | 220 |

**Five orientations are excluded for every possible location of 420**, namely `00-1013`, `01-1013`, `331B-1013`, `335B-1013` and `551B-1013`. All five already fail the upper-fraction test for 70 in its prescribed half. The counts for individual positions include these five. They count orientations without weighting by the number of assignments represented.

## Restoring the entire price of 70

The [additional calculation](restore.py) gives a stronger test for excluding whole orientations. Use the certificates [omitting 70 on just one half](../more70/README.md) and those [omitting 70 throughout region 0](../more210/README.md#two-comparisons) under the now established common-digit condition. Include the two original geometries in both comparisons.

In region 0 the mixed orders in those certificates still include 70. Keep every coefficient of the high and pure bounds, which there use no saving from 70. In the first family add the ordinary price of 70 on precisely the tests where it was omitted, those with $z=0$, $l>1$ and $u$ even. In the second family add it on every test with $z=0$. Each such test is met by every allowed placement of 70. This restores all charges of the original cover without a hypothesis on private points or on the location of 420.

Let $m$ be the recorded lower bound in integer units of $10^{-15}$, $W$ the total weight of all tests, and $C$ the restored integer prices times their respective test weights, summed at the scale $S=10^{16}$. The resulting lower bound in the same integer units is

```math
 m-\left\lceil\frac{10^{15} C}{S W}\right\rceil .
```

The second family groups `1010N`, `1010Y`, `1011` and `1013` under `1012` except on the first two grids. Use its one bound for all four detailed orientations. The [output](restore.txt) lists the 23 detailed orientations with a positive lower bound in at least one family. Nine belong to the [four entirely excluded geometries](../full331/README.md).

The other fourteen have a direct consequence. **When 40 and 100 are both in the half opposite 28 and the following table applies, 270 has a private point and lies in one of the two large regions.**

| Half of 60 relative to 28 | Geometries |
|---|---|
| Same | `00`, `01`, `10`, `331O`, `333B`, `335O`, `551O`, `553O`, `555B`, `LSX` |
| Other | `00`, `01`, `333B`, `LSX` |

Indeed the excluded orientations there are `1013` in the first row and `1113` in the second. The last digit permits either small region, including nominal placement for absence. A redundant 270 could be deleted without affecting any defining assignment. This proves the assertion.

## Reproduction

The 462 new certificates have 34,125 tests, of which 5,061 use nested events. Among the 3,605 distinct requests for mixed prices, 423 use nested events. As in the [partial omission replay](../more70/README.md#comparison), `t` records index the concatenated `p` records from the two original files with the same orientation. Here the source files are those of [333T](../third420/) and [555T](../third420/555T/). Each certificate supplies its own weights. The [width audit](audit.txt) checks 2,457 coefficient sets with explicit row lists.

Set the [two external paths](../choice389/README.md#replay) and run in this directory. The first command accepts `--fast --paired` with the [optional integer accelerators](../digit210/README.md#exact-checks). The nested prices always use Python integers. The projection calculation also requires the replays of the two first grids and of the partial omission comparisons. The restoration additionally uses the shared-digit replays with 70 omitted throughout region 0. Its optional accelerator is selected with `--fast`.

~~~sh
python3 -Bu check.py "$NOTE25" "$UPDATE" 2
python3 -B audit.py
python3 -B projections.py
python3 -B restore.py
~~~
