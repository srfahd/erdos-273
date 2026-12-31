# Three excluded digits for 270 in the progression of 30

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and hypotheses of the placements of 250 and 270](../initial023W/README.md#conditional-theorem). In word `0100100`, geometry `555T` and orientation `101` take 150 in the progression $R_0$ of 30 and 210 in the progression $R_1$ of 42 modulo 6. With 40 on quarter 1, use witness sets `023` and `0123` in that order. Suppose 270 lies in $R_0$.

**The residue of 270 modulo 5 differs from those of 10, 30 and 60.** There is no assumption on the digits of 40 or 100 beyond the preceding hypotheses.

## Proof

Write $x=2t$ on the large parity and $x\equiv z+3j\bmod27$ on region $R_z$. Put 270 on ninth zero in region 0 and 126 on third zero in region 1. By exchanging the even quarters, transporting their descendants, take $q=0,1,3$ for the quarter of 88. Use [the placements through 198](../place198W/README.md) with their cited results. Thus 250 and 280 are odd, 198 and 330 are in region 1, and the transformed residue of 420 modulo 12 is 0, 4 or 10.

Let $Y=[z=0][j=0]$. Suppose 270 shares a digit with any one of 10, 30 or 60. Apply the following two operations on disjoint physical fibres.

* In region 0 on quarter 1, use [the failing first witness test](../liftR1/README.md#two-tests-on-the-same-grid) to omit 150. This can change the positions of all the active rows on this quarter. Count 270 in full wherever present. Use the [three-quarter support of 150](../sixQuarters/README.md#three-quarters-in-a-mixed-test) for all mixed prices.
* On the two even quarters of $Y$, keep the original positions. Here 10, 30 and 60 are all active, so one of these rows covers 270. Subtract 200 thousandths from the individual length at 5. Keep the nominal input of 270 on all mixed prefixes.

The nominal length in thousandths and reduction, after omitting 150 on the indicated quarter, are

```math
\begin{aligned}
a &=208+240[z=0]+40[t\text{ odd}]+200[t\bmod4=1]\\[2pt]
  &\quad +200[z=0][t\text{ even}]+200Y-40[z=0][t\bmod4=1],\\[2pt]
s &=200Y[t\text{ even}].
\end{aligned}
```

Use $a-s$ in the physical bounds. The individual counts at 7 and 11 are $[t\text{ even}]+z(1+[3\mid j])$ and $1+z+[t\bmod4=q]$. Keep 70 as the only mark in region 0, using just [the singleton saving](../right150W/README.md#coefficients-and-credits) for $s$. In region 1 group 70 and 210 and mark 330, using the joint credit. The only value of $a-s$ above 800 is 848 on quarter 1 of $Y$. The enlarged event of 70 fills the selected measure there in the extremal bound, so retain the high coefficients at 800 and multiply the pure coefficient there by $152/200$, as in [the selected mass calculation](../left112T/README.md#a-smaller-pure-coefficient-and-a-zero-measure).

All three margins are positive. This excludes the three digits without requiring a private point of 270.

## Verification

The [verifier](check.py) uses [three lists](weights.gz) on 444 regional tests per mode, 111 grouped. The least margin at quarter 3 is 55244048219 units of $10^{-15}$ in [fast mode](fast.txt) and 55244048220 in [signed mode](signed.txt). The [audit](audit.py) checks [108 nominal placements, 94,416 projections and 9,108 physical cells](audit.txt) with multiplicity. The [price review](review.py) checks [the mixed prices](review.txt) by integrating directly on the retained part of 150. Use [the same external files and evaluators](../same60W/README.md#verification).

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
