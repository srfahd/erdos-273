# Locating the digit of 270 in the progression of 30

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the hypotheses of the quarter theorem](../quarterDistinctV/README.md#conditional-theorem). In particular we are in `0100100`, `555T`, orientation `111`, with 150 in the progression $R_0$ of 30, 210 in the progression $R_1$ of 42 and distinct digits of 70 and 210 modulo 5.

**The class at 270 agrees with 40 modulo 5.**

## Cases

By [the regional exclusion](../finishDistinctV/README.md), 270 lies in $R_0$. Its [private point](../unionOdd/README.md) excludes digits 10 and 30 among [the five distinct digits](../private32V/README.md#conditional-theorem) $10,30,40,60,F$, where $F$ is shared by 100 and 150. It suffices to exclude 60 and $F$, denoted by S and F respectively. Throughout, [70 uses digit 60](../cut40V/README.md#conditional-theorem).

Use [the positions and physical counts of case L](../quarterDistinctV/README.md#proof) with ninth zero for 270. Take the quarter of 88 and the eighth of 112 in that order. The three pairs after transport are `00`, `02` and `30`. Thus we have `S00`, `S02`, `S30`, `F00`, `F02` and the following subdivision of `F30`.

* In `F30o`, 352 lies outside quarter 3 or is absent.
* In `F30i`, 352 lies in quarter 3. Use [the same normalization and projection of 352](../n5LeftV/README.md#seven-comparisons) and count it on sixteenth 3 in both large regions. Append the eighth of 336 in region 1 and count it there. It lies on the half of 28. With 112 on eighth 0 and all specified odd quarters preserved, exchanging eighths 2 and 6 gives representatives 0, 2 and 4.

In $R_1$ use [the comparison with 330 and 462](../meetDistinctV/README.md#a-union-and-two-more-compulsory-classes), using only the formula for the enlarged union and compulsory rectangle. The hypothesis on the ninth of 270 in that earlier comparison is unnecessary for the formula. Here 270 contributes nothing in $R_1$ and the length at 5 is independent of the ninth. Use the actual positions just prescribed for 88, 112 and, when specified, 336 and 352. The number of individual conditions at 7 before marking the union is at most five. The number at 11 is at most four. The [pair cap](../charge462V/README.md#a-nonnegative-cap-on-pair-mass) and its nonnegative allocation therefore apply as before. Keep the ordinary mixed union prices in that region.

## The ninth of 270 in region 0

Each test lies in a half and has cap $d/1000$ at 5 with $d\le448$. On the half of 28 keep 70 as a single marked event with $T=\gamma_5/5$. On the other half, 60 covers the entire trace of 70. [Omit 70 there](../finishDistinctV/README.md#region-0) from the physical calculation and drop its last mixed increment. The following table gives the remaining singleton length $a$ in thousandths with the deletion $s$ in parentheses.

| Ninth and digit | Even quarters | Quarter 1 | Quarter 3 |
|---|---:|---:|---:|
| Outside ninth zero | 448 | 888 | 688 |
| Ninth zero, S | 648 | 888 (200) | 688 (200) |
| Ninth zero, F | 608 (40) | 1088 | 808 (80) |

In S delete the copy of 270 already covered by 60 on both odd quarters. In F use the [previous lift deletions](../n5LeftV/README.md#changes-in-region-0). In all cases the shortened length is at least the cap. On each sixteenth in a ninth, of measure $1/864$, use the singleton credit

$$
\frac{s+\max(0,a-1000)}{1000-d}
$$

in place of any pooled overlap credit. Keep all singleton labels in the nominal mixed prefixes.

When $a=1088$ the five rows exhaust the digits. Use zero high and pure charges. In all other odd quarters of region 0 there is no mark and no compulsory column at 7. Use the ordinary separate high factors. For pure charges use the upper bound $(1000-a)/(1000-d)$ on the [selected mass](../left112T/README.md#a-smaller-pure-coefficient-and-a-zero-measure) times the remaining factor at 11, including when $a=808$ or $888$. All nine comparisons are positive.

## Verification

The [verifier](check.py) uses [integer weights](weights.gz) for 1255 regional tests. Both minimum normalized floors, in units of $10^{-15}$, occur at `F00`. They are 826043533 in [fast mode](fast.txt) and 826043536 in [signed mode](signed.txt). The [audit](audit.txt) covers 3072 placements before choosing the ninth, 283248 projections, 21942 physical cells with multiplicity and 556 endpoint checks for the pair bound.

With [the same inputs and evaluators](../batchDistinctV/README.md#verification), run in this directory with assertions enabled.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
~~~
