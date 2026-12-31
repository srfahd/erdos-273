# Removing the ninth of 70 covered by 270

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and hypotheses of the digit calculation for 270](../left150W/README.md#conditional-theorem). In word `0100100`, geometry `555T` and orientation `101`, take 150 in the progression $R_0$ of 30 and 210 in the progression $R_1$ of 42 modulo 6. Suppose 40 and 150 agree modulo 5.

**Both 336 and 378 have private points in $R_1$, with 336 in the half of 28.**

## Removing a covered part

Use [the transformed coordinates and placements](../right150W/README.md#proof). Write $x=2t$ on the large parity and $x\equiv z+3j\bmod27$ on region $R_z$. With 40 on quarter 1 of $t$, use $q=0,1,3$ for the quarter of 88 by interchanging the even quarters. Normalize 126 to third zero of region 1 and 270 to ninth zero of region 0. These permutations concern disjoint branches of the ternary tree. Keep the other region and parity restrictions in the cited proof.

For each $q$ make two independent comparisons. Tag `378` allows every address of 378 outside $R_1$, and `H336` every transformed address of 336 other than 4 modulo 12. A missing class can be given a nominal address on the small parity. Neither class is used as a physical mark here.

Let $Y=[z=0][j=0]$. On this ninth of $R_0$, every point of 70 is covered by 270, since [their digits modulo 5 agree](../left150W/README.md) and 270 has no remaining condition on 7. Drop 70 on precisely these fibres. In thousandths at 5 and column counts at 7 and 11 use

```math
\begin{aligned}
a &=208+240[z=0]+40[t\text{ odd}]+200[t\bmod4=1]\\[2pt]
  &\quad +200[z=0][t\text{ even}]+200Y,\\[2pt]
b &=[t\text{ even}]+z(1+[3\mid j]),\qquad c=1+z+[t\bmod4=q].
\end{aligned}
```

The number of marks at 7 is $1+z-Y$. In region 1 group 70 and 210 and mark 330 at 11. Use [the joint calculation](../halves02/README.md#one-pair-and-additional-marks), including the mixed credit. All caps satisfy $2\gamma_7/7\le1$ there.

In region 0 apply the [singleton reduction](../right150W/README.md#coefficients-and-credits) for 150 covered by 40. With $s=40[t\bmod4=1]$ use $a'=a-s$ for the physical bounds. Keep all nominal singleton inputs for the mixed calculation and use only the following credit at cap $d/1000$.

```math
\frac{(a-d)_+-(a'-d)_+}{1000-d}.
```

If $a'>800$, then $a'=848$ and $Y=1$. No mark remains on that fibre. Use the high coefficients at 800, an upper bound by monotonicity, and multiply the pure coefficient there by $152/200$. Indeed the [selected mass](../left112T/README.md#a-smaller-pure-coefficient-and-a-zero-measure) at 5 is bounded by $152/(1000-d)$ in place of $200/(1000-d)$, with the other factors unchanged.

## Mixed prices in region 0

The remaining support of 70 has ternary height $8/27$. Apply [initial interval compression and interpolation](../third70X/README.md#interpolation-on-the-ternary-axis) in the same order, leaving the binary support unchanged. The other indicators are constant between heights $1/9$ and $1/3$ at every fixed horizontal position. The rank-zero discount at 5 uses only labels prime to 5. Thus each prefix integral at the new height is the weighted mean of those at depths one and two, since

```math
\frac{8}{27}=\frac56\cdot\frac13+\frac16\cdot\frac19.
```

Use these weights on successive differences and round upwards. The two regional credits are averaged over the physical fibres before sorting and rounded down in aggregate separately from the normalized base. All six margins are positive. Deleting a redundant 336 or 378 would preserve the hypotheses and contradict the corresponding comparison, which proves privacy.

## Verification

The [verifier](check.py) uses [six lists](weights.gz) and 781 regional tests per mode, 182 grouped. The least margin at `3H336` equals 8081138721 units of $10^{-15}$ in [fast](fast.txt) and [signed](signed.txt) arithmetic. The [audit](audit.py) checks [216 nominal placements, 188,832 address projections and 16,866 physical cells](audit.txt) with multiplicity. The [price review](review.py) inserts the exact endpoint $8/27$ in region 0 and integrates the grouped pair in region 1. Of [176,297 prices](review.txt), the 1,567 discrepancies are all one unit upwards in region 0. Use [the same external files and evaluators](../same60W/README.md#verification).

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
