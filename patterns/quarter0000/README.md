# A private point of 88 in the progression of 30, the four quarter cases

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Scope

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) and word `0100000`. Write $R_0$ and $R_1$ for the progressions modulo 6 of 30 and 42, respectively. Consider [branch F](../joint0003/README.md#joint-placements), with 150 in $R_0$ and 100 and 250 odd, on the four grids `333D`, `555D`, `333T` and `555T` of the [regional partition](../loss0100/README.md#geometry).

**In these cases 88 has a private point in $R_0$.** The [whole-region comparisons](../col88/README.md) treat the complementary cases.

## Proof

Assume 88 has no private point in $R_0$. Every integer in $R_0$ is still covered if the class at 88 is ignored there. We may therefore omit 88 in every test supported on region 0, including tests on its halves and quarters. The class remains available in region 1, with no restriction on its binary address. No congruence between 66 and 88 is assumed.

Use [the quarter calculation](../quarter66/README.md#loss-on-each-test) with 66 now in region 0. The classes at 30, 60 and 150 also lie in region 0, with 42 in region 1. The labels 10, 22, 28, 40, 70, 100 and 250 serve both large regions. As before, 256 serves the large parity on D grids and is removed by the column deletion on T grids. The lengths counted at 5 are unchanged by either modification at 66 or 88, since both are prime to 5.

In each order for region 0 the label 88 occurs last. Its deletion leaves every other increment unchanged, both in the full order and in the subsequence of labels prime to 5. Thus we can set its charge to zero after computing those increments. The high comparison and the unlisted groups are unchanged. In region 1 we use the full mixed order with 88 included.

In transformed coordinates write $x=2q$ on the large parity. Normalize 28 to even $q$ and 40 to $q=s\pmod4$ with $s=0,1$. Let $h,p$ be the parities of $q$ at 60 and 100. In the filenames `2220J` allows all eight triples $(s,h,p)$, puts 66 in region 0 and leaves the placement of 198 to the final suffix. The suffixes `0`, `1` and `35` assign 198 to region 0, region 1 and either small region, respectively. A missing class or a class missing the free grid is allowed in `35`, since its actual charge is zero and the alternative upper bound is nonnegative.

Every comparison gives a strictly positive margin, whereas a cover requires a nonpositive one. This proves the assertion.

## Verification

The twelve files contain 783 regional tests, 1,688 shape multipliers, 1,762 increment inequalities and 835 signed coefficients. The [integer replay](replay.txt) and [independent rational replay](confirm.txt) give minimum normalized margins of 6,774,442,097 and 6,774,442,099 in units of $10^{-15}$. Both minima occur in `333T-2220J-1`. The first calculation sets the charge of 88 to zero when pricing region 0. The second keeps all the prices and sums those of 88 only in region 1 when maximizing over addresses modulo 8.

Run here with [the two external directories](../choice389/README.md#replay). Both commands accept a final `--fast`, using the Note 25 integer helper and the [separate rank accelerator](../loss0100/FAST.md), respectively.

~~~sh
python3 -Bu check.py "$NOTE25" "$UPDATE"
python3 -Bu confirm.py "$NOTE25" "$UPDATE" 4
~~~
