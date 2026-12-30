# Pair exclusions for the eight placements in a proper first witness set

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the same hypotheses and eight placement conditions](../batch111/README.md#conditional-theorem). In particular we are in `0100100`, `555T`, orientation `111`, with 150 in the region of 30, 210 in the region of 42 and a proper first witness set. Absence counts as failure.

* **330 occurs in one of the two regions.** If the condition at 240 fails, 330 occurs in the region of 42.
* **At least six of the eight conditions hold.** The only pairs of failures left by this test are (240,600), (336,600) and (378,600). In particular at least seven conditions hold when 600 occurs in either region.

## Proof

Use [the seven domains](../batch111/README.md#seven-domains) of the first witness set and the quarter of 88. In each domain 126 is in region 1, 70 and 210 have a common digit at 5 and 420 can take either half of either region. Keep 210 on all of region 1. Omit 150 only on the missing quarter in region 0. No extra physical mark or credit is used.

Test failure at 330, failure at 240 with 330 outside region 1, and all 25 pairs other than the three displayed. For each of these 27 restrictions in each domain choose **one entire list** of tests and multipliers. Use the four [earlier lists per domain](../batch111/cuts.json) and 35 [additional lists](weights.gz) across the seven domains. The [integer cut rule](../batch111/README.md#integer-cuts) bounds the margin from below by the base plus the sum of the separately rounded savings in that list. When testing 378 outside region 1 use the smaller saving for region 0 and the exterior. Do the same at 330 when testing the second restriction. [The resulting 189 bounds](check.txt) are all positive, with minimum 3,022,929,508 in units of $10^{-15}$. Any three failures contain an excluded pair, since every exception contains 600. This proves both claims.

[The direct verification](audit.py) uses the integer cuts only to select a list. It constructs the restricted residue domains directly, checks the retained lengths and orders and maximizes each complete weighted cost anew. It checks 18,310 regional tests counting repetitions. In both [fast](audit-fast.txt) and [signed](audit-signed.txt) arithmetic the least direct floor is 3,022,929,509. This proof of the exclusions requires neither a floating point optimizer nor a GPU.

## Counts for this choice of lists

In the [fourteen-label product](../batch111/README.md#screening-the-product) the new lists reduce the undecided tuples from 13,166,557 to 3,953,585. The 39 previous failure patterns reduce to 11, comprising the empty subset, seven singletons and the three pairs above. These counts apply to the [stored cuts](extra.json) together with the earlier ones. They give no evidence that a surviving tuple lifts to a cover.

## Reproduction

Follow [the input and build instructions](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory. The first command only needs the stored integer data and Python.

~~~sh
python3 -B check.py | diff -u check.txt -
for mode in fast signed
do
    python3 -B check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
    python3 -B audit.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "audit-$mode.txt" -
done
~~~
