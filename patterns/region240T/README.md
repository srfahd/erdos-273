# Locating 240 by counting 280 in both progressions

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and placements yielding the digit of 70](../digit70T/README.md#conditional-theorem). In particular we are in `0100100`, geometry `555T`, orientation `111` with witness sets `023` and `0123`. The progression $R_0$ of 30 contains 150 and the progression $R_1$ of 42 contains 210.

**The class at 240 lies in $R_0$ on the half of 28.**

## Proof

By [the comparison at 240 in the other branch](../finish240T/README.md), 270 lies in region 0. Suppose 240 is in region 1. Use [the comparison locating the half of 336](../opp336T/README.md#proof) with the following changes.

1. Require the [even half of 336](../opp336T/README.md) in region 1. Use the same omission of 70 in quarter 3 of region 0. Put 270 on ninth zero in region 0. Keep the two choices `D` and `F` of its digit modulo 5, respectively the digits of 40 and 100. Use the corresponding replacements, singleton corrections, selected mass and zero measure bounds there.
2. In region 1 put [126 and 378](../left126T/README.md) on third zero and [198 and 396](../leftUnionT/README.md) on a common third. This third may be zero or one by exchanging the two nonzero thirds. Put 378 on ninth zero by exchanging the ninths of its third. All other physical restrictions used in region 1 are constant within each third. These normalizations are independent of the ninth of 270 in the other region. Keep only the region restriction for these ternary positions in the mixed prices. No union of ternary supports is needed here.
3. At 240 use transformed residue 4 modulo 6 and twice its eighth modulo 16. In the complete physical list add 200 thousandths to the compulsory length at 5 in region 1 on this eighth. This never raises the length above 648 there. Retain all four binary discount bands.

### Eight characters in each tag

Read the characters as $r,x,q,t,h,d,v,s$ in that order. The letter $x$ is `D` or `F`. The symbols 4 for $r$, 8 for $t$, 3 for $d$ and 9 for $h,v,s$ indicate an unspecified position within the constraints already imposed. In that case do not count the corresponding physical contribution.

| Character | Meaning when specified | Use |
|---|---|---|
| $r$ | quarter of 88 | count at 11 in both regions |
| $q$ | eighth of 240 | count at 5 in region 1 |
| $t$ | eighth of 112 | count at 7 in both regions |
| $h$ | half of 396 | count at 11 on its part of third $d$ in region 1 |
| $d$ | common third of 198 and 396 | count 198 at 11 there in region 1 |
| $v$ | eighth of 336 | count at 7 in region 1 |
| $s$ | quarter of 280 | mark at 7 in both regions |

For each specified binary position prescribe twice its index modulo 4, 8 or 16 for a half, quarter or eighth, respectively. Stop at four compulsory counts at 7. Mark 70 where retained, then 210 in region 1. When $s$ is specified, mark 280 on quarter $s$ **also in region 0**. Its original class has no ternary restriction. This [extra mark](../halves02/README.md#one-pair-and-additional-marks) is taken after the other marks, stopping at six compulsory and marked columns together. It lies on the even half where the length at 5 is at most 648 in region 0. The mixed grouping is still only for 70 and 210 in region 1. In particular this proof does not need the digit of 280. Mark 330 at 11 in region 1. Use only parity at 420.

### Exhaustion of positions

Exchange the two even quarters and exchange children of quarters, transporting all finer addresses. These exchanges fix the quarter of 40 and the two witness sets. For 240 on the even half take $q=0$ without specifying $r$. On the odd half take $q=1,3$ and $r=0,1,3$. For $r=1$ no further split is needed.

* For $r=0$ in `D` with $q=3$ stop. In all other cases here take both values of $h$ and both values of $d$. In `F` with $q=1,h=0,d=1$ take $t=0,2$ since only the children of the even quarters are still interchangeable.
* For $r=3$ put $t=0$ by exchanging the even quarters and their children. Take both values of $d$. For $q=3$ stop. For $q=1$ specify $h$ except in `D` with $d=0$.
* In `F` with $r=3,q=1,h=d=1$ take $v=0,4$ if 336 shares the quarter of 112 and $v=2$ otherwise. In the latter case one can still exchange the children of the other even quarter. If $v=2$ or $4$ take both $s=0,2$.

All 35 margins are positive. Thus 240 cannot lie in region 1. It is [odd and has a private point](../moreLeftT/README.md), so the remaining odd progression covered by 6 is impossible. It lies in region 0 and [the opposite half is excluded](../third240T/README.md).

## Verification

The [verifier](check.py) reads [integer weights](weights.gz) on 4,115 regional tests including 886 grouped tests. The smallest margin in units of $10^{-15}$ occurs in `3F101140` and equals 360317605 in [fast](fast.txt) and 360317606 in [signed](signed.txt) arithmetic. The [audit](audit.txt) enumerates 12,288 assignments before normalization with the third of 126 fixed. It checks 1,101,520 projected residues, the three possible ninths of 378 within the third, physical and sorted profiles, the changing support of 70 and the grouped prices.

Use the [same external inputs and compiled evaluators](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
~~~
