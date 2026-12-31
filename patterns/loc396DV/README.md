# Locating 396 when 112 has even residue

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and estimates for even 112](../even112DV/README.md#conditional-theorem). In word `0100100`, geometry `555T` and orientation `111`, put 150 in the progression $R_0$ of 30 and 210 in the progression $R_1$ of 42. Suppose 112 has even residue.

**The class at 396 lies in $R_1$ and has a private point.**

## Proof

Use the [eight compulsory placements](../even112DV/README.md) and [the exclusion of quarter 1 at 88](../restore112DV/README.md). The eight tags are `qDL9` with the normalized quarter $q=0,3$ and the letter in the second position ranging over B, C, D and F, according to the placement of 270.

Suppose 396 is absent or outside $R_1$. In the [stage S comparison](../restore112DV/README.md#three-comparisons) make just one change. For 396 take the maximum price over transformed addresses different from 4 modulo 6. The maximum is nonnegative, so it admits absence. All physical counts, coefficients and prices are unchanged. In particular 198, 378 and 396 need no individual marks. Only the quarter exclusion is used from the restoration bounds.

The [two lists](weights.gz), one per quarter, give 500 regional tests with multiplicity. The smallest normalized floor is 15554200855 at `0DL9` in units of $10^{-15}$ in both [fast](fast.txt) and [signed](signed.txt) arithmetic. This excludes every violation. If 396 had no private point it could be removed without affecting the hypotheses, giving the excluded case of absence.

## Verification

The [audit](audit.py) checks the changed domain separately over [251,776 projected addresses](audit.txt) with multiplicity and uses the stage S audit with the new lists. The [direct integration](review.py) checks [16,544 clipped prices](review.txt) over 32 tests. Use [the external inputs and evaluators](../grouped40V/README.md#verification) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
