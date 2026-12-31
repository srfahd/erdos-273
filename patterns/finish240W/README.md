# Putting 240 in the progression of 30 for orientation 101

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and estimates used to locate 270](../rightDistinctW/README.md#conditional-theorem). The word is `0100100`, the geometry `555T` and the orientation `101`. The class at 150 lies in the progression $R_0$ of 30 modulo 6, that at 210 in the progression $R_1$ of 42 and the digits of 70 and 210 modulo 5 are distinct.

**The class at 240 lies in $R_0$.**

## Proof

By the [simultaneous placements](../batchDistinctV/README.md) the class at 240 occurs on the large parity and has a private point. The class at 6 covers the third progression there, so suppose 240 lies in $R_1$.

Write $G$ for the digit of 150 modulo 5 and $J$ for the unique digit outside those of 10, 30, 40 and 150. The [digit restrictions](../avoid270W/README.md#the-common-digit-of-40-and-60) place both 70 and 270 in $\lbrace G,J\rbrace$. The [separation from 150](../lift270W/README.md) puts 270 on $J$. We consider the two remaining choices of 70.

Use [the placement of 240](../place240W/README.md), keeping all its hypotheses for 240 in $R_1$. Thus 88 and 352 share quarter 3 while 40 occupies quarter 1. In transformed coordinates use $x=2t$ on the large parity, $x\equiv z+3j\bmod27$ on $R_z$. The eighth of 112 is 0 and that of 240 is 1 after normalization. As in [the inside placement](../avoid270W/README.md#the-twelve-comparisons), exchange sibling eighths and sixteenths in quarter 3 to put 352 on sixteenth 3. This preserves the eighth of 240. The exchange of eighths 2 and 6 remains available for 336. Transport the descendants in each exchange. Retain ninth 0 for 270 in $R_0$ and third 0 for 126 in $R_1$.

| Case | Digit of 70 | Eighth of 336 in $R_1$ |
|---|---|---|
| V9 | $G$ | any even eighth |
| J0, J2, J4 | $J$ | 0, 2 or 4 respectively |

Use [the physical bounds and prices for 240 on eighth 1](../place240W/README.md#proof) with the new domain of 352. Add one to the individual count at 11 in both regions on $t\equiv3\bmod16$. In each J comparison also use the specified eighth for 336, adding one to the individual count at 7 there in $R_1$. Retain the full mixed prices of both. The bounds $b\le5,c\le4$ suffice for the [joint cap in region 1](../meetDistinctV/README.md#a-union-and-two-more-compulsory-classes). As before there is no restriction on 600 and no mixed intersection credit.

The following changes are confined to $R_0$. Let $d$ be the cap at 5 in thousandths and $v=200/(1000-d)$. In each comparison $d\le448$ and the nominal singleton length at 5 is at least 448 thousandths.

* **V9.** The active lift of 150 leaves at most four lifts for 70 on $G$. In the high and pure bounds enlarge the marked event to the smaller of the selected mass and $4v/5$. In the mixed prices use [the fractional charge](../n5V/README.md#a-fractional-charge-at-5) for 70 with weight $3/4$ on exponent one at 5 and $1/4$ on exponent two. This deduction uses only 150 with the digit of 70, independently of 270. No lift is deleted from the singleton count.
* **J0, J2, J4.** On ninth zero, 270 covers 70. There omit the marked event in the high and pure bounds, using the ordinary capped singleton loss at 5 and the separate factors for 7 and 11. Keep the mark on the other eight ninths. In the mixed calculation [compress the remaining support of 70](../left250FV/README.md#mixed-prices) to length $8/27$. This fills ternary ranks at least two and a fraction $5/6$ of the first strip. The rank-zero correction at 5 is independent of 70. Thus take prices with exponents one and two at 3 for 70 in proportions $5/6$ and $1/6$, respectively.

Use the same order at both endpoints of each interpolation. All four comparisons give positive margins. This excludes 240 in $R_1$.

## Verification

The [verifier](check.py) uses [four integer lists](weights.gz) with 530 regional tests in each mode. The least margin in units of $10^{-15}$ occurs in J4 and is 1146424796 in [fast mode](fast.txt) and 1146424799 in [signed mode](signed.txt). The [audit](audit.py) checks [256 placements, 125,888 projected addresses and 10,260 physical cells](audit.txt). The [literal rank calculation](review.py) checks the [two changes of support in region 0](review.txt). An [independent integration in region 1](union.py) checks 38,258 prices in [fast](union-fast.txt) and [signed mode](union-signed.txt). Use [the same external files and evaluators](../batchDistinctV/README.md#verification).

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
    python3 -Bu union.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "union-$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
