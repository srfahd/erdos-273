# The classes at 28 and 112 agree modulo 4 in 0100000

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume the [twelve pairs, frame and estimates](../trim88/README.md#conditional-theorem) and word `0100000`. Use the original coordinates. **The classes at 28 and 112 have the same residue modulo 4.**

By [the comparison at 112 and 196](../both28Z/README.md), both are required with odd residues. Use the [remaining triples](../lifts396Z/README.md) in the order 198, 270, 330 with the [marked-row comparison](../chain270Z/README.md). The suffix of each file gives the location of 270. When this is 1, use the known locations of 198 and 330 in region 0. Otherwise allow either large region for each of 198 and 330. Keep 396 unrestricted throughout.

## A single requirement on five eighths

Suppose instead that the residues of 28 and 112 differ modulo 4. In each large region, on fixing the binary and ternary coordinates, at most one of the two requirements is active. The binary supports occupy respectively four eighths and one eighth of each retained row. Both have the same remaining type, a single digit at 7. The digit can depend on the point. The [pair loss](../rederive339/README.md#pair-loss) depends only on the lengths of its individual restrictions. We can therefore use a single requirement on the union of the two supports, with exactly the same physical mixed bound. The compulsory lengths at 5 are unchanged.

Apply the [initial interval comparison](../rederive339/README.md#compression-and-one-hand-calculation) to this requirement like any other. Its binary length relative to a large region is $5/8$ and its ternary coordinate is unrestricted. In compressed order, the union occupies the first five eighths. The binary rank-one strip consists of the last four eighths. The list there now has two parts, the first eighth of the strip with the requirement and the last three without it.

Only mixed prices change. In particular use the original high bounds, pure prices and unlisted charges from the marked-row comparison. No assertion about a physical covering with a modified modulus is needed.

## A further prefix of the discount at 5

Use the [same physical discounts in each quarter](../chain270Z/README.md#counting-the-rows-of-270) and repeat each entry twice to obtain a list in eighths. For the unmarked list and the mean list separately take $P_k$ to be the minimum over orientations of the sum of the first $k$ entries after sorting, for $k=1,2,4,5,8$. The first four eighths keep their previous coefficients. Use the following two discounts in the rank-one strip, in order.

$$
P_5-P_4,\qquad (P_8-P_5)/3.
$$

As in the marked-row calculation, let $I,M$ denote the corresponding quantities for the unmarked and mean lists. Take $I$ on ternary ranks at least two and $(nM-27I)/(n-27)$ on ternary rank one, with $n$ the number of retained rows. For the two new coefficients only, round down to a multiple of $1/(1000-d)$ and cap above at $(800-d)/(1000-d)$, where $d/1000$ is the cap at 5. The [audit](audit.py) checks nonnegativity and the integrated prefix inequalities for both orientations of each half, both regions and destinations, every possible row count and every cap.

Indeed the rank-zero term of the mixed comparison remains increasing and supermodular in the two ordered coordinates. Refine the binary axis to distinguish the two parts of rank one. The only new upper rectangle in the prefix comparison ends at the fifth eighth. Its two possible ternary endpoints are handled by the bounds for the inner 27 rows and the full set of rows. All shorter ternary prefixes have the unmarked discount. The first binary eighth has constant discount, so its prefixes are covered as well. This justifies the saving before telescoping over mixed labels.

## Price calculation

Move 112 to the end of the price order and set its charge to zero in large regions. Give 28 the role of the single requirement above. Run two kernels in the same order.

* With weight $1/4$ use binary valuation one for 28 and the first discount on the outer strip.
* With weight $3/4$ use binary valuation two for 28 and the second discount there.

On the first four eighths the two calculations are identical. In the rank-one strip every other label except the unused 112 has constant activation at fixed ternary rank. The weighted average therefore gives the required increments, with upward rounding in [the verifier](check.py). These increments bound any actual sublist containing the single requirement, by the usual supermodular telescope. The small regions use their original prices.

## Verification

The 52 certificates use 3,178 regional tests and cover all 2,974 nominal assignments remaining before this comparison. The [first replay](replay.txt) subtracts lower bounds on rank-zero increments, and the [second](confirm.txt) combines signed events before rounding. The minimum normalized margins rounded down at scale $10^{15}$ are respectively 242766774722 and 242766774725 in `555T-0`, contradicting the nonpositive comparison required for a cover. The [audit](audit.txt) also checks the binary supports of all 392 opposite-half pairs of odd residues.

Use the [same inputs and accelerators](../chain270Z/README.md#verification). Omitting the last option of the second command gives the slower Python calculation.

~~~sh
python3 -Bu check.py "$NOTE25" "$UPDATE" 2 --fast
python3 -Bu check.py "$NOTE25" "$UPDATE" 2 --signed
python3 -B audit.py
~~~
