# Locating 100, 126, 150 and 250 in 0101103

**Fahd AfwAllah** · 28 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional statement

Assume the [twelve pairs, frame and external estimates](../trim88/README.md#conditional-theorem). In the [word](../trim88/README.md#sixteen-exclusions) `0101103` the classes at 30 and 42 lie in different odd progressions modulo 6, called $R_0$ and $R_1$ respectively. Both 60 and 66 lie in $R_1$. The residue at 22 is odd, and 88 is absent or has an even residue.

**The classes at 100 and 250 must have odd residues, 150 must lie in $R_0$ and 126 in $R_1$.** Each must have a private point. The [next stage](../rows1103/README.md) locates 198 and 270.

## Regional comparisons

Use the [35 geometries](../loss0100/README.md#geometry) on the six decisions at 108, 162, 486, 96, 192 and 256. In transformed coordinates charge 10, 22, 28, 40 and 70 in both large regions. Charge 30 in region 0, and 42, 60 and 66 in region 1. Charge 88 on the small parity. This last charge is allowed even if 88 is absent. The bounds on the mandatory lengths at 5 are exactly those of the [whole-region comparison with 60 in region 1](../regions1000/README.md#prices). Neither 66 nor 88 enters those lengths.

Assign an absent 100, 126, 150 or 250 a nominal small destination. Split into the same [four placements](../regions1000/README.md#scope) at 100, 150 and 250. Each geometry has certificates for `N`, `A` and `C`. Of the 35 geometries, fourteen also exclude `F`. The other 21 have `Z`, which excludes `F` whenever 126 lies outside region 1. In this last comparison the actual charge for 126 uses a single region among 0, 3 and 5 after summing all weighted tests. No additional length at 7 is needed. Thus only `F` with 126 in region 1 survives. A redundant class at any of the four moduli could be deleted without changing the word or frame, contradicting the same argument applied to the smaller cover.

## Verification

The [integer calculation](replay.txt) and the [second calculation](confirm.txt) use 140 certificates with 5,311 tests and 25,718 shape records. The minimum normalized margins in units of $10^{-15}$ are 957516431 and 957516432 in `F-553O`. The [audit](audit.txt) enumerates the $2048\cdot 2\cdot 4\cdot 2\cdot 4=131072$ tuples including the decisions at 100, 150, 250 and 126. It accounts for 130,210 excluded and 862 deferred tuples.

Use the [two external directories](../choice389/README.md#replay). The first two commands accept `--fast` after the worker count for the optional [Note 25](../case375/README.md#replay) and [mixed](../loss0100/FAST.md) helpers respectively.

~~~sh
python3 -Bu check.py "$NOTE25" "$UPDATE" 2
python3 -Bu confirm.py "$NOTE25" "$UPDATE" 2
python3 -B audit.py "$NOTE25" "$UPDATE"
~~~
