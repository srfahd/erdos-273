# Four witnessing quarters of 150 for distinct digits

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../finish1100/README.md#conditional-theorem), the word `0100100`, [geometry `555T`](../loss0100/README.md#geometry) and orientation `101` or `111`. Suppose 150 lies in the progression $R_0$ of 30 and 210 lies in the progression $R_1$ of 42 modulo 6. Assume 70 and 210 have distinct digits at 5.

**All four quarters belong to the first set $A$ of [witnessing quarters](../sixQuarters/README.md#conditional-theorem).** This conclusion does not require any restriction on the second set $B$.

In particular 150 differs from 60 and 40 modulo 5 and from 100 modulo 25. In `111`, 10, 30, 40 and 60 occupy four distinct digits at 5, with 100 and 150 on the fifth digit. Indeed in quarter 1 the [first test](../liftR1/README.md#private-columns-in-the-progression-of-30) gives simultaneous private points for all active rows and lifts. In `101` use an additional first-test witness in quarter 0 for 60.

## Proof

Use [the same compulsory placements](../unionMasks/README.md#retaining-the-two-rows-on-selected-tests). Suppose quarter $i$ is outside $A$. Remove 150 on that quarter of region 0 using the failing choices of the first test. Keep **all** of region 1 unchanged. In region 1 the distinct digits of 70 and 210 therefore give the union prices on every test. In region 0 keep only the mark at 70 and use the same shortened trace for 150 as before. Relabel quarters 0 and 2 as necessary to take $i=0,1,3$.

Use [the ternary cases L, B and C for 270](../union250/README.md#five-comparisons-per-orientation), with 126 on third zero of region 1. In case L use region 0 and ninth 0 for 270. In cases B and C use region 1 and ninth 0 or 1 respectively, distinguishing whether the third of 270 agrees with that of 126. The mixed calculation keeps only the region of 270. The mandatory contribution at 5 from this class counts with multiplicity even on fibres where the row may be reassigned.

For each orientation and omitted quarter test these three cases. In `111-1L` distinguish additionally the quarter of 88, taking $r=0,1,3$. This binary interchange is valid because the omitted quarter is 1. For all other cases set $r=4$ and leave 88 at its required parity.

Use [the previous physical lengths](../unionMasks/README.md#physical-bounds) with the following changes.

* Add $1/5$ to $a$ on the indicated ninth of 270.
* Add $1/11$ to $c$ on quarter $r$ when specified.
* Use the union of the two digits at 5 throughout region 1. Use the [two strip averages](../union250/README.md#the-union-across-ninths) when the length at 5 changes on one ninth. No mark at 11 from 330 is needed.
* Retain the [singleton excess](../rows180/README.md#the-physical-lengths) of the physical lengths above one in region 0. Take no additional overlap or mixed credit.

All comparisons are positive, contradicting coverage. In particular this strengthens [the result for two shortened labels](../unionMasks/README.md#conditional-theorem) by considering 150 alone.

## Verification

The [verifier](check.py) uses 20 comparisons sharing 14 files of integer weights, with 2,691 regional tests including 546 union tests. The [audit](audit.txt) covers all 576 combinations of orientation, missing quarter, quarter of 88, region and ninth of 270. It checks projected addresses, physical profiles, sorted strips, shortened lengths and the excess correction. The minimum normalized floors are 708721209 in [fast](fast.txt) and 708721212 in [signed](signed.txt) arithmetic, in units of $10^{-15}$ at `101-0L`.

Use the [inputs and evaluators](../sixQuarters/README.md#verification) and run in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
~~~
