# Two possible quarters for 280

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the hypotheses for two sets `012`](../powerPair/README.md#conditional-theorem). In particular the geometry is `555T`, orientation `101` or `111`, 150 is in the progression $R_0$ of 30 and 210 in the progression $R_1$ of 42. Write $H_0$ for quarters 0 and 2, the half of 28, and $H_1$ for quarters 1 and 3.

**The class at 280 lies in $H_0$.**

## Proof

Assume 280 lies in quarter $u=1$ or $3$ and test both choices separately in both orientations. Use [the same placements](../joint378/README.md#proof) except that 88 is free on the large parity, 280 is in quarter $u$ and 420 can be in either region on either half. Use also [the odd placements of 112, 240, 336 and 462](../powerOdd/README.md). In transformed coordinates this places 280 at $2u$ modulo 8 and allows 240, 336, 420 and 462 at 0 or 4 modulo 6.

Use [the joint comparison](../joint378/README.md#joint-bound) without any physical mark for 420 and without a contribution from 88. In particular keep the third of 126, ninth of 378 and quarter of 280 on the same fibre, and mark 330 in region 1. The only changes in the formula are

```math
11c=1+z,\qquad
n=\min(6-7b,1+z[q\bmod4\ne3]+[q\bmod4=u]).
```

All four margins are positive. This contradicts coverage. Since [280 is odd](../powerPair/README.md), it lies in quarter 0 or 2.

## Verification

The [verifier](check.py) uses 476 tests. The smallest final floors in units of $10^{-15}$ are 21580785661 in [fast](fast.txt) and 21580785663 in [signed](signed.txt) arithmetic for `101-1`. The [rank audit](audit.txt) checks 125,888 projected residues. The [physical audit](physical.txt) covers 135 profiles. Use the [same inputs and price evaluators](../sixQuarters/README.md#verification).

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B physical.py | diff -u physical.txt -
~~~
