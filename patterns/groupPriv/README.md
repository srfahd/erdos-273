# Private points at 70 in geometries 00, 01 and 551O

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../finish1100/README.md#conditional-theorem) and word `0100100`. Use the original progressions $R_0,R_1$ of 30 and 42 modulo 6 respectively. **In [geometries](../loss0100/README.md#geometry) `00`, `01` and `551O` the class at 70 has a private point in each progression.** These cases account for 262 nominal location choices.

## Proof

By [the private point theorem](../near0100/README.md) the class at 70 already has a private point in $R_1$. Suppose it has none in $R_0$. By [the conditional agreement at 5](../unionFull/README.md) the traces of 70 and 210 in $R_1$ agree modulo 5 and differ modulo 7. We use exactly [the assumptions, ten cases and lengths](../twoWeak/README.md#assumptions-of-the-contradiction) in each geometry. In particular 150 lies in $R_0$, 126 in $R_1$, and the price of 70 may be omitted only in $R_0$.

In 00 and 01 use [the large-region row deletions](../lostRest/README.md#regions-and-prices) for 162 and 486. Their counts $(d_0,d_1)$ are $(4,0)$ and $(3,1)$ for 00 and 01 respectively. Keep the prices of 96, 108, 192 and 256, and the original diagrams on the small side. In 551O use [the corresponding deletions](../lostBO/README.md#domains-and-cases). Here $(d_0,d_1)=(0,1)$, with 486 removing one row of region 1, 108 and 162 removing twelve rows of region 5 and 96 removing eight columns of region 3. Price 192 on regions 0, 1 and 5, and leave the location of 256 free.

In region 0 use ordinary separate discounts. In region 1 use [the enlarged event at the common digit](../six/events.md) with $g=2$, $p=r=0$. Group 70 and 210 for mixed prices when $2v_7\le1$ by [the grouping comparison](../group420/README.md#grouping-the-targets). For high and pure bounds the joint deduction before the factor at 11 is

```math
J=w_1(a)\left(H_7(b+2/7)-H_7(b)\right).
```

Use the [signed bound for short parts](../six/events.md#high-and-pure-bounds) before clipping and the [deletion estimates](../lostRest/README.md#local-inequalities) for the varying physical data. No extra mixed credit is used. Only case R takes the [overlap correction](../more198Z/README.md#the-overlap-correction) with fine length 88. It is scaled by $(9-d_0)/9$ since at most $d_0$ copies of the distinguished ninth can be lost. In particular the other eight ninths retain at least $8(9-d_0)$ rows. No independent distribution of the deleted rows among ninths is assumed.

## Verification

The [verifier](check.py) certifies 30 comparisons with 2,981 regional tests, including 902 with grouped prices. The [fast](fast.txt) and [signed](signed.txt) minimum normalized floors are 275297113 and 275297114 in units of $10^{-15}$, both in case 01-101. The [audit](audit.txt) checks 947,760 projected residues, 2,912 pure prices and 1,585 profiles. The positive floors contradict the nonpositive bound required of a cover.

Use the [external inputs](../choice389/README.md#replay), [ordinary price evaluators](../more198Z/README.md#replay) and [optional grouped evaluator](../pairedFast/README.md). Omit `--paired` to use the original grouped calculation for every case. The last command in the loop replays the minimum by that calculation.

~~~sh
python3 -B audit.py | diff -u audit.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" --paired | diff -u "$mode.txt" -
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" --minimum
done
~~~
