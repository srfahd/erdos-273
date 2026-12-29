# The common digit of 70 and 210 after the loss of rows

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) and word `0101100`. **In all 35 geometries the residues at 70 and 210 agree modulo 5 and differ modulo 7.**

The [nineteen geometries with two full large regions](../unionPortfolio/README.md) already satisfy the conclusion. Here we prove it for the [sixteen remaining geometries](../loss0100/README.md#geometry), namely `00,01,0S,10,11,1S,330,550` and the four suffixes `B,D,O,T` for each of `331,551`.

## Proof

Assume 70 and 210 differ modulo 5. Use [the same placements, seven orientations and five cases of orientation 111](../unionPortfolio/README.md#proof). These use the location of [150](../loc150allL/README.md) with 30 and of [210](../finish210L/README.md) with 42, as well as [the parity of 100](../odd100L/README.md) and [the two private points of 70](../trace70allL/README.md). Each applies to the whole word.

Use the [row and column deletions](../other210L/README.md#deletions) of each geometry. Out of 81 rows in either large region, let $d$ be the number deleted there. The class at 162 accounts for three deletions when assigned to this region and the class at 486 for one when assigned there. If the rows overlap we may discard an additional row. All surviving rows have full binary width. Keep the actual shapes on the small side and the permitted addresses of the remaining pure labels. In particular 486 remains on the small side in `0S,1S`.

### Physical factors on the surviving rows

Use the [physical factors of the two-digit comparison](../unionR1L/README.md#physical-bounds) on each retained row. The thirds of 126 and 198 can still be normalized by a permutation in region 1. This can change the locations of the missing rows. Only the number of deletions enters the bounds below, and the address comparison leaves the thirds of both labels free.

In a fixed binary band let $v_1\ge v_2\ge v_3$ be the three high factors before deletion, one per ternary third. Each has multiplicity 27. After sorting, the inner 27 rows have factor at most $v_1$. For the outer $54-d$ rows use

$$
\frac{27v_2+(27-d)v_3}{54-d}.
$$

Indeed before averaging, the ordered list after deletion is bounded entry by entry by the original list with its smallest $d$ entries removed. The [outer positions all have ternary rank one](../strong250/README.md#sorting-on-retained-rows). Their compressed charge is constant there, so only their sum enters. For higher ternary ranks the bound $v_1$ applies pointwise. For a pure label take the largest of the three factors if 9 divides its modulus. Otherwise use the mean of the largest $81-d$ entries. Each bound may maximize over the deletions separately.

### The mixed term

In the [union calculation in region 1](../unionR1L/README.md#union-in-region-1) write $U=1-H_5(a)$, $v=\gamma_5/5$, $T=\min(U,2v)$. The compulsory length $a$ at 5 depends on the binary eighth and region alone. Hence the coefficients $U-T$ and $T-v$ at rank zero have identical binary histograms in every retained row. The same holds for the ordinary discount in region 0. Sorting these terms therefore uses the same binary bands throughout. Use the actual retained row counts for the compressed ranks and the test mass. The common event is compulsory on every retained row of region 1. The proof of the positive ranks and the telescoping of prices there is unchanged.

## Verification

The [verifier](check.py) uses 21 local weight files and 57 from the [full regions](../unionPortfolio/README.md). Each evaluation recomputes the comparison for the selected geometry. The [audit](audit.txt) enumerates 1,152 nominal placements of the six geometry labels and checks 1,422 sets of coefficients by sorting the full lists of 81 row weights. The 192 comparisons use 13,399 regional tests with multiplicity. The smallest normalized floors in units of $10^{-15}$ are **574700519** in the [fast](fast.txt) run and **574700522** in the [signed](signed.txt) run, both for `331T` in case `111D`.

For both sets of geometries the [sensitive cases](minima.txt) selected by the minimum signed floor were also [integrated directly](minima.py) using the [independent rank calculation](../unionR1L/direct.py). The resulting floors were **359583443** for `335B` in case `101` and **574700523** for `331T` in case `111D`.

These positive floors contradict the nonpositive comparison required for a cover. The digits of 70 and 210 agree modulo 5. Since their residues also have equal parity, agreement modulo 7 would make the class at 210 a subset of the class at 70. This contradicts the private point at 210 and proves the theorem.

## Reproduction

Use the [external inputs](../choice389/README.md#replay) and [accelerators](../more198Z/README.md#replay). In this directory run with assertions enabled.

~~~sh
python3 -B audit.py | diff -u audit.txt -
python3 -Bu minima.py "$NOTE25" "$UPDATE" | diff -u minima.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
~~~
