# Locating 270 on the large parity in 553T

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem), word `0100100` and [geometry `553T`](../loss0100/README.md#geometry). Suppose 70 has no private point in the progression of 30 modulo 6. **A class at 270 occurs in one of the progressions of 30 and 42 modulo 6.**

## Proof

Suppose 270 is absent, even, or in the third odd progression modulo 6. In the last case the class at 6 already covers all its points and discarding 270 leaves the hypothesis on 70 unchanged. Use [the comparison for 270](../demand270/README.md) with the [agreement of 70 and 210 for this geometry](../other553T/README.md). In the transformed coordinates put 270 on the small parity, assigning it there nominally if absent. Omit 70 in region 0. Keep the same seven orientations, together with the two subdivisions of `111` according to the parity of 250. All compulsory lengths and tests in the two large diagrams are unchanged. In region 1 the two conditions at 7 apply on their shared digit at 5. Use the same [enlargement](../six/events.md) and grouping rule, discarding the mixed intersection credit.

The [new calculation](check.py) uses the [two small diagrams for `553T`](../other553T/README.md#proof) for every comparison, reusing eight files of multipliers from `555T` and a new file in case X. The [audit](audit.txt) checks 64 nominal placements, 283,248 projections and 30,186 physical cells with multiplicity. There are 843 tests, including 197 omissions of 70 in region 0 and 230 grouped prices in region 1. In units of $10^{-15}$ the minimum normalized floors are 21945039912 in the [fast replay](fast.txt) and 21945039913 in the [signed replay](signed.txt), both for `101`. Both minima are positive, contradicting the nonpositive comparison required for a cover.

## Reproduction

Use the [external inputs](../choice389/README.md#replay), [accelerators](../more198Z/README.md#replay) and [optional grouped prices](../pairedFast/README.md). Run with assertions enabled in this directory. Omit `--paired` to use the Python grouped calculation.

~~~sh
python3 -B audit.py | diff -u audit.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" --paired | diff -u "$mode.txt" -
done
~~~
