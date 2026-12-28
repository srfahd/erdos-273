# All three lifts of 60 modulo 180

**Fahd AfwAllah** · 28 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with 88 absent or even, in geometry `333T` or `555T`. Use the progressions $R_0,R_1$ of 30 and 42 modulo 6 respectively. By the [previous placements](../thirds0103/status.md), 60 lies in $R_0$.

**The private points of 60 meet all three lifts of its class modulo 180. Consequently 180 is present with a private point.**

The comparison also works for [eight ninths of 30](../private30/README.md). We give the common argument here.

## Restricting one class

For $m=60$ take $d=3$. For $m=30$ take $d=9$. Suppose one of the $d$ lifts of the class of $m$ modulo $md$ contains no private point of that class. Remove the lift from the class at $m$. Every integer is still covered since all points lost were already covered by other labels.

Use the [fourteen cases](../join210/README.md#omission-in-one-region) and [physical lengths](../digit210/README.md#the-physical-lengths). The class at $m$ now has the original binary support and the same digit at 5. Its ternary support within $R_0$ is an arbitrary choice of $d-1$ of the $d$ parts. In the 81 rows it has length

```math
 r=81(1-1/d).
```

Keep the [improvement at 7](../private40/README.md#an-improvement-at-7) in region 0. For the deletion from 30, on precisely the removed ninth only 10 is used to exclude a digit outside $G$. On those cells replace $2\gamma_5/5$ in that improvement by $3\gamma_5/5$. The two digits of 10 and 30 are still excluded wherever 30 is retained. The comparison uses the [facts about the original cover](../more210/README.md) before the deletion. It invokes no theorem about the positions of classes in the modified family.

### Compulsory lengths and sorting

In region 0 remove $1/5$ from the sum at 5 on the deleted part of the support. Forego all improvements from the position of 270 there, including the excess correction. Keep its ordinary charge in the mixed list and respect any specified destination. The other regions are unchanged. Neither 126 nor any other compulsory term left in region 0 distinguishes the ternary parts. For high and pure bounds sort the binary coefficients within each ninth and then use the [usual ternary ranks](../digit210/README.md#using-the-digits-in-the-high-and-pure-bounds). Thus precisely $9/d$ of the nine rows of coefficients omit the term of $m$ on its binary support.

For the mixed discount let $L$ be the sorted binary band without $m$ and $U$ the band with it. Then $L\le U$ entrywise. Give the 27 inner rows the lower band $L$ throughout. This is conservative even when the deleted ninth occupies only nine rows. All 54 rows of ternary rank one in the sorted discount use $U$, since at most 27 rows lack the extra term. The [audit](audit.py) checks this for each possible omitted part and recomputes the high and pure coefficients directly from the lengths.

### The mixed charge of the shortened class

Use the [compression of the mixed loss](../loss0100/README.md#sorting-the-discount). At each test the retained class is a single indicator in the bare mixed loss. Its ternary subset need not be a congruence class. The initial interval bound uses just the size of that subset by increasing differences. The complementary discount can be sorted independently of the indicator. In particular there is no assumption that the largest physical discount occurs on the rows where the class is active after compression.

After compression the class is active on the innermost $r$ rows of its binary support. Every other marginal is bounded by the ordinary one on 81 rows with the revised discount. This follows by enlarging the preceding indicator of $m$ for later labels in the order. The subtracted loss for the list prime to 5 ignores $m$, so the marginal of $m$ itself is just its ordinary increment restricted to those $r$ rows. The preceding labels have unchanged activity there. Recompute that increment with the same caps and order on the first $r$ rows. Relative to the full price this leaves ranks at least two unchanged and keeps $(r-27)/54$ of the rank-one multiplicity. The fractions are $1/2$ for 60 and $5/6$ for 30.

The [verifier](check.py) uses a provisional floor omitting this price in region 0. Add it back for every test there meeting the prescribed binary support. This means the entire region or a test within the half of 60 for $m=60$, and every region 0 test for $m=30$. The final lower bound is the provisional floor less the [rounded-up charge](../private40/README.md#restricting-40-to-one-octant). This procedure is valid since the placement in the binary coordinate and the region of the shortened label are fixed.

## Consequences and limits

The columns of each transcript give the case, provisional floor, lower bound after restoration on $r$ rows and diagnostic lower bound after full restoration, all in units of $10^{-15}$. The first two geometries give the following bounds for $m=60$.

| Geometry | Tests | Minimum with two thirds | Case |
|---|---:|---:|---|
| [333T](333T/replay.txt) | 1,304 | 618,784,020,820 | `1110Y` |
| [555T](555T/replay.txt) | 1,222 | 658,683,708,339 | `1110Y` |

All lower bounds for the restricted class are positive. Therefore every lift of 60 contains a private point. If 180 were absent, inserting it on any lift would destroy all such private points in that lift, preserving the frame, 88 and all geometry choices. This is possible since 181 is prime. Removing a redundant class at 180 gives the same contradiction. In particular the residue at 180 differs from that at 60 modulo 60.

For the diagnostic retain the weaker physical estimates and restore the price of $m$ on all 81 rows. Its true normalized margin in the stated units is strictly less than the last column plus two by the two rounding errors. All these upper bounds are negative. The same orders, weights and weakened estimates do not exclude an unrestricted 60.

## Reproduction

Use the [two external paths](../choice389/README.md#replay) and run in this directory. The [optional accelerators](../digit210/README.md#exact-checks) allow `--fast --paired` on the first two commands.

~~~sh
python3 -Bu check.py "$NOTE25" "$UPDATE" 2
python3 -Bu check.py "$NOTE25" "$UPDATE" 2 --555T
python3 -Bu audit.py
~~~

The [audit output](audit.txt) covers all 411 tests in region 0, with 381 distinct inputs.

The [remaining geometries](more/README.md) extend the private-point assertion and its consequences to all 35 grids.
