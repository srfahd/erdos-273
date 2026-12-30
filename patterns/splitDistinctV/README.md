# Different eighths for 112 and 336

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

The [direct exclusion of this branch](../finishDistinctV/README.md) is independent of this calculation. We retain this comparison to document the method.

## Conditional theorem

Assume [the preceding placements and their hypotheses](../meetDistinctV/README.md#conditional-theorem). In particular we are in geometry `555T`, word `0100100`, orientation `111`, with 150 in $R_0$, 210 and 270 in $R_1$ and different digits of 70 and 210 modulo 5.

**112 and 336 differ modulo 16. If 180 is in $R_0$, it agrees with 28 modulo 4.**

## Proof

Use [the comparison with a union and a compulsory rectangle](../meetDistinctV/README.md#a-union-and-two-more-compulsory-classes), keeping its physical counts, enlarged events and price conventions except for the changes below. Use eighth 0 for 112 and quarter 3 for 88. Use cases B and C for 270 according as it is in the third of 126 or outside it. Require 396 on the half of 60 in $R_1$ by the preceding placements.

### H. The half of 60 in the first region

Suppose 180 is in $R_0$ on the half of 60. Its [presence and privacy](../all180V/README.md#conditional-theorem) are known independently. Leave the eighth of 336 free on the half of 28 in $R_1$. Use the ordinary price of 180 on its assigned half and take a [singleton excess](../rows180/README.md#the-physical-lengths) in quarter 1 of $R_0$.

Indeed in that quarter, through one whole ternary third, we have 10, 30, 40, 60 and 180 contributing $1/5$ each, 100 and 150 contributing $1/25$ each and 250 contributing $1/125$. Thus the total length at 5 is at least $1+88/1000$. At cap $d/1000\le4/5$ the singleton loss bound alone exceeds 1 by at least $88/(1000-d)$. On this part we can take zero remaining mass, so the high and pure bounds and discounts calculated without counting 180 in the compulsory lengths still apply. The other contributions to the mixed bound are nonnegative. Subtract the excess on the full physical list before compression and use the original ordinary increments. No additional overlap credit is needed.

An eighth in that third has absolute measure $1/(6\cdot8\cdot3)=1/144$. For each test in region 0 with multiplier $v$, add to demand

```math
 \frac{88v}{144(1000-d)}
```

for each included eighth of quarter 1. This expression does not depend on which third is used. Both comparisons are positive, proving the half restriction.

### X and S. A common eighth

Suppose 336 is also in eighth 0. By the [preceding placements](../meetDistinctV/README.md#conditional-theorem), 280 occupies quarter 2 and 420 lies either in $R_0$ on half 0 or in $R_1$ on half 1. In transformed coordinates the allowed residues for 420 are thus 0 and 10 modulo 12. By the same result 180 cannot be in region 3 or $R_1$. By H it cannot be in $R_0$ on half 1. This leaves two cases.

* **X.** Put 180 in small region 5. Take its ordinary mixed charge without changing the physical counts.
* **S.** Put 180 in region 0 on half 0. Normalize its third there to zero. This permutation is independent of the ternary addresses prescribed in region 1. Add $1/5$ to the compulsory length at 5 in region 0 on this half and third. Count 280 as one additional mark at 7 in quarter 2 of region 0.

For the additional mark in S use the [two enlarged events](../six/events.md#suppression-order-and-events) with one target on each event, 70 first and 280 second. In the notation there $g=p=1$ and the mark at 11 is absent. On this quarter the only compulsory individual condition at 7 is 28. With $V=H_7(1/7)$ and $D=H_7(2/7)-V$, the two increments may each be taken to be $D$ since $V+2D\le H_7(3/7)$. The pure and joint zero-rank formulas therefore subtract $(w_1+w_2)D$ before the factor at 11. Take no mixed credit. Elsewhere in region 0 use 70 alone. The extra third of 180 is used in the ordinary [sorting of ternary rows](../third180/README.md). The only change in the mixed comparison from the new physical lengths is through the ordinary rank-zero discount at 5 in region 0.

All four comparisons are positive. As the four regions are exhaustive for 180 with a private point, the common eighth is impossible. After normalizing 112, interchanging the children of quarter 2 leaves just representatives 2 and 4 for the eighth of 336. This last interchange transports the quarter of 280 unchanged.

## Verification

The [verifier](check.py) uses three lists for six comparisons with 698 regional tests. The smallest normalized floors in units of $10^{-15}$ are 1319846397 in [fast mode](fast.txt) and 1319846401 in [signed mode](signed.txt), both in BS. The [audit](audit.txt) enumerates 42,768 placements with multiplicity, reconstructs the excess by direct counting, checks 188,832 projected addresses and recomputes 16,092 physical cells with multiplicity.

Use the [same inputs and evaluators](../batchDistinctV/README.md#verification) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
~~~
