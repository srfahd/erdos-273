# One third for the pair at 198 and 396 on the small grid

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and hypotheses used to locate the pair](../zone198DV/README.md#conditional-theorem). In word `0100100`, geometry `555T` and orientation `111`, put 150 in the progression $R_0$ of 30 and 210 in the progression $R_1$ of 42. Suppose 198 is absent or outside $R_1$.

**The classes at 198 and 396 occur in transformed region 5. Their residues agree modulo 9 and differ modulo 11.**

## Proof

Both classes occur in region 5 and have private points by [the two comparisons at 198 and 396](../zone198DV/README.md). Their traces on the [free grid before reservations](../gridDV/README.md#the-small-parity) must use the two available rows 5 and 8 modulo 9, possibly the same row. The three binary columns there are all 3 modulo 4.

Suppose the two classes occupy different rows. The low part of each is 11. On each cell of a test in region 5 at most one of the classes imposes a condition at 11. As in [the argument for disjoint supports](../union198T/README.md#combining-disjoint-ternary-supports), replace these two indicators by one indicator on their union before forming mixed prices. The digit at 11 may depend on the cell. The individual loss uses only the type of the condition. Enlarge the union to the full test by monotonicity.

In each test in region 5 give this new condition the index 198 and remove 396 from all mixed prefixes, assigning zero to its price. The projected addresses admitted by the test at 198 are all three residues 5, 11 and 17 modulo 18. Thus its cumulative price includes this full charge for every allowed address. Explicitly, on each rank block in the compressed $47$ by $41$ domain, include the individual type $(0,0,1)$ at 198 and drop the type at 396 if present. Apply the [ordinary mixed calculation](../rederive339/README.md#compression-and-one-hand-calculation) with 5 as singleton and target 7. Pure costs and the later-prime estimates are unchanged.

Use both location restrictions in all price maxima. Keep the [other counts and prices](../zone198DV/README.md#the-ninth-of-378), with the sole further relaxation of omitting the individual condition of 378 at 7. Thus the individual counts at 7 and 11 before marking are at most four and three on $R_1$. Keep the rectangle at 462 and the mixed intersection saving with 70, 210 and 330. No position inside the third of 126 or outside it is needed for 378. These sixteen comparisons have positive margins.

Thus 198 and 396 occupy the same third. Agreement also modulo 11 would put 396 inside 198, since their parities agree and $198=2\cdot9\cdot11$. This contradicts the private point at 396.

## Verification

The [verifier](check.py) uses [four integer lists](weights.gz) indexed by the quarter of 88 and the eighth of 112. Each mode covers 904 regional tests with multiplicity. Normalize the base and credit separately by total regional weight, round each down in units of $10^{-15}$ and sum. The smallest final floor is 75801581937 at `0BL0` in [fast mode](fast.txt) and [signed mode](signed.txt).

The [audit](audit.py) checks [72 disjointness cases on the free grid, 126 rank blocks in the union calculation, 503,552 projected addresses and 22,896 physical cells](audit.txt) with multiplicity. The [direct integration](review.py) checks [5,170 prices on ten distinct clipped tests](review.txt).

Reproduce [the two location comparisons](../zone198DV/README.md#verification) first. Use [the external inputs and evaluators](../grouped40V/README.md#verification) from this directory with assertions enabled.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
