# Simultaneous placements with 270 by 30 and common digit F

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and hypotheses of the comparison at 250](../newLeftFV/README.md#conditional-theorem). Thus in word `0100100`, geometry `555T` and orientation `111`, 150 and 270 lie in the progression $R_0$ of 30 modulo 6, 210 lies in the progression $R_1$ of 42 and 70, 100, 150 and 210 all use the same digit $F$ modulo 5. Let $H$ be the half of 28 and $K$ the other half.

* **198 and 462 occur in $R_1$. Both 336 and 420 occur in $R_1$ on $H$. The class at 280 is on $H$. The class at 240 lies in $R_0$, and 352 is in quarter 3.**
* **All 82 classes in the [support table](support.txt) must occur with the indicated placements.** This includes the seven above. In particular 630 and 882 also occur in $R_1$. Each of the 82 classes has a private point.
* **The class at 210 has a private point on $H$.** Thus its column modulo 7 differs from that of 28.

## Proof

Use [the comparison with 270 by 30](../newLeftFV/README.md#two-comparisons) with quarter 3 of 88, eighth zero of 112 and the [five previous placements](../fiveFV/README.md). Place 126 on third zero of region 1 and 270 on ninth zero of region 0. By the [new lift of 250](../newLeftFV/README.md), take the case N with $P=L=8$ and $N=1$ in the [reduction modulo 125](../even250FV/README.md#counting-residues-modulo-125). Delete no 250. Delete 270 in quarter 1 on its ninth as before. In quarter 1 of region 0 use the [clipping procedure](../evenLeftFV/README.md#quarter-1) with $w=112$.

Use [the mark of 330 in region 1](../newLeftFV/README.md#the-mark-at-11). In this region the reduced width $T$ of the event for 70 and 210 equals $(24-5[t\text{ odd}])v_5/25$ if $d\le208+40[t\text{ odd}]$, where $t$ is the binary eighth. Otherwise take the ordinary suppressed width. In particular the pure and high coefficients use the same reduced width as the mixed prices.

Apply [the simultaneous inequality](../fiveFV/README.md#one-inequality) to the seven claims using the previously permitted addresses. The first five positions in the statement concern 198, 462, 336, 420 and 280. In transformed coordinates the respective conditions are residue 4 modulo 6 for the first two, 4 modulo 12 for the next two and 0 modulo 4 for 280. The last two conditions are 0 modulo 6 at 240 and 6 modulo 8 at 352. The minimum gain less the unrestricted deficit is positive.

Apply [the exact address calculation](../moreRightFV/README.md#recovering-placements) to all labels, with the singleton credit included in the unnormalized gap. Its derivation uses only the replacement of a maximum by one term. It needs no assumption on the region of 270. Each row `m d r1 r2 ...` in the table gives the allowed residues modulo $d$ of the **transformed** address of $m$ in the stated normalization. Each missing or redundant class would give an excluded absence, since none of these labels is among the defining hypotheses.

Finally apply [the exchange of 210 and 420](../moreRightFV/README.md#the-private-point-at-210). If 210 had no private point on $H$, project 420 to 210 and place 420 on the old 210 restricted to $K$. This preserves coverage, as 420 has a private point and so was disjoint from 210. The [common-digit theorem](../common111V/README.md) restores the common digit $F$ of 70 and 210. The region of 270 remains $R_0$, and the result just proved forces 420 onto $H$, a contradiction.

## Verification

The [verifier](check.py) uses [one integer list](weights.gz) with 265 tests. For the seven claims the normalized floors are 179441567 in [fast mode](fast.txt) and 179441568 in [signed mode](signed.txt), in units of $10^{-15}$. The [support calculation](support.py) uses the exact gap before rounding.

* The [physical audit](audit.py) checks [31,472 projections and 5,454 cells](audit.txt) with multiplicity, including the coefficients on nine clipped tests.
* The [price integration](review.py) checks [4,653 clipped and 66,176 ordinary prices](review.txt).
* The [full residue calculation](residues.py) recovers [2,288 cumulative charges](residues.txt). The [separate replays](split.py) check [all seven violations](split.txt), recovering one unit from combined rounding in each case.

Use [the external files and evaluators](../grouped40V/README.md#verification) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
for script in review residues split support
do
    python3 -B "$script.py" "$NOTE25" "$UPDATE" --signed | diff -u "$script.txt" -
done
~~~
