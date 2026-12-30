# Four further odd classes for the two sets 012

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the hypotheses for four odd classes](../powerPair/README.md#conditional-theorem). Thus the geometry is `555T`, orientation `101` or `111`, 150 is in the progression $R_0$ of 30, 210 is in the progression $R_1$ of 42 and both sets of witnessing quarters are `012`.

**The classes at 112, 240, 336 and 462 occur and are odd.** Each of 240, 336 and 462 lies in $R_0$ or $R_1$.

## Proof

Use [the placement of 378](../third378/README.md#conditional-theorem) and [the placements of 198, 330 and 396](../powerThree/README.md#conditional-theorem). For each of 112, 240, 336 and 462 in turn suppose that the class is absent or even. Assign that label an odd address in the [transformed regions](../routes389/README.md#proof), nominally if absent. Leave the other three unrestricted.

Repeat [the comparison with four odd classes](../powerPair/README.md#proof) retaining 150 and 210 in quarters 0, 1 and 2. Impose even transformed parity on 250 and 280, residue 0 or 4 modulo 6 on 270 and 420 and residue 4 modulo 6 on each of 126, 198, 330, 378 and 396. Keep the same address for each class when summing its weighted prices.

Use the [physical lengths for three positions](../powerThree/README.md#proof) with $r=4$ in every case. In particular 250 contributes $1/125$ to the length at 5, and 126 contributes $1/7$ at 7 on its third in region 1. No further position of 88, 198, 330, 378 or 396 is used here. Both shortened labels are treated with the [same strip average](../sixQuarters/README.md#three-quarters-in-a-mixed-test) in the respective whole-region tests. No additional overlap or mixed credit enters.

The margins in all eight comparisons are positive. As before a class entirely covered by the progression of 6 can be deleted without changing either witness set since it meets neither progression. This proves the claimed locations.

## Verification

The [verifier](check.py) uses 841 regional tests including 10 strip averages. The [audit](audit.txt) checks 251,776 projected addresses, the mask lengths and 306 physical profiles. The minimum normalized floors are 12780022627 in [fast](fast.txt) and 12780022628 in [signed](signed.txt) arithmetic in units of $10^{-15}$ at `111-012-012-462`.

Use the [inputs and price evaluators](../sixQuarters/README.md#verification) and run in this directory.

~~~sh
python3 -B audit.py | diff -u audit.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
~~~
