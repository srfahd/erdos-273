# Locating 270 for orientation 111 with the first witness set on 02

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the hypotheses for the six placements in orientation 111](../place111/README.md#conditional-theorem). In particular $A$ consists of quarters 0 and 2, and $B$ contains all four quarters.

**The class at 270 lies in the progression $R_0$ of 30 modulo 6.**

## Proof

By [the first two steps](../place111/README.md#proof), 250 is odd, 270 lies in $R_0$ or $R_1$ and 330 lies in $R_1$. Suppose 270 lies in $R_1$. Put it at 4 modulo 6 in transformed coordinates.

Use [the two positions relative to 126](../left270/README.md#proof). With 126 in third zero of region 1, normalize 270 to ninth $i=0$ if in the same third and to $i=1$ otherwise. The remaining thirds and the ninths within each third can be permuted. Only the region is imposed in the mixed prices.

Use the [physical lengths for step three of orientation 111](../place111/README.md#proof), adding $1/5$ to $a$ precisely when $z=1$ and $j=i$. This is the row of 270. Keep the two marks at 7 in region 1, with the same grouping rule, and the mark of 330 at 11 there. Use [the same compression](../left270/README.md#proof) with the exceptional ninth in region 1. In particular both the third of 126 and the ninth of 270 enter on the same physical grid before sorting. The two positive margins contradict coverage under both proposed placements.

## Verification

The [verifier](check.py) uses 362 regional tests, of which 99 use grouped prices. Both mixed credit floors are zero. The minimum floor in units of $10^{-15}$ is 10246961384 in [fast](fast.txt) and 10246961385 in [signed](signed.txt) arithmetic for `ninth-0`. The [audit](audit.txt) checks all nine possible positions of 270, 62,944 projected residues, 84 rank profiles and 61 physical profiles. Direct prefix integration checks 1,551 prices. Use [the same inputs and evaluators](../place02/README.md#verification) and run in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
~~~
