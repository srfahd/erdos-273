# The signature (11, 2) forces an odd residue at 108

**Fahd AfwAllah** · 25 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

**Conditional result.** Adopt the setting and external hypotheses of [the parity test at 66 and 96](../parity339/README.md) for configuration 339. In translated coordinates the initial residues at 4, 6, 12, 16, 18 are 1, 1, 3, 2, 5 and those at 10, 22, 28, 30, 40, 42, 60 are even. Assume the residues at 36 and 72 have the signature of $(11,2)$. **A covering with distinct moduli $m=p-1$, $p\ge5$ prime, must contain 108 with odd residue.** The conclusion concerns all 18 pairs of this signature. The remaining placements are open.

## Proof

Use the [previous result](../parity339/README.md) to require even residues at both 66 and 96. Suppose 108 is absent or even, inserting an even class if absent. Insert 88 arbitrarily if absent. After removing the initial five classes and the pair at 36 and 72, the only nonempty odd region is 5.

Use the same [adaptive comparisons](../adaptive339/README.md) and [weighted estimates](../case375/README.md#verifying-a-weighted-test) as for 66 and 96. Give zero price in region 5 to 30, 42, 60, 66, 96 and 108. For 96 apply this convention both in the individual estimate and in the joint optimization. Allowing an unused zero-price option in the latter can only enlarge the upper bound. The pure price correction in the even regions is unchanged. The high charges vary subject to all the same common terms, cell bounds, shape restrictions and assignment inequalities.

For each parity of 88 split on the region of 30. The equal records of regions 0 and 1 permit the choices 0 and 2. At 2 a single weighted comparison suffices. At 0 split on all three even regions for 42. Choices 0 and 2 are excluded directly. For region 1 consider all three even regions for 66. This gives six leaves for each parity of 88. No particular even region is prescribed at 60, 96 or 108.

| Parity of 88 | Leaves | Region tests | With varying caps | Least normalized margin, floor at $10^{15}$ |
|---|---:|---:|---:|---:|
| Even | 6 | 274 | 43 | 6293554396 |
| Odd | 6 | 265 | 45 | 8851386931 |

All margins are positive. This excludes every even choice at 108. An odd class that meets none of the remaining domain would be redundant and could also be replaced by an even class. In particular at the representative $(11,2)$ the odd free set is the class 35 modulo 36. The class at 108 must lie in it and removes exactly one of its three lifts.

## Replay

Prepare NOTE25 as in the [375 calculation](../case375/README.md#replay). In this directory run

~~~sh
python3 -B check.py "$NOTE25" --fast
~~~

The [output](replay.txt) uses the integer accelerator. Omitting the flag selects the slower pure Python low prices. The optional generator uses the [priorities dependencies](../priorities/README.md#replay) and the [parity search](../parity339/search.py). It discards heuristic changes of the cap at 5 when exporting. The checker recomputes all prices by integer arithmetic. A regenerated certificate must be checked separately.

~~~sh
c++ -O3 -std=c++17 -fPIC -shared ../priorities/quick.cpp -o ../priorities/quick.so
python3 -Bu search.py "$NOTE25" /tmp/new-odd108.json.gz
~~~
