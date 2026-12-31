# Locating 270 on the large parity when 70 and 210 share the digit of 150

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and estimates for the common digit of 150](../same150W/README.md#conditional-theorem). Thus the word is `0100100`, the geometry `555T` and the orientation `101`. The class of 150 lies in the progression $R_0$ of 30 modulo 6 and 210 lies in the progression $R_1$ of 42. The three classes of 70, 150 and 210 have the same residue modulo 5. There is no assumption on the sets of witnessing quarters.

**The class of 270 occurs with odd residue, in $R_0$ or $R_1$, and has a private point.**

## Reduction

Assume 270 is absent or has even residue. For an absent label allow a nominal address on the small parity. By [the first placements](../same150W/README.md) and [the two additional ones](../same150W/README.md#two-more-placements), 112, 240 and 250 have odd residues and 198, 330, 336, 378, 396 and 462 occur in $R_1$. Deleting a redundant 240 would preserve the assumed alternative for 270 and contradict the first placements. Since 240 has a private point it cannot lie in the progression of 6, which would cover it. Use both remaining regions for 240. This reasoning will also apply to 270 as soon as the assumed alternative is excluded, since deleting a redundant 270 preserves the hypotheses.

Use [transformed coordinates](../routes389/README.md#proof) with $x=2t$ on the large parity and $x\equiv z+3r\pmod{27}$ in region $z$. Normalize 40 to quarter 1 of $t$ and 126 to third 0 of $r$ in $R_1$. The six digits $qihyej$ give, in order, the quarter of 88, eighth of 112, ninth of 378, third of 198, half of 396 and third of 396. Write 9 for an unused position. Retain the region of each of the last three labels in its price, also retaining the half of 396 when specified. The finer ternary data only enter the physical counts and unions below.

Permute the even quarters to take $q=0,1,3$. For $q=1$ the eighth is free. Otherwise interchange sibling eighths to take $i=0,1,2,3$, using a further interchange of the even quarters if $q=3$ to replace 2 by 0. Carry all descendants along. These permutations preserve 40, the halves of 28, 60 and 100 and the conditions on all other addresses. In region 1 permute the two thirds off 126 and permute the ninths within each third, again transporting descendants.

* For $q=1$ take $h=0,1$ without using $y,e,j$. For odd $i$ and $q=0,3$ use none of $h,y,e,j$.
* For $qi=00,02,30$ first take $h=1$, leaving the remaining positions free. For $h=0$ take $y=0$ without using either coordinate of 396, or $y=1$ specifying its half $e$.
* In the last case, use all three $j$ except when $q=0$ and $e=0$, where $j$ stays free.

These give 26 comparisons. They include all $4\cdot8\cdot9\cdot3\cdot2\cdot3=5184$ assignments before reduction.

## Calculation

Start with the [physical calculation for even 270](../same150W/README.md#physical-bounds-and-mixed-prices) and use the following compulsory individual lengths $a/1000,b/7,c/11$ before marking.

```math
\begin{aligned}
a &= 208+240[z=0]+40[t\text{ odd}]+200[t\bmod4=1]+200[z=0][t\text{ even}],\\[2pt]
b &= \min\big(4,[t\text{ even}]+[t\bmod8=i]+z(1+[3\mid r]+[r=h])\big),\\[2pt]
c &= 1+z+[t\bmod4=q]+z([r\bmod3=y]+[t\bmod2=e][r\bmod3=j]).
\end{aligned}
```

Here $r$ runs from 0 to 8. The [truncation at four](../markX60V/README.md#proof) retains four compulsory individual inputs when more are available and leaves all labels in the mixed prices. In $R_0$ retain the charge at 70 shortened by the lift of 150. In $R_1$ mark 70 and 210 together and 330 at 11. Use the [rectangle of 462](../charge462V/README.md#conditional-lemma) for high and pure terms, valid since 462 is now compulsory on this whole region. In the mixed credit take the [296 individual increments](../all296DV/README.md#increment-for-one-more-label) with $a/1000\le 448/1000$, $b\le4$ and $c\le5$. The certificate uses the full set of increments since 336 has no physical mark. The tariff function subtracts the eight thousandths at 250 on input because the shared evaluator adds them back. Use each label's [consistent address](../all296DV/README.md#summing-at-a-consistent-address), including the possibility of zero contribution in the maximum.

In region 1 the length at 5 is constant in $r$. Use [the union of disjoint ternary supports](../end0BCDV/README.md#where-the-excess-discount-goes) with equal discount bands. When $h=1$ join 126 and 378, obtaining a column at 7 on four ninths. Its prices interpolate between ternary exponents two and one with weights $5/6$ and $1/6$. When $y,j$ are specified and unequal, in tests contained in the prescribed half of 396 join 198 and 396, obtaining a column at 11 on two thirds. Use weights $1/2,1/2$ at the same two exponents. Each union has one individual input at every point of its support, regardless of the digit used there. Place the absorbed label last with zero price. The two unions are never used in the same comparison. They change only the compressed prices. The credit and coefficients still use the original counts on each physical cell.

## Verification

The [verifier](check.py) uses [19 lists](weights.gz) and 3,441 regional tests per arithmetic mode. The least margin at `020109` equals 3,122,193,552 units of $10^{-15}$ in [fast](fast.txt) and [signed](signed.txt) arithmetic. The [audit](audit.py) checks [the assignments, 818,272 address projections, 59,454 physical cells, 5,738 rates and 446,368 direction increments](audit.txt) with multiplicity. The [price review](review.py) uses rectangular strips with the same integer pricing kernels and checks [418,253 prices](review.txt) before the final averaging roundoff. There are 2,751 differences of one unit in the direction of a larger upper price. Use the external inputs and compiled evaluators of [the preceding calculation](../same150W/README.md#verification).

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
