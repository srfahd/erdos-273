# Locating the half of 240 when 40 and 150 agree modulo 5

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the same hypotheses as for the digit of 240](../digit240W/README.md#conditional-theorem). In word `0100100`, geometry `555T` and orientation `101`, take 150 in the progression $R_0$ of 30 and 210 in the progression $R_1$ of 42 modulo 6. Suppose 40 and 150 agree modulo 5.

**The class of 240 lies in $R_0$ on the half of 40.**

## The two covered parts of 70

Use [the placement of 240](../zone240W/README.md) and [the common digit of 70, 210, 240 and 270](../digit240W/README.md). Suppose 240 is on the half of 28. With $x=2t$ on the large parity use [the same representatives](../digit240W/README.md#representatives) for the quarter $q$ of 88 and the eighth $e$ of 240, retaining only even $e$. For $q=0$ use $e=0,2$ and for $q=1$ use $e=0$. For $q=3$ normalize 336 to eighth 0 and use $e=0,2,4$. The last digit of the tag is then the ninth of 378, either 0 or 1. This gives nine cases.

Keep [the same addresses and counts in region 1](../digit240W/README.md#coefficients-and-prices). In $R_0$ put 270 on ninth 0, and let $Y=[j=0]$ and $E=[t\bmod8=e]$. On every fibre with $Y=1$ or $E=1$, all points of 70 are covered by 270 or 240 respectively. When both indicators hold, the two latter labels themselves cover exactly the same part of the fibre. In thousandths at 5 use the nominal length and reduction

```math
\begin{aligned}
a&=448+40[t\text{ odd}]+200[t\bmod4=1]+200[t\text{ even}]+200(Y+E),\\[2pt]
s&=40[t\bmod4=1]+200YE.
\end{aligned}
```

Use $a'=a-s$ for the physical bounds and retain the mark of 70 precisely when $Y=E=0$. Keep the full nominal singleton inputs for mixed prices and use the same [singleton saving and pure correction](../ninth150W/README.md#removing-a-covered-part). Indeed the only value of $a'$ above 800 is again 848, always on a fibre with no mark.

## Rectangular support

In the mixed calculation for $R_0$, the retained support of 70 is a product of the binary complement of one eighth and the ternary complement of one ninth. Compress along the ternary axis and then the binary axis. The first compression gives the same height $8/27$ in every retained column. Thus after the second compression the support remains a rectangle, now on initial intervals.

For a regional test of binary depth $\ell$, if the chosen eighth is absent use the entire test width. Otherwise the fractions of that width occupied by the compressed 70 are as follows.

| $\ell$ | Fraction | Binary depths and weights |
|---|---:|---|
| 1 | $7/8$ | 1 and 2 with weights $3/4,1/4$ |
| 2 | $3/4$ | 1 and 3 with weights $1/2,1/2$ |
| 3 | $1/2$ | 4 with weight one |
| 4 | 0 | Put 70 last and charge zero. |

Here a depth at most $\ell$ uses the whole test width, so at $\ell=2$ depth 1 represents the same clipped width as depth 2. At every nonempty width take ternary depths 1 and 2 with weights $5/6,1/6$ as in [the ninth cut](../ninth150W/README.md#mixed-prices-in-region-0).

For any fixed prefix the other indicators are constant between the two adjacent ternary endpoints at each horizontal position, and between the two clipped binary endpoints at each vertical position. The discount at 5 uses only labels prime to 5, so it is unaffected by changing the rectangle for 70. Consequently the prefix integral interpolates linearly in either endpoint when the other is held fixed. Applying this twice gives the product weights, also valid for successive differences. Round the weighted sum of the upper integer prices upwards. No rounding is used in the choice of endpoints. All nine margins are positive, proving the claim.

## Verification

The [verifier](check.py) uses [six lists](weights.gz) on 1,288 regional tests per mode, 301 grouped. The least margin at scale $10^{-15}$ occurs at `341` and equals 6859939760 in [both](fast.txt) [modes](signed.txt). The [audit](audit.py) checks [15,552 nominal placements, 283,248 address projections and 24,912 physical cells](audit.txt) with multiplicity. The [price review](review.py) inserts both exact edges of the rectangle in the direct integration. Use [the same external files and evaluators](../same60W/README.md#verification).

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
