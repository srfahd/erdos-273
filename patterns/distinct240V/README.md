# Locating 240 when 70 and 210 use distinct digits

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the hypotheses of the quarter theorem](../quarterDistinctV/README.md#conditional-theorem). In particular we are in `0100100`, `555T`, orientation `111`, with 150 in the progression $R_0$ of 30, 210 in the progression $R_1$ of 42 and distinct digits of 70 and 210 modulo 5.

**The class at 240 lies in $R_0$.**

## Six comparisons

By [the four simultaneous placements](../batchDistinctV/README.md#conditional-theorem), 240 occurs with odd residue and a private point, so it avoids the odd progression covered by 6 and lies in one of the two regions. Suppose it lies in $R_1$. We use the following consequences of the hypotheses.

* [70 uses the digit of 60](../cut40V/README.md). [270 lies in region 0](../finishDistinctV/README.md) with [the digit of 40](../leftDigitsV/README.md). Put its ninth at zero and the third of 126 in region 1 at zero.
* [88 occupies quarter 3](../even88V/README.md) and [352 occupies the same quarter](../even88V/three.md). The permitted binary transports put 352 in sixteenth 3 and 112 on eighth 0. Carry all other positions with these transports. Leave 336 on the half of 28 in region 1, with no specified eighth.

There are six possibilities $x=0,1,2,3,4,7$ for the eighth of 240. Indeed the exchange of sibling eighths 1 and 5 preserves the whole quarter of 40, and the exchange of 2 and 6 preserves the eighth of 112. Both leave sixteenth 3 fixed. These permutations carry all finer addresses with them. No pair among the six named positions needs to be identified. Impose the transformed residues $r\equiv4\bmod6$ and $r\equiv2x\bmod16$ for 240. For 352 require $r\equiv6\bmod16$.

Use the [quarter comparison](../quarterDistinctV/README.md#proof) with the following changes. Add $1/11$ to the compulsory length at 11 from 352 on sixteenth 3 of both regions. In region 0 apply [the omission of 70 on the half of 60](../finishDistinctV/README.md#region-0). In quarter 1 of ninth zero, 270 is a duplicate of 40. [Delete that copy](../even88V/README.md#prices-and-physical-cells) when computing the physical bounds. The length at 5 in thousandths becomes 888. Keep the nominal singleton prices and use the credit $200/(1000-d)$ with cap $d/1000$ in place of any pooled overlap correction. Each sixteenth of that ninth has measure $1/864$. All tests in region 0 lie within a half with $d\le448$. Every omission of 70 drops only the last mixed increment.

In region 1 on binary sixteenth $t$, use the length $a$ at 5 given by

$$
1000a=208+40[t\text{ odd}]+200[t\bmod4=1]+200[t\bmod8=x].
$$

This counts 240 on its entire eighth. The nominal sum is a lower bound for the sum of individual lengths regardless of their intersections. Use [the physical comparison with 330 and 462](../meetDistinctV/README.md#a-union-and-two-more-compulsory-classes), as in [the other two digit cases for 270](../leftDigitsV/README.md#cases). The length at 5 is independent of the ninth, with $208\le1000a\le648$ and cap $208/1000$. Write $v=\gamma_5/5$, $U=1-H_5(a)$ and $T=\min(U,2v)$. For the [mixed union](../unionR1L/README.md#union-in-region-1) sort the rank-zero coefficients $T-v$ and $U-T$ separately. All six lower bounds are positive after the credit.

## Verification

The [verifier](check.py) uses [integer weights](weights.gz) for 860 regional tests. Both minimum normalized floors, in units of $10^{-15}$, occur at eighth 1. They are 49723008358 in [fast mode](fast.txt) and 49723008363 in [signed mode](signed.txt). The [audit](audit.txt) covers 128 placements of 112, 352 and 240, 188832 projected residues, 16434 physical cells with multiplicity and 516 endpoint checks.

The eighth of 240 can distinguish exact binary rank 3 from ranks at least 4. The fast evaluator therefore splits the last binary band of the earlier evaluator. It computes a separate upper price in each part, rounding the added terms up and the amounts subtracted down. The signed evaluator retains its original four ranks. A [literal integration](review.py) checks all the region 1 prices against each evaluator, including the unequal bands.

With [the same external inputs and evaluators](../batchDistinctV/README.md#verification), run in this directory with assertions enabled.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
    python3 -Bu review.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "review-$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
~~~
