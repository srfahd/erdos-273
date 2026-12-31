# Locating 336 on the half of 28

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and estimates of the two-pair theorem](../ninthX/README.md#conditional-theorem). In word `0100100`, geometry `555T` and orientation `111`, put 150 in the progression $R_0$ of 30 modulo 6 and 210 in the progression $R_1$ of 42. Suppose 270 has even residue. Write $H$ for the half of 28.

**The class at 336 lies in $R_1\cap H$ and has a private point.** Its residue agrees with 42 modulo 6 and with 28 modulo 4. **The class at 112 also has a private point in $R_1\cap H$.** The residues of 112 and 336 modulo 7 each differ from both those of 28 and 42.

## Proof

The [support theorem](../supportX60V/README.md) already gives presence and a private point at 336. Use its transformed coordinates and [fourteen restrictions](../supportX60V/signed.txt). The intersection $R_1\cap H$ has transformed residue 4 modulo 12. Suppose 336 lies outside it, leaving the residues $0,5,10,11$ modulo 12. Use these four residues for its price maximum.

Use [the placement of 88](../quarterX/README.md) and [the two compulsory pairs](../ninthX/README.md). The quarter $q$ of 88 and eighth $i$ of 112 range over $(0,0),(0,2),(3,0)$. Take $h=0,1$ for the half of 396. Put the common third of 126 and 378 at 0 in $R_1$, and the ninth of 378 at 0 within that region. Permuting descendants within the common third preserves all other prescribed addresses. In particular every divisor in the support table has ternary depth at most one. Let $y=0,1,2$ give the common third of 198 and 396 in $R_1$. The eighteen tags have the form `qXLihyy`.

Keep the [physical counts and prices](../quarterX/README.md#the-eighteen-comparisons) for equal thirds at 198 and 396. Add an individual count at 7 for 378 on ninth 0, following [the truncation rule at 112](../markX60V/README.md#proof). More explicitly, on sixteenth $t$ and ninth $j$ of $R_1$ take

```math
\begin{aligned}
b&=\min\{4,1+[t\equiv0\bmod2]+[t\equiv i\bmod8]+[j\equiv0\bmod3]+[j=0]\},\\[2pt]
c&=2+[t\equiv q\bmod4]+[j\equiv y\bmod3](1+[t\equiv h\bmod2]).
\end{aligned}
```

Here $b,c$ are the individual counts at 7 and 11 before the marks of 70, 210 and 330. Where all five individual conditions at 7 meet, omit 378 from this count only. This weakens the physical bounds by monotonicity. Use the same reduced count in the [mixed intersection saving](../end3FS0/README.md#a-mixed-intersection-saving-in-region-1), with $b\le4$ and $c\le5$. Retain the rectangle of 462, the full mixed prices of 126, 378, 198 and 396, and the [clipping in quarter 1 of region 0](../small280V/README.md#clipping-on-quarter-1-of-region-0). Both small regions remain available to 270.

Use [six lists of integer weights](weights.gz), one for each triple $(q,i,h)$, recalculating the coefficients for each $y$. Nine comparisons have negative base margins. After adding the separately rounded lower bound on the intersection saving, all eighteen margins are strictly positive. This excludes every address outside $R_1\cap H$.

## Exchanging 112 and 336

Apply [the exchange of 112 and 336](../same112DV/exchange.md) with the present hypotheses. The class at 112 is already [on the half of 28](../parity60V/README.md). Because $112\mid336$ and 336 has a private point, the two classes are disjoint.

Suppose 112 has no private point in $R_1$. Put 112 on the projection of the old class of 336. Put 336 on the old class of 112 restricted to $R_0$, a single class since $\operatorname{lcm}(112,6)=336$. The new 112 covers the old 336. On $R_1$, every old point of 112 had an unchanged covering label. The remaining odd progression is covered by 6. This preserves the frame, word, geometry, orientation, the placements of 150 and 210 and the parity of 270. Applying the result just proved forces the new 336 into $R_1$, a contradiction.

Thus both classes have private points in $R_1\cap H$. There 28 and 42 each cover their entire column modulo 7. Both 112 and 336 must therefore avoid both of these columns. If 112 and 336 occupy the same eighth, they also differ from each other modulo 7, by disjointness.

## Verification

The [verifier](check.py) uses 2,622 regional tests with multiplicity. The minimum normalized floor in units of $10^{-15}$ occurs at `0XL2011` and `0XL2022`, with 1147838532 in [fast mode](fast.txt) and 1147838533 in [signed mode](signed.txt). The [audit](audit.py) checks [566,496 projected addresses and 44,442 physical cells](audit.txt) and integrates the intersection saving on its three intervals. The [price review](review.py) checks [71,346 prices on 138 clipped tests](review.txt) by direct integration. All discrepancies from the direct ceiling are zero or one unit upwards.

Reproduce [the support table](../supportX60V/README.md#verification) first. Use [the external inputs and evaluators](../grouped40V/README.md#verification) from this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
