# Two private halves for each of 70 and 210

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem), word `0101100` and [geometry `555T`](../loss0100/README.md#geometry). Write $R_0,R_1$ for the progressions of 30 and 42 modulo 6 respectively. **Both 70 and 210 have private points in both odd residues modulo 4 within $R_1$.** In particular their [common digit at 5](../unionR1L/README.md), denoted by $G$, differs from that of 60. Each differs from both 28 and 42 modulo 7. The class at 420 must occur and have a private point.

## Proof

Assume that one of these two classes has no private point on a given binary half of region 1. Its trace there can be deleted without losing coverage. In the [coordinates and placements of the digit comparison](../unionR1L/README.md#locations) use all eight binary orientations $s,h,p$ and both values $i$ for the missing half $q\equiv i\bmod 2$. Use **no** additional restrictions at 250, 126 or 198. Thus for the physical lengths take the expressions there with all suffix indicators zero.

Use the ordinary mixed comparison with both labels present, except on tests contained wholly in the specified half of region 1. There set the price of the deleted label to zero. This uses the [sublist bound](../rederive339/README.md#compression-and-one-hand-calculation). The telescope of the full order bounds each increment after deleting a label by increasing differences. In tests straddling both halves, restoring the old condition for the purpose of the mixed upper bound can only increase the cost.

For the high and pure bounds use the [common digit argument](../more198Z/README.md#the-common-digit-at-five). At most $2+z$ digits other than $G$ remain available in region $z$. In region 0 use 10 and 30, which differ from $G$ by [the private points of 70](../trace70allL/README.md). In region 1 use only 10. The extra count at 7 on $G$ is one in region 0 and on the specified half of region 1. It is two on the other half of region 1. Thus even when a test straddles the two halves, we require no deletion in the high or pure bounds from the omitted part of a class. Use no intersection credit from mixed prices. All other terms are unchanged.

The [first replay](check.py) takes the missing label to be 70. To obtain exactly the same bound if it is 210, exchange the positions of 70 and 210 in every order in region 1 only. Both classes are present there on the full binary and ternary coordinates before the deletion. Their low-prime conditions are the same type. Each has a single possible address modulo the gcd of its modulus with 144, which is 2 for 70 and 6 for 210. Thus the sum of their charges in region 1 is unchanged by the exchange, with no change in region 0. No new choice of physical residue is needed. The [second replay](swap.py) actually performs the exchange and verifies equality label by label on all 274 region 1 tests. Of these, 140 omit a price.

For each choice of missing label the 16 files give 1,545 regional tests. Both the [fast](fast.txt) and [signed](signed.txt) calculations give positive floors. Their minima in units of $10^{-15}$ are 3869336875 and 3869336876 respectively. These contradictions prove the theorem about private points.

Agreement at 5 with 60, or at 7 with 28, would cover one of the two halves. Agreement at 7 with 42 would cover the whole trace in region 1. If 420 were missing, insert it on either half of 210 to contradict the result just proved. A redundant 420 could first be deleted, preserving the frame, word and geometry. This proves the remaining assertions.

## An exchange at 42

Suppose all private points of 42 have the same digit $g$ modulo 5. Move 42 onto the projection of 210 modulo 42 and move 210 onto the old 42 intersected with $g$. Their old classes were disjoint. Thus this exchange gives a cover preserving the frame, geometry and word. Applying the common digit result to the new cover gives $g=G$. The private points of the new 210 are exactly the old private points of 42. Indeed its new class lies in the old 42, disjoint from both the old 210 and the new 42. Consequently the old private points of 42 meet both halves, and 42 and 28 differ modulo 7. In particular **if 42 agrees with 28 modulo 7, its private points occupy at least two residues modulo 5**.

## Reproduction

Use the [external inputs](../choice389/README.md#replay) and [accelerators](../more198Z/README.md#replay), then run here.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -Bu swap.py "$NOTE25" "$UPDATE" --fast | diff -u swap.txt -
python3 -Bu swap.py "$NOTE25" "$UPDATE" --signed | diff -u swap-signed.txt -
~~~
