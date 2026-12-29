# Exclusion of 553D and 553T for 0101100

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem). **A covering with word `0101100` admits neither geometry `553D` nor geometry `553T`.**

## Proof

Use the [agreement of 70 and 210 at 5](../unionPortfolio/README.md), valid in both geometries. Apply the [orientation and ninth comparisons](../common555D/README.md) followed by the [seven cases at 112 and 88](../finish555D/README.md#the-last-seven-comparisons) directly in each geometry. These arguments use 81 full rows in both large regions and the same restrictions on the mixed labels. The [displayed joint bound](../common555D/README.md#joint-bound) and the [grouping rule](../group420/README.md#grouping-the-targets) therefore hold without change. No conclusion specific to `555D` is assumed.

Use the [simultaneous deletions](../columns1100/README.md#simultaneous-rows-and-columns) in the two small regions. The labels 108 and 162 occupy region 5 and remove nine and three rows there. The change from `555` to `553` places 486 in region 3, costing one of its widest rows. The labels 96 and 192 remove eight and four columns in region 3. In T the label 256 removes one more column in both small regions. In D retain 256 with an address on the large parity when maximizing its price. For $e=0$ in D and $e=1$ in T, the resulting small widths are

| Region | Number of rows | Width per row |
|---|---:|---|
| 3 | 26 | $36-e$ |
| 3 | 27 | $4-e$ |
| 5 | 42 | $48-e$ |

Recompute all shape bounds, remaining pure costs and regional charges on the indicated geometry. In particular a difference in the treatment of 256 can change the sign even when both large shapes are identical.

## Verification

The [verifier](check.py) uses the prefix `a` for the first 18 comparisons and `b` for the final seven. With only the weights for `555D`, [20 of 25 comparisons pass in D and 11 in T](reuse-fast.txt). The [second calculation](reuse-signed.txt) gives the same split. A nonpositive floor is inconclusive.

For D use new weights at `a110,bS,bQ0,bQ2,bQ3`. For T use new weights at `a110,a111A,a111C,aL,bS,bQ0,bQ1,bQ2,bQ3`. One file for `aL` is tested separately in all six locations. Keep the original weights for every other case. The [audit](audit.txt) checks 1,574,000 residue projections and 105,012 physical entries, including the small shapes and the address of 256. There are 6,448 regional tests with multiplicity, including 1,295 grouped prices.

| Geometry | Minimum [fast](fast.txt) | Minimum [signed](signed.txt) | Case |
|---|---:|---:|---|
| `553D` | 2284832201 | 2284832202 | `a111C` |
| `553T` | 1990687574 | 1990687574 | `bQ0` |

All floors are in units of $10^{-15}$. Each of the 50 comparisons contradicts the nonpositive bound required for a cover.

## Reproduction

Use the [external inputs](../choice389/README.md#replay) and [accelerators](../more198Z/README.md#replay). In this directory run with assertions enabled. The last integer sets the number of workers.

~~~sh
python3 -B audit.py | diff -u audit.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" 2 | diff -u "$mode.txt" -
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" 2 --reuse | diff -u "reuse-$mode.txt" -
done
~~~
