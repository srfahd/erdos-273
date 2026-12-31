# Locating 352 when 88 and 112 are in the same quarter of the half of 28

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and hypotheses used to locate the third of 378](../meet378DV/README.md#conditional-theorem). In word `0100100`, geometry `555T` and orientation `111`, take the normalized quarter of 88 and eighth of 112 both equal to zero.

**The class at 352 lies in the quarter of 88 and has a private point.** Its digit modulo 11 therefore differs from that of 88.

## Proof

Use [the placement of 280](../half280Q/README.md), [the placement of 336](../even336DV/README.md) and [the parity of 400](../parity400Q/README.md). In the normalized positions `0dL0yueh` of [the triple comparison](../tripleDV/README.md#the-688-positions) we have [equality of the thirds of 198 and 396](../meet198DV/README.md), and [equality of the thirds of 126 and 378](../meet378DV/README.md). Thus $y=e$ and $3\mid u$. The choices for $(y,u)$ are $(0,0),(0,3),(1,0),(1,3)$ in B, $(0,0),(1,0),(2,0)$ in C and $(0,0),(1,0)$ in D and F. Either half $h$ of 396 is allowed.

Write $R_1$ for the progression of 42 modulo 6, and $x=2t$ on the large parity in transformed coordinates. Suppose 352 is absent or outside the quarter of 88. Use the same price domains as in [the placement proof for 336](../even336DV/README.md), with these changes.

* Require $x\equiv4\bmod12$ at 336 and $x\equiv0\bmod2$ at 400.
* At 352 allow $x\not\equiv0\bmod8$. Absence is included by the zero option in the corrected maximum.
* For $h=0$ append suffix `99`. For $h=1$ use suffixes `09`, `29` and `49`, prescribing the eighth $r=0,2,4$ of 336 by $x\equiv2r\bmod16$. Eighth 6 can be exchanged with its sibling 2, carrying all descendants and preserving eighth 0 of 112, every quarter and every ternary digit. The second suffix digit 9 leaves 400 free on its prescribed parity.

This gives $11+11\cdot3=44$ comparisons. No location of 180 is needed.

For $h=1$ increase the individual count at 7 by one on eighth $r$ in $R_1$, truncating the resulting count to five. As in [the cap on the count at 7](../meet30DV/README.md#physical-counts-and-prices), this retains a lower bound for the individual length counted with multiplicity. Keep the two grouped events at 70 and 210 in the mixed credit, and keep the full ordinary mixed price of 336. Omit its additional increment from the [296 deductions](../all296DV/README.md) in this case. For $h=0$ use all 296 deductions with 336 unmarked. Neither ternary union applies.

Every margin is positive. Hence 352 lies in the quarter of 88. Removing a redundant class at 352 preserves all hypotheses, so 352 has a private point. Equality of digits modulo 11 would give containment in the class at 88, since $88\mid352$.

## Verification

The [verifier](check.py) uses [ten integer lists](weights.gz). For each suffix share one list for B and C, and another for D and F. Use separate lists at `0CL0101129` and `0CL0101149`. Recompute every price at each placement. Normalize the base, intersection saving and individual deductions separately by the total regional weight, round each down in units of $10^{-15}$ and sum. There are 6,497 tests per mode. The least resulting floor at `0CL0101099` is 1074645635 in both [fast](fast.txt) and [signed](signed.txt) arithmetic.

The [audit](audit.py) checks [placements, price domains, physical cells and deductions](audit.txt) independently. The [price review](review.py) checks [the clipped prices](review.txt) by direct integration. From this directory use [the external inputs and evaluators](../even420V/README.md#verification).

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
