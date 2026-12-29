# Locating 330, 378 and 396 in the distinct-digit case

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../finish1100/README.md#conditional-theorem), the word `0100100` and [geometry `555T`](../loss0100/README.md#geometry). Let $R_0,R_1$ be the original progressions modulo 6 containing the classes at 30 and 42, respectively. Suppose 150 lies in $R_0$, 210 lies in $R_1$ and the digits of 70 and 210 at 5 are distinct. Use [orientations](../halve70/README.md#eight-comparisons-per-geometry) `101` and `111`, so 40 and 100 use the half opposite to 28.

**The classes at 330, 378 and 396 all occur in $R_1$ and each has a private point there.** In particular neither 330 nor 396 agrees with 66 modulo 66, 378 differs from 126 modulo 126, and 396 differs from 198 modulo 198.

## Proof

Use [the placement of 126](../union126/README.md), [the odd class at 250](../union250/README.md), [the odd classes at 270 and 280](../unionOdd/README.md) and [the placement of 198](../union198/README.md). For each $m=330,378,396$ in turn suppose that $m$ is absent or lies outside $R_1$. Assign it a nominal small destination if absent. Leave the other two labels unrestricted.

Use the [eight comparisons for 198](../union198/README.md#proof) with the following changes to the addresses in the transformed coordinates.

* Require 198 to have residue 4 modulo 6. Only its region is used. Do not prescribe its third or count it in the lower bound on the length at 11.
* Require 280 to have even parity, allowing every quarter.
* Forbid residue 4 modulo 6 to $m$.

As before, 420 is unrestricted. In B and C normalize 270 in region 1 to ninth 0 or 1 according as it is in the same third as 126 or a different third. In L normalize 270 to ninth 0 of region 0. In `101L` use the three quarters of 88 with representatives 0, 1 and 3. No new location imposes any finer binary or ternary address, so the same sibling permutations apply.

Use the identical physical bounds, mixed prices and compression as in the [preceding proof](../union198/README.md#proof), including the two strip averages of the enlarged union in region 1. In `111L` alone use the overlap correction with $d=88$ in region 0, without separate excess credit.

The [verifier](check.py) uses the same integer weights for B and C within each orientation and for the same $m$. Both comparisons are evaluated with their own physical positions. The 18 files give 24 positive comparisons, contradicting coverage. Removing any redundant target would leave the hypotheses unchanged, so each has a private point. The residue restrictions follow by containment, using that each of 66, 126 and 198 divides the indicated target modulus.

## Verification

The [audit](audit.txt) checks 755,328 projected residues, 68,778 physical cells with multiplicity, the sorted strips and the overlap expression. The comparisons use 2,529 tests, 2,325 shape records, 4,159 increment inequalities and 2,484 slope records. The minimum normalized floors in units of $10^{-15}$ are 266241710 in the [fast replay](fast.txt) and 266241714 in the [signed replay](signed.txt), both in `101L3-396`.

Use the [external inputs](../choice389/README.md#replay) and [ordinary price evaluators](../more198Z/README.md#replay). In this directory run with assertions enabled.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
~~~
