# A parity split at 112 and the location of 96

**Fahd AfwAllah** · 28 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume the [twelve pairs, frame and external estimates](../trim88/README.md#conditional-theorem). Suppose 88 is absent or has an even residue. Use the [transformed regions](../routes389/README.md#proof). The small regions are 3 and 5, and the large regions 0 and 1 are the images of the progressions of 30 and 42 modulo 6 respectively.

**If 108 and 162 lie in the same small region $x$, then 96 lies in the opposite small region $t=8-x$ and has a private point.** This applies regardless of the location of 486. A missing 108 or 162 may be assigned nominally to either small region. In particular 108 and 162 cannot both be absent, since choosing $x=3$ and then $x=5$ would force two different locations for 96.

The [previous comparison](../full331/README.md) excludes `331B`, `335B`, `551B` and `553B`. Here we exclude **all of `333B` and `555B`**. We also exclude the parts of **`330` and `550` with 96 outside $t$**. In these last two geometries the calculation does not exclude 96 in $t$.

Indeed assign 108 and 162 to $x$ and suppose 96 lies outside $t$ or is absent. If 486 lies in region 1 or $t$, use the previous comparison. If it lies in $x$, use `333B` or `555B`. If it lies in region 0, use the additional restriction on 96 in `330` or `550`. This exhausts the four destinations of 486. A missing class can be assigned a nominal destination since one may always discard additional rows or pay an additional nonnegative price. Removing a redundant 96 would give the excluded case. These eight comparisons together exclude $2\cdot4\cdot3\cdot4\cdot2=192$ tuples of the six defining labels.

The same parity split also excludes [geometry `00`](00/README.md) and [geometry `01`](01/README.md) by separate certificates. In particular, if 162 is in region 0 or absent, then 486 has a private point and is in a small region.

## Exchanges

* Suppose 108 and 162 lie in the same small region $x$. **If 192 is absent or outside $t$, private points of 96 occupy both lifts modulo 192.** Otherwise use 192 on the sole occupied lift and put 96 over the old 192, omitting 96 if 192 was absent. The old 192 was disjoint from 96 because their regions differed. The nonprivate points of 96 remain covered, so this gives a cover contradicting the theorem.
* Suppose 108 lies in the small region $x$ and 96 is absent or lies outside $t$. Then 162 cannot lie in $x$ and must have a private point, since otherwise it could be deleted and assigned to $x$. **If 486 lies in $x$ or is absent, the private points of 162 occupy at least two lifts modulo 486.** Otherwise put 486 on their single lift and put 162 over the old 486, omitting 162 if 486 was absent. This works since $162\mid486$ and the old classes were disjoint. The result again contradicts the theorem. The same argument applies with 108 absent by assigning it to $x$ throughout.

## Calculation

Apply the [full comparison with the additional discount at 7](../full331/README.md#an-additional-discount-off-the-common-digit). Keep the [fourteen cases](../more70/README.md#comparison) on each grid, splitting `1010Y` and `1110Y` by the parity of 112. Suffix `L` places 112 on the transformed large parity and `S` on the small parity, allowing absence in `S`. These are respectively odd and even residues in the original coordinates.

The price of 112 is maximized over compatible residues modulo $\gcd(112,24)=8$ after weighting. The split restricts this maximum to the indicated parity. No compulsory singleton length from 112 is used. All charges of 70 in region 0 are retained. The [verifier](check.py) requires exactly one unrestricted file or both parity files for every case.

In `330` and `550` the [conditional verifier](conditional.py) also checks that 96 is retained in the price list. The [price calculation](../join210/check.py) rejects its residues in $t$ only when the explicit restriction is in force. Thus 96 still pays its maximum over regions 0, 1 and $x$. The domain has 80 full rows in region 0 and 81 in region 1. In `333B` and `555B` both large regions are full and the same restriction on 96 is part of the definition of the geometry.

All margins are positive after normalization by total weight, scaling by $10^{15}$ and rounding down. Each line uses 16 certificates.

| Scope | Tests | Double-event tests | Sets of widths | Minimum | Case |
|---|---:|---:|---:|---:|---|
| [333B](333B/replay.txt) | 1,460 | 546 | [765](333B/audit.txt) | 3,529,259,980 | `1110Y-L` |
| [555B](555B/replay.txt) | 1,276 | 504 | [701](555B/audit.txt) | 3,096,480,571 | `1102` |
| [330 with 96 outside region 5](outside96/330/replay.txt) | 1,371 | 502 | [697](outside96/330/audit.txt) | 109,363,010,095 | `1110Y-L` |
| [550 with 96 outside region 3](outside96/550/replay.txt) | 1,148 | 450 | [622](outside96/550/audit.txt) | 78,747,278,702 | `1102` |

## Reproduction

Use the [two external paths](../choice389/README.md#replay) and run in this directory. The two commands using external inputs accept `--fast --paired` at the end for the [optional integer accelerators](../digit210/README.md#exact-checks).

~~~sh
for grid in 333B 555B 00 01
do
  python3 -Bu check.py "$NOTE25" "$UPDATE" "$grid"
  python3 -Bu audit.py "$grid"
done
for grid in 330 550
do
  python3 -Bu conditional.py "$NOTE25" "$UPDATE" "$grid"
  python3 -Bu conditional.py "$grid" --audit
done
~~~
