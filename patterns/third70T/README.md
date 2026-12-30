# A forbidden digit at 180 on the half of 28

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and placements used to locate 462 and 336](../alsoRightT/README.md#conditional-theorem). Thus the geometry is `555T` in `111-023-0123`, with 150 in the region $R_0$ of 30 and both 210 and 270 in the region $R_1$ of 42.

**If 180 lies in $R_0$ on the half of 28, it differs from 60, 70 and 210 modulo 5.**

## Proof

The [common digit](../other100T/README.md#consequence-for-the-common-digit) of 60, 70 and 210 is known. Suppose 180 also uses it and occupies the indicated half $H_0$ in $R_0$. Normalize its third there to third zero. On this part of $H_0$ the trace of 70 is contained in the row of 180. In particular we may omit the trace of 70 there. This omission is disjoint from quarter 1 of $R_0$, where we use the [failing choices of the first grid test](../liftR1/README.md#two-tests-on-the-same-grid) to omit 150. Keep 70 on quarter 1 regardless of the row chosen there.

Use [the same placements and physical counts as for the opposite half](../high180T/README.md#proof) with the following changes. Prescribe transformed residue 0 modulo 12 at 180. At 88 take quarter $s=0,1,3$ with transformed residue $2s$ modulo 8, since quarters 0 and 2 can be exchanged. When $s=3$ this exchange is still free, so put 280 on quarter 0 by [the placement of 280](../half280T/README.md). Otherwise prescribe only parity at 280.

### Two-thirds support for 70

In a test contained in $H_0$ of region 0, the retained label 70 occupies two thirds of the ternary rows with full binary width. Keep its nominal address unchanged. For the [initial interval comparison](../rederive339/README.md#compression-and-one-hand-calculation) use the first 54 of 81 rows instead of all 81. In the mixed prices use a half average of two computations, first with the original ternary depth of 70 and then with depth two.

Indeed both computations contain 70 on the inner 27 rows. On the outer 54 rows only the first computation contains it, whereas the shortened event occupies just the first 27 of these rows. Every other mixed indicator is constant across the outer strip at fixed binary rank. The discount at rank zero of 5 affects only labels coprime to 5. Since 70 is divisible by 5, the list eligible for this discount is the same on the two pieces. Thus their combined discount suffices, as in [the analogous shortening by a ninth](../fine70/README.md#when-270-has-digit-g). The equality of averaged prices holds on every prefix and hence for the increments. Round the average upward. Keep the ordinary full price for 70 in every other test, including the test on the entire region.

### Physical changes

On binary eighth $q$, ternary ninth $j$ and region $z$ let $Y=[z=0][q\text{ even}][3\mid j]$. Use the actual contribution $200Y$ of 180 in the compulsory length $1000a$ instead of the term for 180 on the opposite half. Apply no replacement of lifts. Add $[q\bmod4=s]$ to $11c$ for 88.

Mark 70 at 7 except where $Y=1$. Then mark 210 in region 1, followed by 280 if $s=3$ and $q\bmod4=0$. Stop after $6-7b$ marks, always keeping the pair in region 1. Mark 330 at 11 in region 1. If there are no marks on a fibre, the [joint comparison](../halves02/README.md#one-pair-and-additional-marks) uses the product of the three singleton bounds there. Use [the seven simultaneous representatives](../half280T/README.md#simultaneous-ninths) of the ninths of 270 and 378, with 126 on third zero. The three positive base margins suffice to contradict coverage.

## Verification

The [verifier](check.py) uses [integer weights](weights.gz) on 290 regional tests including 72 grouped tests. The smallest final margin in units of $10^{-15}$ occurs at `3` and is 28168022199 in both [fast](fast.txt) and [signed](signed.txt) arithmetic. The [audit](audit.txt) checks 94,416 projected residues, all 81 simultaneous positions of the ninths, physical and rank profiles and the grouped prices. It also splits the outer ternary strip directly on 18 distinct requests for the shorter price. This gives 9,264 identical increments and 42 for which the verifier rounds up by one further unit.

Use the [same external inputs and compiled evaluators](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
~~~
