# The lift bound for 70 with 270 in the progression of 30

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the hypotheses of the quarter theorem](../quarterDistinctV/README.md#conditional-theorem). In particular we are in `0100100`, `555T`, orientation `111`, with 150 in the progression $R_0$ of 30, 210 in the progression $R_1$ of 42 and distinct digits of 70 and 210 modulo 5.

**The digit of 70 differs from that of 150, whichever region contains 270.**

## Seven comparisons

By [the odd placement](../unionOdd/README.md) and [the other region](../n5V/README.md), it remains to consider 270 in $R_0$. Suppose 70 shares the digit $F$ of 100 and 150. Use the [five different digits](../private32V/README.md#conditional-theorem) $10,30,40,60,F$ obtained from the witness in quarter 1. The private point of 270 rules out digits 10 and 30. Write D for either digit 40 or 60 of 270 and F for the remaining choice.

Use [the positions and physical counts of the quarter theorem](../quarterDistinctV/README.md#proof) with the letter L. Fix the ninth of 270 at zero in region 0 and the third of 126 at zero in region 1. Write $q$ for the quarter of 88 and $i$ for the eighth of 112. The same binary transports leave $(q,i)=(0,0),(0,2),(3,0)$. Thus we have `D00`, `D02`, `F00`, `F02`, `F30` and the following two parts of `D30`.

* In `D30i`, 352 occurs in quarter 3. Permute the sibling eighths and then the sibling sixteenths there to put it in sixteenth 3. This preserves the quarter of 88 and the eighth of 112, transporting any finer unspecified positions with it. Require $r\equiv6\bmod16$ for its transformed projection. Add $1/11$ to the compulsory length at 11 in that sixteenth in both large regions.
* In `D30o` exclude the transformed residues $r\equiv6\bmod8$ for 352. This includes absence, for which a nominal address outside the quarter is available. Use no physical contribution from 352.

## Changes in region 0

Use [the fractional charge of 70](../n5V/README.md#proof), including the virtual list with exponent two at 5. All tests in region 0 are contained in a half and have cap $d/1000$ with $d\le448$. Keep the full nominal list for mixed prefixes. Apply [the duplicate comparison on the ninth of 270](../place240V/README.md#overlaps-on-the-ninth-of-270) to the physical list, with all four quarters available. The table gives the length at 5 in thousandths after deletion. Parentheses give the amount deleted.

| Ninth and digit | Even quarters | Quarter 1 | Quarter 3 |
|---|---:|---:|---:|
| Outside ninth zero | 448 | 888 | 688 |
| Ninth zero, D | 648 | 888 (200) | 888 |
| Ninth zero, F | 608 (40) | 1088 | 808 (80) |

In D on quarter 1 one row repeats. In F on the even quarters 270 covers the lift of 150, and on quarter 3 also that of 100. In particular these lifts are still excluded after deletion, so the upper length $w$ of the marked event of 70 is unchanged. Every shortened length is at least the cap. For an entry $a$ with deletion $s$, the singleton credit on the fibre is therefore

$$
\frac{s+\max(0,a-1000)}{1000-d}.
$$

Use it once, in place of the pooled overlap correction. Each sixteenth in a specified ninth has measure $1/864$ in the full space. The mixed interpolation applies unchanged because the actual full list has no suppression and the remaining lifts have the same upper masses as before.

Write $U=1-H_5(a/1000)$. For $a=448,608,648,688,808$ take $T=w$ in [the joint high and pure bounds](../n5V/README.md#proof). For $a=888$ the selected mass is at most $112/(1000-d)\le w$. Take $T=U$ and multiply the pure coefficient by $112/200$ as in [the selected mass bound](../left112T/README.md#a-smaller-pure-coefficient-and-a-zero-measure). There is no compulsory singleton at 7 there. At 1088 the five rows exhaust the digits and the selected measure is zero. Set all pure and high coefficients there to zero. Retain the mixed strip calculation using the usual capped singleton discount in every case.

All seven comparisons have positive lower bounds after the credit. This excludes the last region.

## Verification

The [verifier](check.py) uses [integer weights](weights.gz) for 980 regional tests. Both minimum normalized floors, in units of $10^{-15}$, occur at `D30i`. They are 2460363970 in [fast mode](fast.txt) and 2460363973 in [signed mode](signed.txt). The [audit](audit.txt) covers 1152 positions before choosing the ninth, 220304 projections and 15246 physical cells with multiplicity.

With [the same external inputs and evaluators](../batchDistinctV/README.md#verification), run in this directory with assertions enabled.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
