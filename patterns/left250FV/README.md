# Quarter 1 of 88 when 270 has the common digit in the progression of 30

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the two-digit setting](../leftCommon40V/README.md#conditional-theorem). Suppose 70, 210 and 270 all use the digit $F$ of 100 and 150 modulo 5. Then **88 cannot occupy the quarter of 40**. In the numbering with 40 in quarter 1, the possible quarters of 88 are 0, 2 and 3.

Indeed 270 [must occur in a large region](../exteriorFV/README.md) and [cannot use this digit in the progression of 42](../ninthFV/README.md). Hence 270 lies in the progression $R_0$ of 30. The following two comparisons exclude quarter 1 there. They resolve [trial A](../pilotLeftFV/README.md) only. No position of 112, 240, 336, 352 or 420 is assumed.

## Split at 250

Suppose 88 lies in quarter 1. Put 126 on third 0 of $R_1$ and 270 on ninth 0 of $R_0$, called $Y$. Permuting the ternary children in one progression leaves the other progression unchanged. In case `109` the original class at 250 is odd. It contributes eight thousandths at 5 on both regions. In `139` it is even or absent and receives a small transformed address. Put $P=8$ or 0 respectively.

Use [the individual lengths of the comparison at 88](../exteriorFV/README.md#comparison) without a prescribed position of 112, adding the contribution of 270. On $Y$ the class at 270 covers 70 throughout and also both lifts at 100 and 150 wherever active. Omit the mark at 70 there. The table gives the length $a$ at 5 after deleting the covered lifts, followed by the amount $s$ deleted, in thousandths.

| Position in $R_0$ | Even quarters | Quarter 1 | Quarter 3 |
|---|---:|---:|---:|
| Outside $Y$ | $440+P$ | $880+P$ | $680+P$ |
| On $Y$ | $600+P$ (40) | $1000+P$ (80) | $800+P$ (80) |

For cap $d/1000$ take the [singleton saving](../leftCommon40V/README.md#lengths-in-the-progression-of-30) with density

```math
\frac{(a+s-d)_+-(\min(a,1000)-d)_+}{1000-d}
```

on each sixteenth in a ninth, of measure $1/864$. Retain the nominal singleton labels on mixed prefixes. In quarter 1 on $Y$ all five distinct digits are covered by 10, 30, 40, 60 and 270. Use zero high and pure terms there. On the rest of $Y$ use separate high factors and the upper bound $\min(1,(1000-a)/(1000-d))$ on the selected mass for the pure term. Outside $Y$ use [the physical comparison with the actual lifts](../exteriorFV/README.md#comparison), including the smaller pure factor for $880+P$.

## Mixed prices

Use [the fractional charge for excluded lifts](../ninthFV/README.md#lift-restrictions-on-a-whole-test). Write $K=1$ on the half of 100 and 0 on the half of 28. Each large-region test lies in one half. In region $z$ take

```math
r=(1-z+K)\,[d\le 200+240(1-z)+K(40+200(1-z))+P].
```

The threshold is a lower bound for $a$ on the entire test. In particular a cap of 248 on the half of 100 in $R_1$ qualifies in `109` and does not qualify in `139`. When $r>0$ the excluded lifts are supplied by 150 in region 0 and by 100 on its half, and there is no suppression on the complete physical list. In region 1 the pair of 70 and 210 remains present throughout every test. Use the same price rule as in [the full-support calculation](../exteriorFV/README.md#comparison).

In region 0 the single target 70 occupies eight out of nine ternary rows. After [interval compression](../ninthFV/README.md#ternary-compression-and-prices) the length $8/27$ fills ranks at least two at 3 and fraction $5/6$ of the first strip. The rank-zero discount at 5 is independent of 70. At positive ranks of 5 the surviving lifts give fraction $1-r/4$ of the first strip at 5. The compressed rectangles have product measure, so use the following weights on comparison exponents for 70.

| Exponent at 3 | Exponent one at 5 | Exponent two at 5 |
|---|---:|---:|
| 1 | $5(4-r)/24$ | $5r/24$ |
| 2 | $(4-r)/24$ | $r/24$ |

Use the same order in every component and round all prices and their weighted mean upwards. Only comparison lengths change. Keep the actual admissible residues and the [weighted test in region 3](../fifth180V/weighted3.md). Both comparisons are strictly positive.

## Verification

The [verifier](check.py) uses [integer weights](weights.gz) on 315 regional tests. Both smallest normalized floors occur in `109`. They are 30601045822 in [fast mode](fast.txt) and 30601045823 in [signed mode](signed.txt) in units of $10^{-15}$. The [physical audit](audit.py) checks [62,944 projections and 6,948 cells](audit.txt) with multiplicity. The [independent calculation](review.py) checks [68,244 prices](review.txt) over 118 distinct requests. Of those, 67,267 agree exactly and the remaining 977 differ by one unit upwards.

With [the same external files and evaluators](../grouped40V/README.md#verification) and assertions enabled, run

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
