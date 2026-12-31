# Three distinct lifts at 100, 150 and 250

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and estimates for the two-digit theorem](../digitX/README.md#conditional-theorem). In word `0100100`, geometry `555T` and orientation `111`, put 150 in the progression $R_0$ of 30 modulo 6 and 210 in the progression $R_1$ of 42. Suppose 270 has even residue.

**The three classes at 100, 150 and 250 agree modulo 5 and have pairwise distinct residues modulo 25.** The private points of 250 occupy at least six of its eight lifts modulo 6000 in $R_0$ and at least two of its eight lifts in $R_1$. Here an integer is private if it belongs to no other class of the covering.

## Removing 250 in just one progression

Use the [normalization of the comparison at 240](../loc240X/README.md#proof). Keep the original parity of 250 and use the established progression of 240 with its three allowed residues modulo 24. Do not mark the eighth of 240. The tags `qXLihdz` use the three pairs of quarter of 88 and eighth of 112, both halves $h$ of 396 and both placements $d$ of 180. These are A in region 5 and D in $R_0$ on the half $H$ of 28. Write $K$ for the other half. As before, only at `3XL01` fix 352 on sixteenth 3 and count its physical mark.

For $z=0,1$ drop the class of 250 **only on tests in $R_z$**. Its original position remains fixed. Recompute the bands and the pure and high coefficients without the eight thousandths at 5 on these tests. In $R_1$ this includes using the reduced length in [the intersection calculation](../thirdX/README.md#counting-the-fifth-individual-condition-at-7) when $z=1$. In $R_0$ use [the clipped calculation](../small280V/README.md#clipping-on-quarter-1-of-region-0) with remaining width 120 when $z=0$, and 112 when $z=1$. The fixed prefix includes 250 exactly in the latter case. On each affected test move 250 last, just before 70 if 70 is omitted, and set its charge to zero. This preserves the order of the remaining list. All other tests are unchanged.

Apply the [loss inequality with exceptions](../exposed352X/README.md#how-to-charge-an-exposed-residue). Every exceptional point is a private point of 250 in $R_z$. The three auxiliary primes enter the comparison as usual. Here we only need the marginal bound at 5.

## Counting the lifts

For $M=6000$ or $18000$, a residue of 250 in $R_z$ has $M/750$ lifts modulo $M$ by the Chinese remainder theorem. Indeed $750=\operatorname{lcm}(250,6)$. Each binary eighth $i$ (transformed residue $2i$ modulo 16) corresponds to one such lift for 6000 and three for 18000. The latter three specify the ternary third as well. These moduli use only the coordinates at 2, 3 and 5.

A test of weight $w$ with cap $d/1000$ at 5 can charge at most $1000w/(M(1000-d))$ to an entire compatible residue. This follows from full-period normalization and the marginal density bound at 5. Conditional restrictions at the other primes cannot increase the charge. A test on $R_z$ with binary parameters $(l,u)$ is compatible only if $i\equiv u\bmod 2^{l-1}$. Thus for a comparison of total weight $W$, put

```math
r_i=\frac1{MW}\sum_{\substack{\text{tests on }R_z\\ i\equiv u\bmod 2^{l-1}}}
 \frac{1000w}{1000-d}.
```

Repeat each $r_i$ exactly $M/6000$ times. In descending order add these rates until the sum reaches the verified positive margin in mass units. At least that many different residues must contain private points. This test permits a different choice of exceptional points in different comparisons, and within each comparison uses the same occupied residues for every test.

The [24 comparisons](signed.txt) give the following lower bounds, taking the minimum in each row separately.

| Placement of 180 | Progression | Modulo 6000 | Modulo 18000 | Regional tests |
|---|---|---:|---:|---:|
| A | $R_0$ | 7 | 19 | 835 |
| D | $R_0$ | 6 | 17 | 865 |
| A | $R_1$ | 2 | 4 | 767 |
| D | $R_1$ | 2 | 5 | 880 |

## Forcing the fifth digit

The classes at 10 and 30 are active throughout $R_0$. The class at 60 is active on its four eighths in $K$. Coincidence with any of the three digits would leave at most four eighths available to 250, contradicting the table. Likewise equality with 100 or 150 modulo 25 is impossible since their supports in $R_0$ include $K$ and all of $R_0$ respectively.

Suppose 250 uses the digit of 40. Two eighths of $R_0$ are then lost at once, excluding A. In D, if 240 also uses this digit, it removes a third eighth since [the six allowed eighths](../loc240X/README.md) avoid the quarter of 40. This contradicts the bound of six.

The [two-digit theorem](../digitX/README.md) now puts 240 on $H$ with the digit of 60 and 180 on $H$ with the digit of 40. Count modulo 18000. Of the 24 lifts of 250 in $R_0$, the quarter of 40 removes six. The third of 180 on $H$ removes four more, disjoint from the quarter of 40. This leaves at most fourteen lifts, below seventeen. Hence 250 also differs from 40 modulo 5.

By [the witness in the quarter of 40](../locate270T/quarter.md), the sole remaining digit is the common digit of 100 and 150, which use different lifts modulo 25. This gives all the assertions.

## Verification

The [verifier](check.py) uses [24 integer lists](weights.gz) and 3,347 regional tests. Both [fast](fast.txt) and [signed](signed.txt) arithmetic have minimum floor 19292385568 in units of $10^{-15}$. The [audit](audit.py) checks [755,328 projected addresses and 61,704 cells](audit.txt) with multiplicity and recovers the lift counts by enumerating the actual congruences. The [price review](review.py) checks [44,979 prices on 87 distinct clipped tests](review.txt) by direct integration before zeroing the omitted price.

After reproducing [the supporting table](../supportX60V/README.md#verification), use [the external inputs and evaluators](../grouped40V/README.md#verification) from this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
