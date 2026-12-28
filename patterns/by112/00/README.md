# Excluding geometry 00

**Fahd AfwAllah** · 28 December 2026 · [Attribution and review status](../../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../../trim88/README.md#conditional-theorem) with 88 absent or even. Use the [transformed regions](../../routes389/README.md#proof). **The classes at 162 and 486 cannot both be assigned to region 0**, the progression of 30 modulo 6. This is [geometry `00`](../../rows103/README.md#the-remaining-word). There are 128 nominal assignments of the six defining labels in this geometry, since 108, 96 and 192 each have four possible destinations and 256 has two parities.

The class at 162 removes at most three rows from region 0 and that at 486 removes at most one more. Trim even in case of overlap or absence, leaving 77 rows of width 128 there and 81 of width 128 in region 1 on the period $256\cdot243$. Omit both labels from further charges. This applies the [row construction](../../rows103/README.md) with the [sorting rule for retained rows](../../more210/README.md#changes-when-a-large-region-loses-rows). For example if 270 is required in region 0, the outer mixed band has 45 ordinary and five marked rows. The excess in `1110` uses precisely five marked rows.

## Comparison

Use the [full comparison with the additional discount at 7](../../full331/README.md#an-additional-discount-off-the-common-digit), keeping the full charges of the classes in the comparison. Start with the [fourteen cases](../../more70/README.md#comparison) on each grid. Only `1010Y` and `1110Y` split further. In these two cases 270 is in region 0 and 198 is in region 1. Suffix `L` gives 112 the large parity and `S` the small parity, allowing absence in `S`. The transformed large parity is even. For each of these two options maximize the cost of 112 over its compatible residues modulo 8, since $\gcd(112,24)=8$. The parity is its only added constraint. In particular we use no compulsory singleton length from 112. Every other case allows either parity in a single comparison.

The [replay](replay.txt) covers 1,397 tests in 16 certificates. The [audit](audit.txt) covers 736 sets of coefficients and counts 534 tests using the double event. The margins for `1010Y-L` and `1110Y-L` are respectively 1804627339 and 5312834960 in units of $10^{-15}$. The first is the minimum over all 16 certificates. Every case is therefore contradictory.

Together with [the exclusion of `01`](../01/README.md), this forces 486 to lie in a small region and have a private point whenever 162 lies in region 0 or is absent. Indeed an absent 162 can be assigned to region 0. If 486 were absent we could assign it there too, and if redundant we could delete it before making this assignment. Equivalently, if 486 is absent or in a large region then 162 has a private point and cannot be in region 0.

## Reproduction

Use the [two external inputs](../../choice389/README.md#replay) and run from this directory. The [optional accelerators](../../digit210/README.md#exact-checks) are selected by appending `--fast --paired` to the first command.

~~~sh
python3 -Bu ../check.py "$NOTE25" "$UPDATE" 00
python3 -Bu ../audit.py 00
~~~
