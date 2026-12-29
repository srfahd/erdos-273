# The alternative at 250 and 280 without a digit assumption

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../finish1100/README.md#conditional-theorem), word `0100100` and [geometry `555T`](../loss0100/README.md#geometry). Write $R_0,R_1$ for the original progressions modulo 6 containing the classes at 30 and 42 respectively. Suppose 150 lies in $R_0$ and 210 lies in $R_1$.

**At least one of the classes at 250 and 280 occurs with odd residue.** If one is absent or even, the other has a private point. The conclusion holds for all orientations and all digits of 70 and 210.

## Proof

In orientations `101` and `111` use [the alternative for a common digit](../evenPair/README.md) if 70 and 210 agree modulo 5. If their digits differ, [250 is odd](../union250/README.md).

For the remaining six orientations suppose 250 and 280 are both absent or even. Use [the same projected supports and physical lengths](../evenPair/README.md#proof) with suffix 4, leaving 88 at its required parity. In particular 126 is in $R_1$ and contributes $1/7$ to the length $b$ on its third. All positions of 198, 270 and 420 remain free.

Use [two ordinary targets](../twoWeak/README.md#two-ordinary-targets) in region 1 and the single target of 70 in region 0. With region $z$ and individual lengths $a,b,c$ at 5, 7 and 11 before marking targets, put

```math
J=(w_1(a)+z w_2(a))\big(H_7(b+1/7)-H_7(b)\big).
```

Here $7b\le3$, so the bound for the intersection of the two enlarged events applies. Use this $J$ in the [high and pure coefficients](../sameSmall/README.md#comparison), retaining the ternary rank averages in region 1. Use ordinary mixed prices throughout, with no extra credit. The positive margins contradict the nonpositive bound required of a cover. Removing a redundant class at either modulus preserves the hypotheses, which proves the private point assertion.

## Verification

The [verifier](check.py) uses 567 tests in six comparisons. The [audit](audit.txt) checks 188,832 projected residues and 199 profiles, independently evaluating the two ordinary events on all nine ternary rows. The minimum normalized floors are 2215546396 and 2215546398 in [fast](fast.txt) and [signed](signed.txt) arithmetic respectively, in units of $10^{-15}$ at `1104`.

The integer weights came from a finite linear program seeded with earlier tests. Use the [external inputs](../choice389/README.md#replay) and [ordinary price evaluators](../more198Z/README.md#replay). In this directory run with assertions enabled.

~~~sh
python3 -B audit.py | diff -u audit.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
~~~
