# Joint positions of 180 and 240 in eighths

**Fahd AfwAllah** · 28 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Scope

Consider the full large regions of `333T` or `555T` with the hypotheses of the [twelve-pair comparison](../trim88/README.md#conditional-theorem). Take [placement F](../regions1000/README.md#scope), with 270 present in $R_0$ and orientation `111` in the [quarter notation](README.md#exhaustion). We compare the physical overlaps at 5 for `0101103` and `0100103`. Only the latter word has 60 in $R_0$. These calculations are auxiliary to the [exclusion of the former](README.md). Nothing here establishes that the latter word can occur.

Within each large region use the transformed coordinates $q=\lfloor x/2\rfloor\bmod8$ and $j=\lfloor x/3\rfloor\bmod9$. Normalize the row of 270 to zero. There are 72 cells in each region. Count a unit of length as $1/125$ of the 5-axis in one cell. The support of each label before testing its 5-coordinate is as follows.

| Label | Support | Units per cell |
|---|---|---:|
| 10 | Both regions | 25 |
| 30 | Region 0 | 25 |
| 60 | Odd $q$ in its region | 25 |
| 40 | $q=1,5$ in both regions | 25 |
| 270 | $j=0$ in region 0 | 25 |
| 180 | One half of $q$ and one third of $j$ in its region | 25 |
| 240 | One eighth of $q$ in its region | 25 |
| 100 | Odd $q$ in both regions | 5 |
| 150 | Region 0 | 5 |
| 250 | Both regions | 1 |

A label at 180 or 240 outside these two regions, including an absent label, has empty support in the table. Including this option gives $13\cdot17=221$ pairs of supports. The Chinese remainder theorem allows each choice of the first digit at 5 independently of the physical support.

## Minimum overlap

The overlap is the sum of lengths minus the length of the union, with multiplicities. At fixed first digits the seven labels of length 25 use whole first-digit cylinders. The three finer labels can choose different second digits even if their first digits agree. In minimizing overlap they therefore need only avoid the occupied cylinders. For each of the three separately, take the least intersection of its support with the five occupied sets and multiply by its length.

The [enumeration](octaves.py) normalizes 10 and 30 to digits 0 and 1 and allows 60 to use the latter digit only when in the other region. The [private point conditions](README.md#private-residues) justify this. The [independent calculation](check_octaves.py) instead enumerates all 855 partitions of the seven larger labels into at most five groups, allowing even the coincidences excluded by necessity. It works directly modulo 432 and gives the same [442 minima](octaves.txt). For `0101103` the joint minimum exceeds the sum of the separate cell excesses in 51 of 221 placements. For `0100103` it exceeds that sum in every placement.

In `0100103` even without a contribution from 180 or 240 the separate excess is 22 units, whereas the least overlap is **50 units**. Indeed 10, 30, 60, 40 and 270 meet in cells $(1,0)$ and $(5,0)$ in region 0. A repeated digit among them wastes at least 25 units in each. If their digits are distinct then the fine labels 100, 150 and 250 meet their respective occupied digit in at least 4, 8 and 8 cells, contributing at least $20+40+8=68$ units. The bound of 50 is attained for the table by giving 270 the digit of 40, using three other digits for 10, 30 and 60, and putting the three fine labels on the unused digit with distinct second digits. This asserts optimality only for the overlap calculation.

## How much can enter a certificate

Here is a saving that preserves the [rank-zero discount](../loss0100/README.md#a-sharper-comparison). At each physical cell let $A$ be the sum of the mandatory singleton lengths in ordinary units, $O$ their overlap, $a$ the sum of all singleton lengths at 5 and $d=\delta_5\le 4/5$. Write $\gamma=1/(1-d)$. Set

```math
u=\min\bigl(O,(A-4/5)_+\bigr).
```

When $A>4/5$ the full forbidden union has length at most $a-O$. Take surviving mass $\gamma(1-a+u)_+$, which is feasible and at most $\gamma/5$. Its loss is at most $\gamma(a-d)-\gamma u$. No target suppression is required because $a>d$. Thus the survival bound used for the high and mixed terms still holds. Elsewhere $u=0$ and use the original argument. Subtract the fixed physical integral of $\gamma u$ from the usual cost before compression. The remaining supermodular functional is unchanged. This **replaces** the [earlier excess correction](../rows180/README.md#the-physical-lengths).

Take `0100103` and just the eight mandatory labels in the table other than 180 and 240. If the five larger labels have a repeated digit, the two common cells allow 25 units each, since their length is 136 and the threshold is 100. If all five digits differ, each fine label using the digit of 40 loses its length on $q=1,5$ for all nine rows. Any other fine label loses its length on all four odd eighths of row zero. In each of these cells at least four larger labels and all three fine labels occur, giving at least 11 units of room above the threshold. This suffices simultaneously for all the indicated contributions.

Consequently the sum of $125u$ over $R_0$ or over its half containing 40 is at least **44**. For the quarter containing 40 the guaranteed sum is only 22. In the full region or the half, with the original absolute measure on the integers, the improvement over the 22-unit excess correction is at least $22\gamma/(6\cdot72\cdot125)$. The [check of 3,125 digit assignments](check_octaves.txt) realizes the lower bounds for the truncated saving. These bounds require the full row grid. An application after row deletions must account for missing cells.

Run `python3 -B octaves.py` and `python3 -B check_octaves.py` in this directory.

## A limit to whole-region tests even after this saving

Take `0100103` on `555T` with the [whole-region price rules](../barrier66/README.md#what-the-comparison-can-prove). In particular $H_5$ uses 10, 30, 40, 60, 100, 150 and 250. The other mixed labels still have their ordinary prices. Use one destination per label, with 100 and 250 large, 150, 180, 240 and 270 in region 0, and 126 and 198 in region 1. Put 40, 60 and 100 in the same binary half.

**These comparisons admit an integral destination for every label even if the demand in region 0 is increased by $\gamma_5/1080$.** This amount corresponds to 50 units in the above calculation. It is an intentionally stronger test than the uniform 44-unit correction. It is not asserted to be a valid extra demand for every placement. The result holds simultaneously for every mixed order and every real choice of the caps in $0\le\delta_p\le1-1/p$ for $p=5,7,11$.

The [point](point.json) satisfies the location restrictions on [126](../force126/README.md), [100](../force100/README.md), [150](../close150/README.md), [210](../close210/README.md) and [250](../strong250/README.md). Its destinations also permit the 50-unit pattern in the overlap table. In that pattern put 180 in the opposite half from 40, in a third missing the row of 270, using the common digit of 40 and 270. Put 240 in an eighth of that opposite half with the digit of 60. These two additions cause no new overlap. The table concerns just the indicated labels.

For the proof use the [all-real argument](../barrier66/README.md#a-finite-proof-for-the-continuum). At each region the active mixed prefix minimizes the charge for this integral assignment by increasing differences. After multiplying the surplus by the product of the three positive cap denominators, the extra term in region 0 is exactly

```math
-\frac{(1-\delta_7)(1-\delta_{11})}{1080}.
```

It is independent of the first cap and bilinear in the remaining two. Thus the original interpolation and rectangle bounds apply with just that change to the constant part of the prefix comparison. The [first verification](../barrier66/continuous.py) uses polynomial coefficients and the [second](../barrier66/audit.py) evaluates cuts directly at rectangle corners. They share the input validation and high estimates. Each checks [93 sections and 335 terminal rectangles](barrier.txt) and proves a surplus greater than $10^{-10}$ throughout. The assignment therefore rules out a contradiction from this whole-region system alone. It gives no covering system. The argument does not test binary subregions, additional discounts from 126 or 270, or a more detailed dependence on ternary positions.

From this directory use the [external inputs](../choice389/README.md#replay). Only the first command is needed to verify the point. The optional [numerical search](../barrier66/propose.py) uses the [solver dependencies](../priorities/README.md#replay).

~~~sh
python3 -B barrier.py "$NOTE25" "$UPDATE"
python3 -Bu ../barrier66/propose.py "$NOTE25" "$UPDATE" "$(mktemp -d)" 0100103 --overlap
~~~
