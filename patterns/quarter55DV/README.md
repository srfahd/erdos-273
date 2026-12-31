# Locating 352 and 400 when 198 is outside the progression of 42

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and hypotheses used to locate the pair](../zone198DV/README.md#conditional-theorem). In word `0100100`, geometry `555T` and orientation `111`, put 150 in the progression $R_0$ of 30 and 210 in the progression $R_1$ of 42. Suppose 198 is absent or outside $R_1$.

**The class at 352 lies in the same quarter as 88. The class at 400 has odd residue. Each has a private point.**

## Proof

Use [the placement of both 198 and 396](../zone198DV/README.md) in transformed region 5. Restrict their price maxima to residue 5 modulo 6. Keep the [other positions, counts and prices](../zone198DV/README.md#the-ninth-of-378) including the normalized ninth of 378. These comparisons do not require any relation between 198 and 396 modulo 9.

Use the same sixteen four-character prefixes. Write $q$ for the quarter of 88. The penultimate character now gives one of two independent tests. Neither 352 nor 400 has an individual mark.

* In A suppose 352 is absent or outside the quarter of 88. Take its maximum cumulative price over transformed addresses different from $2q$ modulo 8.
* In B suppose 400 is absent or has even residue. Take its maximum cumulative price over odd transformed addresses.

The violating addresses admit absence by nonnegativity. All 88 comparisons have positive margin. Removing a redundant class at either label would preserve the hypotheses, including privacy of 270. This proves both private point assertions.

## Verification

The [verifier](check.py) uses [sixteen integer lists](weights.gz) on 6,026 regional tests per mode. It reuses each B list for C and each D list for F in the second character, recalculating prices and physical counts. Normalize the base and credit separately by total regional weight, round each down in units of $10^{-15}$ and sum. The smallest final floor is 97114888 at `0DL0A1` in [fast mode](fast.txt) and [signed mode](signed.txt).

The [audit](audit.py) checks [36 raw positions for 378, 2,769,536 projected addresses and 131,292 physical cells](audit.txt) with multiplicity. The [direct integration](review.py) checks [14,993 prices on 29 distinct clipped tests](review.txt).

Reproduce [the two earlier locations](../zone198DV/README.md#verification) first. Use [the external inputs and evaluators](../grouped40V/README.md#verification) from this directory with assertions enabled.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
