# Locating both 198 and 462 in the progression of 42

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and estimates of the separation theorem](../same112DV/README.md#conditional-theorem). In word `0100100`, geometry `555T` and orientation `111`, let 150 lie in the progression $R_0$ of 30 modulo 6 and 210 in the progression $R_1$ of 42. Suppose 250 has even residue or is absent.

**Both 198 and 462 lie in $R_1$. In tag `3FS0`, 180 must also lie in $R_0$ on the half of 28.**

## Proof

Use [the twelve tags for 88, 270 and 112](../same112DV/README.md#twelve-comparisons) and the [transformed coordinates](../routes389/README.md#proof). Each of 180, 198 and 462 is compulsory by the [39 simultaneous restrictions](../markSmall60V/support.txt). For each tag start with all those restrictions and the [distinct eighths of 336 and 112](../same112DV/README.md). In the price maximization restrict the three labels in successive comparisons as follows. A dash retains all previously allowed addresses for that label in the starting table.

| Stage | Tags | 198 modulo 6 | 462 modulo 6 | 180 modulo 12 |
|---|---|---|---|---|
| A | All twelve | 0, 3, 5 | — | — |
| B | All twelve | 4 | 0, 5 | — |
| C | `3FS0` | 4 | 4 | 4, 5, 10, 11 |

Keep exactly the individual lengths, marked events, clipping on quarter 1 of $R_0$ and singleton credit of [the comparison at 39 moduli](../markSmall60V/README.md). In particular none of 180, 198, 280, 336, 420 and 462 needs an additional physical mark. This changes only the domains of the price maxima. The restrictions on 336 and the table hold simultaneously by the preceding results, independently of any hypothesis in the three rows.

For a comparison with total test weight $W$, add to the integer lower bound from the price comparison the floor of $10^{15}/W$ times the sum of the weighted singleton credits. Both roundings are downwards. A covering requires this sum of bounds to be nonpositive. There are 19 distinct [lists](weights.gz). For C-type placements of 270 reuse the B-type coefficients and evaluate the geometry anew. With multiplicity the 25 comparisons contain 2,322 regional tests. Their smallest margins in units of $10^{-15}$ are 8130995517 at stage A, 14405996032 at B and 137649964 at C in both [fast](fast.txt) and [signed](signed.txt) arithmetic.

Stage A therefore forces 198 into $R_1$. Stage B then forces 462 there. In `3FS0` stage C leaves only address 0 modulo 12 for 180, as claimed.

## Checks

The [geometry audit](audit.py) reconstructs the address projections and cell coefficients. It checks [786,800 projections and 44,802 cells](audit.txt) with multiplicity. A [separate integration](review.py) checks [35,156 prices](review.txt) on 68 clipped tests, including 4,385 upper roundings by one unit. The [vector check](vectors.py) applies the two necessary conditions to the earlier [price vectors](../batch420DV/vectors.json) and their [free-grid replacements](../gridDV/vectors.json). In each file [nine fail at A and the other three at B](vectors.txt). This last check is independent of the proof.

First reproduce the [support table](../markSmall60V/README.md#verification) and the separation theorem. Use [the external inputs and evaluators](../grouped40V/README.md#verification) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
python3 -B vectors.py | diff -u vectors.txt -
~~~
