# Opposite destinations for 108 and 162 with 96 beside 108

**Fahd AfwAllah** · 28 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with 88 absent or even. Use the [transformed regions](../routes389/README.md#proof). Let $x$ be 3 or 5 and $y=8-x$. **If 108 is in $x$ and 162 is in $y$, then 96 lies in $y$ and has a private point.**

The [small-region comparison](../small96/README.md) already forces a private point of 96 in a small region. We now exclude all placements with 96 in $x$, including unrestricted destinations of 486, 192 and 256. This excludes $2\cdot4\cdot4\cdot2=64$ more nominal assignments. If 162 is missing it may be assigned nominally to $y$.

## Removing rows and columns

Use the [geometry of the frame](../loss0100/README.md#geometry) on the grid modulo $256\cdot243$. Remove the nine widest rows in $x$, the three widest rows in $y$ and eight columns from every remaining row in $x$. To see why these sizes suffice, 108 can meet only nine ternary rows in its region and 162 only three. After removing the rows actually met, discard additional rows to achieve the required count. The sorted remaining widths dominate those obtained by removing the widest rows. The class of 96 can occupy at most $256/\gcd(96,256)=8$ columns in any row. Trim further as necessary. This constructs a subset avoiding all three classes. The [calculation](../columns1100/confirm.py) removes their prices too.

| Destinations of 108 and 162 | Widths in region 3 | Widths in region 5 |
|---|---|---|
| 3 and 5 | 18 rows of 40 and 27 of 8 | 51 rows of 48 |
| 5 and 3 | 24 rows of 48 and 27 of 16 | 45 rows of 40 |

In twelve of the [fourteen orientations](../more70/README.md#comparison) use suffix `XE`. Keep 486 unrestricted in the price list. In `1010Y` and `1110Y` distinguish the following cases.

* Suffix `0E` or `1E` removes the row of 486 in the indicated large region and omits its price. There are 80 full rows in that region and 81 in the other.
* Suffix `ES` uses exactly the widths of `XE` with 486 restricted to the small regions. The [price maximum](../join210/check.py) reads the original suffix `S` even though the geometry is shared.

Use the [bounds after row deletions](../more210/README.md#changes-when-a-large-region-loses-rows), the [additional discount](../full331/README.md#an-additional-discount-off-the-common-digit) and all charges of 70. There is no restriction on 112. The [verifier](verify.py) checks the partition, the deleted labels, all widths, the [integer comparisons](../digit210/README.md#exact-checks) and the large-region coefficient audit. The minima are normalized, multiplied by $10^{15}$ and rounded down.

| Pair | Certificates | Tests | Double events | Sets of widths | Minimum | Case |
|---|---:|---:|---:|---:|---:|---|
| [35](35/replay.txt) | 18 | 1,534 | 598 | 793 | 18,125,579,110 | `35XE-1111` |
| [53](53/replay.txt) | 18 | 1,706 | 610 | 822 | 1,885,920,809 | `53ES-1010Y` |

## Reproduction

Use the [two external inputs](../choice389/README.md#replay) and run in this directory. The optional switches `--fast --paired` select the integer accelerators.

~~~sh
for pair in 35 53
do
  python3 -Bu verify.py "$NOTE25" "$UPDATE" "$pair"
done
~~~
