# Simultaneous placements with 270 by 42 and common digit F

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and hypotheses of the comparison at 250](../newRightFV/README.md#conditional-theorem). Thus in word `0100100`, geometry `555T` and orientation `111`, the class at 150 lies in the progression $R_0$ of 30 modulo 6, the classes at 210 and 270 lie in the progression $R_1$ of 42, and 70, 100, 150 and 210 all use the same digit $F$ modulo 5. Let $H$ be the half of 28 and $K$ the other half.

* **198 and 462 occur in $R_1$. Both 336 and 420 occur in $R_1$ on $H$. The class at 280 is on $H$.**
* **All 77 moduli in the [support table](support.txt) must occur with the indicated placements.** This includes the five above. In particular 630 and 882 also occur in $R_1$. Each of the 77 classes has a private point.
* **The class at 210 has a private point on $H$.** Thus its column modulo 7 differs from that of 28.

## Two comparisons

Use the [normalization of the comparison at 250](../newRightFV/README.md#four-comparisons) with quarter 3 at 88, eighth zero at 112 and the [five previous placements](../fiveFV/README.md). Place 126 on third zero of region 1. In case B put 270 on ninth zero inside this third and in case C on ninth one outside. By [the new lift](../newRightFV/README.md), 250 occupies a lift of $F$ modulo 25 distinct from the lifts at 100 and 150. Thus use tags `3NB` and `3NC`. The two possible digits of 270 need no distinction.

Use the same compulsory counts as in that comparison, counting the eight thousandths at 250 everywhere in both large regions. There is no singleton deletion credit. In the [lift reduction](../even250FV/README.md#counting-residues-modulo-125) take $P=L=8$ and $N=1$. This gives one additional residue removed from the common event modulo 125 whenever the cap permits the reduction. The counts at 7 including the marked targets are at most six.

In tests contained in quarter 1 of $R_0$, use the [clipping comparison](../evenLeftFV/README.md#quarter-1) for the resulting width $112/1000$ before multiplication by $\gamma_5$. Thus the two endpoint weights are $72/160$ and $88/160$, and the relative high factor at rank zero of 5 uses $-88/(800-d)$ for $d=1000\delta_5$. As in [the previous calculation in quarter 1](../newRightFV/README.md#quarter-1), the nominal final singleton at 270 gets no charge here. No new placement contributes to the compulsory counts, clipping or prices.

## Recovering placements

Use [the comparison of several possible violations](../fiveFV/README.md#one-inequality). For a label $m$ let $f_m(r)$ be its total weighted price at address $r$ in transformed coordinates modulo $g=\gcd(m,144)$. Use the actual price units, dividing the stored prices by the common scale. Let $A_m$ be the previously allowed addresses and put $M_m=\max_{r\in A_m} f_m(r)$. Let $G$ be the exact unnormalized comparison with all these maxima and any singleton credit. Here the credit vanishes.

An address can occur only if

```math
G+M_m-f_m(r)\le 0.
```

Indeed substituting its address for the maximum preserves the necessary nonpositive comparison. All other charges remain bounded by their original maxima. For an absent label the analogous condition is $G+M_m\le 0$, using zero cost. All labels being newly placed are outside the compulsory counts, so the same full orders and sublist bounds still apply. In particular no increments for other mixed labels are recomputed. The [verifier](check.py) checks the first five assertions using the maximum over the violating addresses together with zero, rounding the base and each possible saving down separately. At 280 and 420 the previous odd parity is retained when taking both maxima.

The [support calculation](support.py) applies the exact inequality to each address separately, retaining the union of the surviving addresses over B and C. Each row `m d r1 r2 ...` of the [result](support.txt) gives the necessary residue set $\lbrace r_1,r_2,\ldots\rbrace$ modulo $d$ for the **transformed** address of $m$. The divisor $d$ of $g$ is chosen as small as possible while describing exactly this union by reduction. The table lists every label for which this union is smaller than $A_m$. Each such label satisfies $G+M_m>0$ in both comparisons. Thus each is present. If a class were redundant, deleting it would preserve the original hypotheses and give an excluded absence. This proves privacy.

## The private point at 210

Suppose 210 has no private point on $H$. Since 420 has a private point, its original class is disjoint from 210. Otherwise the class at 420 would be contained in 210. Replace 210 by the projection of 420 modulo 210 and place 420 on the old 210 restricted to $K$. This restriction is a single class since $\operatorname{lcm}(210,4)=420$. Coverage is preserved. All previously private points of 210 are on $K$, and 420 was disjoint from the other half of the old class as well.

The frame, word, geometry, orientation, location of 150 and membership of 210 in $R_1$ are unchanged. Apply [the common-digit theorem](../common111V/README.md) to this new cover. Its class at 210 agrees modulo 5 with 70, hence still has digit $F$. The position of 270 is unchanged. The placement just proved would force the new 420 onto $H$, a contradiction. Finally, 28 would cover all of 210 on $H$ if their columns coincided.

## Verification

The [integer list](weights.gz) gives two comparisons with 334 tests in total. The minimum normalized floor for the first five assertions occurs in `3NB` and is 1738608788 in [fast mode](fast.txt) and 1738608790 in [signed mode](signed.txt), in units of $10^{-15}$.

* The [physical audit](audit.py) checks [62,944 projections and 7,128 cells](audit.txt) with multiplicity, including the coefficients on 20 clipped tests.
* The [direct integration](review.py) checks [10,340 clipped and 77,550 ordinary prices](review.txt).
* The [full residue calculation](residues.py) recovers [3,392 cumulative charges](residues.txt). The [separate replays](split.py) check [all ten violations](split.txt), recovering one unit from combined rounding in four cases.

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
