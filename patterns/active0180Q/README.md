# Locating 180 on the parity of 30 and 42 when 88 lies on the half of 28

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and hypotheses used to locate 462](../tripleDV/README.md#conditional-theorem). In word `0100100`, geometry `555T` and orientation `111`, take 150 with 30 and 210 with 42 modulo 6. Write $R_0,R_1$ for these progressions. Take the quarter of 88 to be 0 and the normalized eighth of 112 to be 0 or 2.

**The class at 180 lies in one of these two progressions and has a private point.**

## Proof

Use [the 44 positions of the half comparison](../opposite0180Q/README.md#proof). The only change to its inequality is the price domain of 180. Suppose 180 is absent or lies outside both progressions. Allow its transformed price address to be 1, 2, 3 or 5 modulo 6. Absence is allowed because every price at 180 is nonnegative. The mark and clipping rules, including the [296 deductions](../all296DV/README.md), do not use 180.

The positive margins exclude every position. Removing a redundant class at 180 preserves the hypotheses, including privacy of 270. Hence 180 has a private point. Combined with [the quarter 3 calculation](../active180Q/README.md) and [the exclusion of quarter 1](../freeQ1DV/README.md), this forces the location and privacy of 180 throughout the family.

## Verification

The [verifier](check.py) uses [eight integer lists](weights.gz), one for each normalized eighth of 112, half of 396 and group B/C or D/F. Recompute the prices and physical counts. Normalize the base, credit and each deduction separately by total regional weight, round each down in units of $10^{-15}$ and sum. There are 4,965 regional tests per mode. The least resulting floor at `0DL01011` is 5230744010 in both [fast](fast.txt) and [signed](signed.txt) arithmetic.

The [audit](audit.py) checks [the positions, counts and deductions](audit.txt) independently. The [price review](review.py) checks [8,272 clipped prices](review.txt) by direct integration. From this directory use [the external inputs and evaluators](../even420V/README.md#verification).

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
