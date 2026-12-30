# Locating 270 for any two sets of three witnessing quarters

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the three-quarter hypotheses](../all378/README.md#conditional-theorem). In particular the geometry is `555T`, orientation `101` or `111`, 150 is in the progression $R_0$ of 30, 210 in the progression $R_1$ of 42 and both sets $A,B$ of witnessing quarters have size three.

**The class at 270 lies in $R_0$.**

## Proof

Use [the result for two sets `012`](../power270/README.md) for this pair alone. For the other nine representatives per orientation, use [the placement of 378](../all378/README.md), [the four odd classes](../allPair/README.md) and [198 and 330 in region 1](../allThree/README.md). Thus 270 must be in region 0 or 1. Suppose it is in region 1. No condition is needed on 396 or the other four [additional odd classes](../allOdd/README.md).

Normalize the third of 126 in region 1 to zero. Put 270 in ninth $i=0$ if it is in that third, and $i=1$ otherwise. Retain the ninth $k$ of 378 jointly with both other placements. The only other ternary restriction in the physical lengths of this region is its region itself. Consequently $k$ ranges over representatives $0,1,2,3,4$. A ninth within the third of 270 may coincide with $i$ or be different, and in either of the other thirds any one ninth suffices.

Use [the two shortened supports](../allPair/README.md#proof). For binary eighth $q$, ternary ninth $j$, middle orientation bit $h$ and region $z$ the compulsory lengths before marking are

```math
\begin{aligned}
1000a &=208+200[z=0]+40[q\text{ odd}]+200[q\bmod4=1]\\[1pt]
&\quad+200[z=0][q\bmod2=h]+40[z=0][q\bmod4\in A]+200[z=1][j=i],\\[1pt]
7b&=[q\text{ even}]+z(1+[3\mid j]+[j=k]),\qquad 11c=1+z .
\end{aligned}
```

Mark $n=1+z[q\bmod4\in B]$ targets at 7 from 70 and the shortened 210. Mark 330 at 11 in region 1. Thus $7b+n\le6$. No marks for 280 and 420 enter. Use the [joint bound](../joint378/README.md#joint-bound) with these lengths and marks, taking the largest high and pure bounds and the smallest mixed credit separately over $k$ in each test. The mixed discount bands at 5 are independent of $k$ and use the [one exceptional ninth rule](../row270/README.md#one-ternary-row-in-nine). All 36 base margins are positive even without additional mixed credit. This excludes 270 from region 1.

## Verification

The [verifier](check.py) uses 3,673 regional tests and 27 strip averages. The [rank audit](audit.txt) covers 1,132,992 projected residues and 1,358 profiles. It recomputes the extrema using all nine possible positions of 378. The [physical audit](physical.txt) checks 51,840 positions and 254 physical profiles. The smallest final floors in units of $10^{-15}$ are 144878322 in [fast](fast.txt) and 144878323 in [signed](signed.txt) arithmetic for `111-013-013-1`. Use the [same inputs and price evaluators](../sixQuarters/README.md#verification).

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B physical.py | diff -u physical.txt -
~~~
