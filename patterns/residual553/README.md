# Six orientations in 553T with 270 on the large parity

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem), word `0100100` and [geometry `553T`](../loss0100/README.md#geometry). Let $R_0,R_1$ be the original progressions modulo 6 of 30 and 42 respectively. Suppose 70 has no private point in $R_0$.

**The orientations `000`, `001`, `010`, `011`, `100` and `110` are impossible.** The orientation `111` was [excluded separately](../prefix270/README.md#conditional-theorem). Thus only `101` remains at this step.

## Proof

Use [agreement at 5](../other553T/README.md) and [the location of 270](../demand553/README.md) for this geometry. The large regions are both full, so the binary and ternary permutations, common-digit bound in region 1, omission of 70 in region 0 and compulsory lengths are the same as for `555T`. Take the [actual small diagrams](../other553T/README.md#proof) of `553T` in every comparison.

* In `000` and `001`, use the [three comparisons R, L0, L1](../prefix270/README.md#proof). For the other four orientations use L0 and L1 there when 270 lies in $R_1$. These give 14 comparisons.
* In those four orientations when 270 lies in $R_0$, use the [26 comparisons with 112 and 88](../residual270/README.md#proof). The permutations of the binary coordinate are unchanged.

Leave 250 unrestricted. Use the [overlap correction](../prefix270/README.md#overlap-in-r) when 270 is in $R_0$ and 40 is on the half of 60. The fine length in thousandths is 80 for `000` and 40 for `001` and `110`. There is no overlap correction in the other cases.

## Verification

The [verifier](check.py) recomputes all 40 comparisons on `553T`, including all individual prices and high coefficients. It takes 34 files of weights from the linked calculations and uses six local replacements, `010-Q1`, `011-H0`, `011-L0`, `100-L0`, `110-L1` and `110-Q3`.

The [audit](audit.txt) enumerates 6,912 placements after normalizing 126 and the given orientations. It checks 1,258,880 projected residues and 111,870 physical cells with multiplicity. There are 4,451 tests, with 963 omissions of 70 in region 0 and 1,152 grouped prices. The minimum normalized floors in units of $10^{-15}$ are 664393328 in the [fast run](fast.txt) and 664393329 in the [signed run](signed.txt), in `100-H1`. Every floor is positive, contradicting the nonpositive comparison required for a cover.

Use the [external inputs](../choice389/README.md#replay), [ordinary evaluators](../more198Z/README.md#replay) and [optional grouped evaluator](../pairedFast/README.md). Omit `--paired` to use Python integers for the grouped prices. Run here with assertions enabled.

~~~sh
python3 -B audit.py | diff -u audit.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" --paired | diff -u "$mode.txt" -
done
~~~
