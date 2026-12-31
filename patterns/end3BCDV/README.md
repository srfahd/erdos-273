# Quarter 3 of 88 and the progression of 270 for even 112

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and estimates for even 112](../even112DV/README.md#conditional-theorem). In word `0100100`, geometry `555T` and orientation `111`, put 150 in the progression $R_0$ of 30 and 210 in the progression $R_1$ of 42. Suppose 112 has even residue and 88 occupies transformed quarter 3.

**Then 270 cannot lie in $R_1$.** This excludes B and C for this quarter.

## Proof

Use [the eight compulsory placements](../even112DV/README.md) together with [the placement of 396](../loc396DV/README.md). Hence 336 lies in $R_1$ on the half $H$ of 28. Put it in eighth 0 by exchanging the two quarters in $H$ and their child eighths as necessary, carrying all finer positions along. The quarters of 40 and 88 are on the opposite half. The large-side permutations preserve every other address requirement, and the normalization is independent of 112 on the small parity. Thus 336 has transformed residue 16 modulo 48.

Use the twelve tags `3BL9hy` and `3CL9hy`. The transformed half $h=0,1$ of 396 gives residue $4+6h$ modulo 12. The third $y=0,1,2$ of 198 gives residue $1+3y$ modulo 9. Use the usual normalization of 126 on third 0 and 270 on ninth 0 in B or ninth 1 in C. The third of 396 and ninth of 378 are unrestricted.

Start with [the stage S comparison](../restore112DV/README.md#three-comparisons), restricting the address maxima of 396 and 336 as above. In $R_1$ add one individual condition at 7 on eighth 0 for 336, and one at 11 on third $y$ for 198. Thus the individual counts at 7 and 11 are both at most four, and the length at 5 is at most 648 thousandths. Keep the high and pure bounds with the rectangle of 462. Include the [mixed intersection saving](../end3FS0/README.md#a-mixed-intersection-saving-in-region-1) for the grouped pair 70 and 210 and the mark of 330. Here $U\ge v_5\ge W_1$ throughout, including the ninth of 270. Take the saving on the physical list once before compression. All mixed prices and the clipped comparison in quarter 1 of $R_0$ are unchanged.

The [three lists](weights.gz) use one list when $h=0$ and separate lists for B and C when $h=1$. The [verifier](check.py) makes twelve comparisons with 1,467 regional tests with multiplicity. The smallest normalized floor is 871803516 in units of $10^{-15}$ at `3CL912` in both [fast](fast.txt) and [signed](signed.txt) arithmetic. This proves the claim.

## Verification

The [audit](audit.py) checks [377,664 projected addresses and 33,210 physical cells](audit.txt) with multiplicity. It integrates the mixed saving on three intervals, discarding the joint increment of the two marks. The [direct integration](review.py) checks [13,959 clipped prices](review.txt) over 27 tests. Use [the external inputs and evaluators](../grouped40V/README.md#verification) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
