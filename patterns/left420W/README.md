# Locating 420 by a common cut in three events

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and hypotheses of the digit table](../chain101W/README.md#conditional-theorem). The word is `0100100`, the geometry `555T` and the orientation `101`. The class of 150 lies in the progression $R_0$ of 30 modulo 6, that of 210 in the progression $R_1$ of 42, and 70 and 210 have distinct digits modulo 5.

**The class of 420 lies in $R_1$.**

## Proof

By [the odd class at 420](../unionOdd/README.md), it suffices to exclude $R_0$. Suppose 420 lies there. By [the two halves for 420](../column420W/README.md) it is on the half $H$ of 28 and agrees with 270 modulo 5. By [the digit table](../chain101W/README.md), 70 and 280 also agree with 270 modulo 5, and 280 is on $H$. Thus in the transformed coordinates $x=2t$ keep $x\equiv0\bmod12$ for 420 and $x\equiv0\bmod4$ for 280.

The [quarter of 352](../outside352W/README.md) is the same as those of 88 and 240. Normalize this quarter to 3 with 40 on quarter 1. In quarter 3 the sibling swaps of eighths and sixteenths put 352 on sixteenth 3, carrying all descendants. This leaves eighth $e=3$ or $7$ for 240. On $H$ take 112 on eighth 0 and leave 336 free on $H$ in $R_1$. The prices of 352 keep $x\equiv6\bmod16$. Mark it physically on $t\equiv3\bmod16$ in both large regions. Leave 600 unrestricted.

On $R_z$ write $x\equiv z+3j\bmod27$. Put 270 on ninth 0 in $R_0$. Independently put 126 on third 0 in $R_1$. Take [198 and 396](../unionThree/README.md) in $R_1$. The tags `eyhw` give the eighth of 240, the third of 198, the half of 396 and the third of 396. Write $h=0$ for $H$ and $w=9$ for a third left unmarked. By swapping the two remaining thirds in $R_1$, take $y=0,1$. If $y=0$ the two remaining thirds are still interchangeable for $w$.

| $e$ | $y$ | $h$ | $w$ |
|---|---|---|---|
| 3 or 7 | 0 or 1 | 0 | 9 |
| 3 or 7 | 0 | 1 | 0 or 1 |
| 3 or 7 | 1 | 1 | 0, 1 or 2 |

Use the [physical counts in the comparison for 352](../outside352W/README.md#the-ten-comparisons) with 336 unmarked, 240 on its indicated eighth and the extra individual condition at 11 from 352. The counts before the additional mixed events are at most four at 7 and six at 11. Use [the physical bounds and initial intersection saving in region 1](../narrow240W/README.md#region-1), with the ordinary prices on $R_1$. The mixed prices retain the half of 396, forgetting its third and that of 198.

In $R_0$ the class of 270 covers all three events of 70, 280 and 420 on ninth 0 wherever present. In the high and pure bounds retain the mark of 70 off that ninth, leaving 280 and 420 unmarked. Use [the smaller pure coefficient](../narrow240W/README.md#region-0) on ninth 0 when the individual length at 5 exceeds 800 thousandths. No singleton credit is needed. For the mixed prices use [the common cut](../outside352W/README.md#a-common-cut-and-five-increments) on all three events. They all retain the same eight ninths and hence have compressed ternary height $8/27$. Within the strip between $1/9$ and $1/3$ the other indicators are constant at any fixed binary rank. Accordingly use ternary exponent one for all three events with weight $5/6$ and two for all three with weight $1/6$, in the same order. Their binary exponents remain one, three and two respectively. All fourteen margins are positive.

## Verification

The [verifier](check.py) uses [ten lists](weights.gz) for 1,993 regional tests per mode. The least floors in units of $10^{-15}$ are 4832673314 in [fast mode](fast.txt) and 4832673317 in [signed mode](signed.txt), at `7112`. The [audit](audit.py) checks [1,728 placements, 440,608 direction projections, 28,656 physical cells and 1,288 event endpoints](audit.txt). The [separate integration](split.py) checks [73,931 mixed prices](split.txt) at the common cut. Use [the same external files and evaluators](../batchDistinctV/README.md#verification).

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B split.py "$NOTE25" "$UPDATE" --signed | diff -u split.txt -
~~~
