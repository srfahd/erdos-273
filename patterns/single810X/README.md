# The class at 810 has the digit of 30

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and estimates in the joint placement theorem](../batchDKX/README.md#conditional-theorem). In word `0100100`, geometry `555T` and orientation `111`, put 150 in the progression $R_0$ of 30 modulo 6 and 210 in the progression $R_1$ of 42. Suppose 270 has even residue.

**The class at 810 lies in the progression of 42 and agrees with 30 modulo 5.** The classes at 280, 400, 490, 640 and 700 each have a private point in each of $R_0$ and $R_1$. The class at 880 has a private point in $R_1$.

## Single-region omissions

Use the [seven support comparisons](../supportDKX/README.md). Each label $m$ among 280, 400, 490, 640, 700 and 880 is on the large parity by [the placement of 280](../markX60V/README.md) and [the joint support table](../batchDKX/support.txt). All six labels are prime to 3. None contributes to a physical count, intersection credit or clipped prefix in these comparisons. In particular 280 is restricted to the half $H$ of 28 in its price maximum but has no mark in either region.

Suppose $m$ has no private point in $R_z$. Omit that part of its class. This preserves the covering. In tests on $R_z$ the [mixed telescope](../rederive339/README.md#compression-and-one-hand-calculation) still applies to the remaining sublist. Use the same price order and keep the prices of every other label. In the other large progression the whole original calculation remains valid. The two small regions have no trace of $m$.

For an eighth $i$ (transformed residue $2i$ modulo 16), let $f_y(i)$ be the sum of the weighted prices of $m$ in tests on $R_y$ for which its address is compatible. For a test with binary parameters $(l,u)$ this requires

```math
 2i\equiv 2u\pmod{\gcd(2^l,m)}.
```

Write $M$ for the original maximum cumulative price in units of $10^{-16}$. With the omission we can replace $M$ by $\max_i f_{1-z}(i)$, maximizing over the possible eighths. Recompute the gap with this change alone. The following entries are the minima over the seven comparisons in signed mode, divided by total test weight and rounded down in units of $10^{-15}$.

| Label | Omit the trace in region 0 | Omit the trace in region 1 |
|---|---:|---:|
| 280 | 97923178783 | 90168562716 |
| 400 | 38351867733 | 36530921224 |
| 490 | 3957856950 | 44325999766 |
| 640 | 14702546264 | 13564454696 |
| 700 | 21789231268 | 21789231268 |
| 880 | −21727639395 | 11795597192 |

Every positive entry excludes the indicated omission. This proves the private-point assertions.

## The four odd eighths for 400

By [the two-digit theorem for 810](../pair810X/README.md), 810 lies in $R_1$ and uses the digit of 30 or the common digit $F$ of 100, 150 and 250 modulo 5. Assume it uses $F$. Retain the [fourteen surviving placements](../batchDKX/README.md) with tags `qXLihsr`. Write $e$ for the eighth of 400. If $e$ is 1, 3 or 5, **400 must also use the digit $F$**. Indeed in $R_0$ on this eighth, 10, 30 and 60 cover their three distinct digits, and the fourth digit of 40 is covered by 40 on eighths 1 and 5 and by [240 on eighth 3](../third70X/README.md). The private point of 400 in $R_0$ requires the [remaining digit](../locate270T/quarter.md).

In these three eighths 400 must differ from 100 modulo 25. Otherwise 100 would cover the entire class of 400. Count lifts of 810 in $R_1$ to the period

```math
P=\operatorname{lcm}(810,16,125)=162000.
```

There are 25 lifts per eighth. In even eighths 250 removes one. In odd eighths 100 removes five more since [100 and 250 differ modulo 25](../traces250X/README.md). On eighth $e$ when $e=1,3,5$, the class of 400 removes five lifts disjoint from those of 100 and thus at least four more even allowing overlap with 250. This leaves at most fifteen there. On eighth 7 we make no further deduction about the digit of 400.

## The comparison

Use the [joint comparisons](../batchDKX/README.md#normalization-and-physical-coefficients) with the additional restrictions that 1008 and 2592 have small parity, 990 and 2310 are in $R_1$, and [540 lies outside that progression](../right540X/README.md). Append a final character to the tag.

* In the eleven placements outside `3XL017r` append 9 and leave 400 unmarked with its original price maximum.
* In each of `3XL0172`, `3XL0174` and `3XL0176`, use 8 to put 400 on $H$, keeping all four even eighths for its price and using no physical mark. Use $e=1,3,5,7$ for the four remaining possibilities. In these cases fix its price to its actual eighth, and in $R_1$ only, on this eighth add 40 thousandths at 5. This counts $400=16\cdot25$. The length there is at most 488. Recompute the bands and intersection credit. Both clipped prefixes in $R_0$ stay unchanged.

As in [the conditional measure bound](../pair810X/README.md#bounding-the-exceptional-mass-by-a-conditional-measure), remove 810 and pay for its private points. Denote the number of allowed lifts on eighth $j$ by $n_j$, taking 24 on even eighths, 19 on odd ones and 15 instead of 19 when the final character is one of 1, 3, 5 and equals $j$. For a test of weight $w$ in $R_1$ and caps $d/1000,e_7/1000$ at 5 and 7 respectively, bound the exceptional cost by

```math
\frac{1000w}{P(1000-d)}
\sum_{\substack{0\le j<8\\ j\equiv u\bmod 2^{l-1}}}
n_j\min\left(1,\frac{1000(7-b_j)}{7(1000-e_7)}\right),\qquad
b_j=1+[j\equiv 0\bmod2]+[j=i]+[j=r].
```

The count uses only 42, 28, 112 and 336. Other regions have no exceptional cost. After summing, divide both the deletion gap and exceptional cost by total test weight. Subtract the upward-rounded cost from the downward-rounded gap in the same units as above. All 26 differences are positive. This excludes $F$ and proves the theorem.

## Verification

The [regional verifier](private.py) uses the 1,165 tests of the support calculation, checking all twelve partial omissions in [fast](private-fast.txt) and [signed](private-signed.txt) mode. The [regional audit](regional.py) reconstructs the [conditional charges](regional.txt) by enumerating the test residues modulo 144.

The [verifier for 810](check.py) uses [fifteen new lists](weights.gz) and eleven lists from the [joint comparisons](../batchDKX/weights.gz), giving 4,031 regional tests per mode. The minimum floor at `3XL01748` equals 914494606 in both [fast](fast.txt) and [signed](signed.txt) arithmetic.

The [audit](audit.py) checks [818,272 address projections and 72,576 physical cells](audit.txt) together with the lift counts and all 112 placements before grouping. The [direct integration](review.py) checks [16,027 prices on 31 distinct clipped tests](review.txt).

Reproduce [the joint comparisons](../batchDKX/README.md#verification) first. Use [the external inputs and evaluators](../grouped40V/README.md#verification) from this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu private.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "private-$mode.txt" -
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
for script in audit regional review
do
    python3 -B "$script.py" "$NOTE25" "$UPDATE" --signed | diff -u "$script.txt" -
done
~~~
