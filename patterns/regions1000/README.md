# Reducing the word 0101000 by whole regions

**Fahd AfwAllah** · 28 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Scope

Assume the [twelve pairs, frame and external estimates](../trim88/README.md#conditional-theorem). In word `0101000` the labels 10, 22, 28, 40, 70 and 88 use the original odd parity. In [transformed coordinates](../routes389/README.md#proof) this is the large parity. Region 0 contains 30 and 66. Region 1 contains 42 and 60. The [parity theorem](../trim108/README.md), [location theorem](../routes389/README.md) and [necessity of 66](../force66/README.md) guarantee the mandatory classes used here and in the subsequent comparisons. In particular 88 is necessary because 66 lies in the progression of 30.

Retain the [35 geometries](../loss0100/README.md#geometry) on the six decisions at 108, 162, 486, 96, 192 and 256. The tests combine the two choices of parity at 100 and 250 with the four choices of region at 150 and 126. A missing class of this last group is assigned a small destination. Among the resulting $2048\cdot 2\cdot 2\cdot 4\cdot 4=131072$ tuples the following cases are tested.

| Prefix | Condition |
|---|---|
| `N` | 150 outside region 0 |
| `A` | 150 in region 0, 100 small |
| `C` | 150 in region 0, 100 large, 250 small |
| `F` | 150 in region 0, 100 and 250 large |
| `Z` | Same as F with 126 outside region 1 |

Every geometry has N, A and C. Seventeen have F. Seventeen others have Z instead of F. Under `555T` the F branch is treated separately for all four locations of 126. Thus the remaining branches outside `555T` must use an actual 126 in region 1.

## Prices

Use the [joint discount at 5](../joint0003/README.md#the-binary-calculation) with 60 in region 1. Normalize the quarter of 40 to zero and let $h,p$ denote the halves of 60 and 100. Put $e_{150}=1$ outside N, $e_{100}=1$ in C, F and Z, and $e_{250}=1$ in F and Z. Use zero for the other flags. The mandatory sums in thousandths in a large region $z$ are bounded below by

```math
 b=200(2-z)+40 e_{150}[z=0]+8e_{250},\qquad
 A_q=b+200[q=0]+200[z=1,\ q\equiv h\bmod 2]+40e_{100}[q\equiv p\bmod 2].
```

Write $H(A)=(\min(800,A)-d)_+/(1000-d)$ at cap $d/1000$. Use $L=H(b)$ for binary ranks at least two and

```math
 U=\tfrac12\min_{h,p}\sum_{q=0}^{3} H(A_q)-L
```

on rank one. The two inner entries of the sorted discount are at least $L$. The whole sum is at least $2L+2U$. The orientation with $h=p=0$ supplies two inner quarters equal to $L$, so $U\le H(800)$. Monotonicity of the rank-zero term in the binary rank proves the saving before telescoping. For pure labels of valuation one at 2 take $(L+U)/2$ on the compatible rows, and otherwise take $L$. Unlisted groups prime to 5 use $L$. The estimates also apply when rows are removed from a large region, since every selected row there has all its binary columns. The small regions use their original prices.

## Outcome and verification

The [integer calculation](replay.txt) and the [second calculation](confirm.txt) verify 139 certificates, 8,803 regional tests and 24,625 shape records. The minimum normalized margins in units of $10^{-15}$ are 162021859 and 162021860 in `F-555B`. The [audit](audit.txt) checks all caps and orientations and accounts for 130,720 excluded tuples. Of the 352 deferred tuples, four go to the [joint rows of 180 and 270](../rows180/README.md) after the [initial restrictions for 555T F](../row270/README.md). The other 348 go to the [additional row calculations](../all270/README.md).

Use the [external inputs](../choice389/README.md#replay). The first two commands accept `--fast` at the end for the optional Note 25 and [mixed](../loss0100/FAST.md) helpers respectively. The audit imports the first calculation and takes the same two paths.

~~~sh
python3 -Bu check.py "$NOTE25" "$UPDATE" 2
python3 -Bu confirm.py "$NOTE25" "$UPDATE" 2
python3 -B audit.py "$NOTE25" "$UPDATE"
~~~

The [optional numerical search](../loss0100/search.py) can regenerate multipliers from the archived caps and orders, for example with `--regions1000 F-555B` after the two paths and an output directory.
