# The digit of 240 when 270 has the digit of 40

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and placements yielding the digit of 70](../digit70T/README.md#conditional-theorem). Thus the geometry is `555T`, orientation `111`, with witness sets `023` and `0123`. The progression $R_0$ of 30 contains 150 and the progression $R_1$ of 42 contains 210.

**If 270 agrees with 40 modulo 5, then 240 agrees with 60 modulo 5.**

## Proof

Assume that 270 agrees with 40 modulo 5. By [the location of 270](../finish240T/README.md), 270 lies in region 0. Thus [150 agrees with 100 modulo 5](../left40T/README.md). The class at 240 is [on the half of 28 in region 0](../region240T/README.md). Its [private point](../moreLeftT/README.md) excludes the rows of 10 and 30 by containment. The [five distinct digits](../other100T/README.md) leave only the rows of 40, 100 and 60.

Suppose 240 has the digit of 40 or 100. Write `D` and `F` respectively for these alternatives **at 240**. Use [the physical comparison locating 240](../region240T/README.md#proof) with the following changes. Put 240 on eighth zero of region 0 by exchanging the even quarters and their children. Prescribe transformed residue zero both modulo 6 and modulo 16 there. This fixes the quarter of 40 and preserves both witness sets. Keep 270 on ninth zero of region 0. Use only the half of 28 at 112, 280 and 336, except where an eighth of 112 is specified below. Use only parity at 420 and exclude transformed residues 6 and 4 modulo 12 at 180. There is no physical contribution from 180, 280 or 420 in any of these comparisons.

### A repeated row or a covered lift

Let $X$ be the eighth of 240 and $Y$ the ninth of 270, both in region 0. Count 200 thousandths for each in the nominal compulsory length at 5. Keep [the omission of 70](../opp336T/README.md#removing-one-trace) in quarter 3 of region 0 and retain 70 throughout the other quarters. Retain the nominal mixed prefixes with 150 outside quarter 1 of region 0.

* On quarter 1 of $Y$, 40 covers 270. Put the original lift of 150 in the place of this duplicate, [reducing the length from 1048 to 888](../left180T/README.md#two-disjoint-sets-of-fibres). In the rest of quarter 1 omit 150 using the failing choices of the [first grid test](../liftR1/README.md#two-tests-on-the-same-grid).
* In `D` on $X\cap Y$, 240 and 270 occupy the same row. Omit one copy, reducing 848 to 648.
* In `F` on all of $X$, 240 covers the lift of 150. Omit this lift, reducing 648 to 608 off $Y$ and 848 to 808 on $Y$.

These two uses of $Y$ occur on disjoint halves. In particular all reductions on $X$ use the original digits. For a nominal length $a$ and effective length $u$, both in thousandths, recompute the physical coefficients and intersection credit using $u$ and add [the singleton correction](../left60T/README.md#the-two-quarters-of-the-duplicated-row)
```math
\frac{(a-D)_+-(u-D)_+}{1000-D},\qquad D=1000\delta_5.
```
This difference also applies when $u$ drops below the cap. For $u>800$ use [the selected mass calculation with at most one mark at 7](../third240T/README.md#simultaneous-savings-on-the-same-fibre), multiplying the pure coefficient by $(1000-u)/200$. All such cells are in region 0 with $u$ equal to 808, 848 or 888. In particular the multiplier also applies on $X\cap Y$ in `F`, where there is a compulsory column from 28.

### The five characters of a tag

Read a tag as $r,x,h,d,t$, with $x$ the choice `D` or `F` above.

* Keep all four possible quarters $r$ of 88 after normalizing 240. Require transformed residue $2r$ modulo 8 and count 88 at 11 in that quarter.
* In region 1 put [126 and 378](../left126T/README.md) on third zero and 378 on ninth zero using permutations inside this third. Count 378 at 7 there. The common third of [198 and 396](../leftUnionT/README.md) has representatives $d=0,1$ after exchanging the two nonzero thirds. Count 198 at 11 there. For $h=0,1$, prescribe transformed residue $2h$ modulo 4 at 396 and count 396 at 11 on its part of third $d$. In all mixed prices retain only the region restriction for their ternary positions.
* For $r=1$ the symbols $h=9,d=3$ leave the half and third free and omit both physical counts at 11. For $r=0,2$ in `F` with $d=0$, leave only the half free, using $h=9$ and omitting only the physical count of 396.
* For prefixes `0D01`, `2D01` and `3D11`, specify the eighth $t$ of 112. Its possible representatives are 0, 2 and 4, since the children of quarter 2 can still be exchanged. Require transformed residue $2t$ modulo 16 and count 112 at 7 there. Elsewhere $t=8$ omits this physical count.

Stop counting compulsory columns at 7 at four. Mark 70 where retained, and 210 and 330 in region 1. Use [the usual grouping](../halves02/README.md#one-pair-and-additional-marks) of 70 and 210 where the cap allows it. All thirty margins are positive. This excludes both alternatives and leaves the digit of 60 at 240.

## Verification

The [verifier](check.py) reads [integer weights](weights.gz) on 2,812 regional tests including 584 grouped tests. The smallest certified margin in units of $10^{-15}$ occurs in `3D112` and is 981795160 in [fast](fast.txt) and 981795161 in [signed](signed.txt) arithmetic. The [audit](audit.txt) enumerates 6,912 placements, checks 944,160 projected residues and recomputes physical and rank profiles and the grouped prices. It finds 177 tests omitting 70 and seven using half support. The comparison keeping only the singleton correction as mixed credit has a negative minimum and is not used for the contradiction.

Use the [same external inputs and compiled evaluators](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
~~~
