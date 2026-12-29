# A smaller test region rules out both old points of 555T

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Claim

In the [conditional setting](../trim88/README.md#conditional-theorem) the two points in [barrier66/real](../barrier66/real) used for the [exact union obstruction](../lift555T/README.md) fail one necessary inequality each. Keep the 544 individual destinations and the high table of the indicated point. All 16 unlisted groups may be reassigned arbitrarily. Neither the binary and ternary addresses nor the digits at 5, 7 and 11 of the 544 individual labels are fixed by this test.

## Test

Keep the 27 wide rows of region 3 in [geometry 555T](../columns1100/README.md#simultaneous-rows-and-columns). Each has at least 35 of the 256 columns still available after the six deletions. Ignore the narrow rows. For `0100100` also avoid the columns of 576, 768 and 1152, at a cost of at most 4, 1 and 2 per row respectively. Trim to the indicated width in every row. Do not charge the three reserved labels again in this test. Use the same [mixed and high bounds on the selected domain](../rows103/README.md#prices-on-the-selected-domain) as before. In each test order all the active mixed labels first by increasing modulus. The cap entries are in thousandths.

| Word | Width | Caps at 5, 7, 11 | Deficit with original groups | Deficit allowing all groups |
|---|---:|---|---:|---:|
| `0100100` | 28 | 9, 29, 182 | 13.475156 | 2.134946 |
| `0101100` | 35 | 42, 44, 190 | 9.617742 | 2.875677 |

One cell has mass $1/62208$. The entries are lower bounds in cells rounded down to six places. The last column charges every group to region 3, even when it could not be moved there simultaneously with the other groups. Thus with the individual destinations unchanged, the high contribution in the new inequality must increase by at least the last column. A new high table is not ruled out here.

The [check](check.py) evaluates the active prefix sum as fractions, verifies it against signed events and recomputes the deficit by summing individually rounded prices. The [transcript](check.txt) gives the floors in millionths of a cell. For the [external inputs](../choice389/README.md#replay) run here

~~~sh
python3 -B check.py "$NOTE25" "$UPDATE"
~~~
