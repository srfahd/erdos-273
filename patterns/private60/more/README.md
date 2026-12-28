# Private points of 60 and 30 on the remaining geometries

**Fahd AfwAllah** · 28 December 2026 · [Attribution and review status](../../../README.md#attribution-and-review-status)

## Conditional theorem

Assume the [twelve pairs, frame and external estimates](../../trim88/README.md#conditional-theorem). Suppose 88 is absent or has an even residue. The [private point conclusion for 60](../README.md) and [the one for 30](../../private30/README.md) extend to all 35 geometries. **The class of 60 has a private point in each of its three subclasses modulo 180. The class of 30 has a private point in each of its nine subclasses modulo 270.**

The two comparisons here concern the other 33 geometries from [the digit calculation](../../more210/README.md). Use its domain, placement constraints and binary normalization. Both 70 and 210 have a private point in the progression of 42 and they share their digit at 5. The class at 70 also has a private point in the progression of 30. Thus its digit differs from those of 10 and 30.

## Eight cases per geometry

As before use $s,h,p$ for the quarter of 40 relative to 28 and the halves of 60 and 100. In both calculations the fourth digit of each filename is 2. Leave the destinations of 198 and 270 unrestricted, including absence. Every test uses the same physical placements within a file. There is no compulsory length from 270 in either region and no excess correction, even in `1112`. The [verifier](../check.py) requires exactly the $33\cdot8=264$ files in each comparison.

## The support of the shortened class

First assume a third of the class of 60 contains no private point. In a separate comparison assume a ninth of the class of 30 contains none. Denote the class in question by $m$. In either case we may remove that part of its support without affecting coverage. In the first comparison the remaining support uses 54 of 81 ternary rows in region 0 on the appropriate binary half. In the second it uses 72 of 81 rows throughout that region. Write $r$ for 54 or 72 respectively.

As in [the retained row calculation](../../more210/README.md#changes-when-a-large-region-loses-rows), the domain of region 0 uses $77\le n\le81$ of the original rows. Every remaining row has full binary width before the test. The actual number of active rows of $m$ on its binary support lies between $n-(81-r)$ and $r$. These inequalities are valid for every relative placement of the omitted part and the deleted rows.

* **Mixed prices.** For the increment of $m$ use the upper bound $r$. The binary part is automatic for 30. For 60 restore this price only in tests meeting its half. The initial interval in the ternary direction has $r$ rows, including all 27 inner rows and exactly $r-27$ rows of rank one. This is the histogram of the first $r$ full-width rows of the domain. The rank-zero term being discounted at 5 uses only labels prime to 5, so its increment at $m$ is zero. Earlier increments are unchanged and later increments are bounded above by those with $m$ available on all $n$ rows, by [increasing differences](../../rederive339/README.md#compression-and-one-hand-calculation).
* **Mixed discounts.** For compulsory lengths use the lower bound $n-(81-r)$. At most 27 rows lack the extra length of $1/5$ on the eligible binary cells, so the entire outer strip of $n-27$ rows can use the larger sorted discount. Use the smaller discount throughout the inner 27 rows. When $m=30$ this omits some available saving. As in [the sorting argument](../../loss0100/README.md#sorting-the-discount), compress the rank-zero correction separately. The part prime to 5 ignores the support of $m$.
* **High and pure prices.** Form the physical coefficients before sorting. On the digit of 70 in region 0 count its additional target at 7. Off that digit, 10 and 30 exclude two more digits at 5 wherever 30 is active. Thus use at most two available digits there, increasing to three on the omitted ninth when $m=30$. For the high and pure bounds sort all 81 values with multiplicity and discard the smallest $81-n$. For the mixed discounts use the reverse order. The [audit](../audit.py) checks all choices of the missing third or ninth, the resulting strip and pure bounds in region 0, and the rank counts for the shortened price.

Use the unchanged double event and high and pure coefficients in region 1, charging 70 in both large regions. The positive margins contradict the respective assumptions. The consequences for 180 and 270 in the two original comparisons apply to all 35 geometries. In particular both must have private points. If either were absent or redundant, putting it on one of the specified subclasses of 60 or 30 would remove every private point there without moving any label that determines the geometry.

## Results

The [replay for 60](replay.txt) uses 16,833 tests in 264 certificates. After restoring the shortened price, the minimum normalized margin is 543612712732 in units of $10^{-15}$ in `550-1112`. The [audit](audit.txt) covers 3,232 distinct sets of coefficients in region 0. See the [companion calculation for 30](../../private30/more/README.md) for its figures.

## Exclusions with the full class of 60

The fourth column of the [replay](replay.txt) restores the ordinary charge on **all** $n$ rows. The weaker compulsory lengths and coefficients used for the shortened class remain valid with the full class. Indeed all the same compulsory contributions are available, and we may use the weaker exclusion of digits or ignore an additional contribution to a singleton length. The mixed calculation charges the full event. Thus a positive fourth column rules out the corresponding case without any hypothesis on the distribution of private points.

| Geometry | Orientation $shp$ | Lower bound with full 60 |
|---|---|---:|
| `331B` | `000` | 16444643291 |
| `331B` | `001` | 33680121822 |
| `331B` | `011` | 26409856609 |
| `335B` | `001` | 3958358154 |
| `335B` | `011` | 4580187654 |

These are all positive entries of that column. Both geometries put 108 and 162 in small region 3 and keep 96 out of small region 5. The destination of 486 is 1 in `331B` and 5 in `335B`. Each geometry represents 24 of the 2,048 nominal tuples, with three possible destinations of 96, four of 192 and two parities of 256. In both geometries, when the halves of 40 and 28 agree, the half of 100 must agree with them as well. In `331B` the half of 60 must then be the other half. These five exclusions cover 120 combinations of a nominal tuple with a normalized orientation, with no restriction on 198 or 270.

## Reproduction

Use [the external inputs](../../choice389/README.md#replay) and run from this directory. The [optional accelerators](../../digit210/README.md#exact-checks) are selected by appending `--fast --paired` to the first command.

~~~sh
python3 -Bu ../check.py "$NOTE25" "$UPDATE" 2 --more
python3 -Bu ../audit.py --more
~~~
