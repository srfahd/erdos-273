# The half of 180 if it lies with 30

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and placements used to locate 336 and 462](../alsoRightT/README.md#conditional-theorem). Thus the word is `0100100`, the geometry is `555T`, the orientation is `111` and the witness sets are `023` and `0123`. The label 150 lies in the progression $R_0$ of 30 and both 210 and 270 lie in the progression $R_1$ of 42.

**If 180 lies in $R_0$, it must agree with 28 modulo 4.** No agreement of 150 with 40 modulo 5 is assumed.

## Proof

Suppose 180 lies in region 0 on the opposite half, that of 60. This gives transformed residue 6 modulo 12. Normalize its ternary third $Y$ to third zero. The [five distinct digits](../other100T/README.md) of 10, 30, 40, 60 and 100 at 5 give two cases. In `D` the digit of 180 is one of the first four, and in `F` it is that of 100.

Use [126 with 42](../force126T/README.md), odd residues at [420](../try023/README.md) and [280](../even280T/README.md), and the [three](../right270T/README.md), [four](../moreRightT/README.md) and [two](../alsoRightT/README.md) further placements. Prescribe only parity for 88, 112, 240, 250, 280 and 420 and region 1 for 126, 198, 270, 330, 336, 378, 396 and 462. Keep 210 in all of region 1 and use the [three-quarter support for 150](../sixQuarters/README.md#three-quarters-in-a-mixed-test) in the nominal mixed costs, omitting 150 on quarter 1 of region 0.

### Local replacement

On quarter 1 outside $Y$ in region 0 use the [failing choices of the first test](../liftR1/README.md#two-tests-on-the-same-grid) to omit 150. On the part of quarter 1 in $Y$ use the original digits and retain the actual lift of 150 as follows.

* In `D` one of the active rows of 10, 30, 40 and 60 covers the entire row of 180. Let the position of 180 on these fibres carry the lift of 150 instead. Its physical singleton contribution is now $1/25$ in place of $1/5$.
* In `F` the row of 180 covers the lift of 100. Let the position of 100 carry the lift of 150 instead, with no change in contribution. On quarter 3 of $Y$, 150 is already present in the nominal list, so one may simply drop the lift of 100 covered by 180.

Keep everything else unchanged. These replacements describe the physical list for one fibre at a time. They preserve coverage there and impose no new global residue. The nominal list has one fixed projected address for each label and no extra charge for 150 on quarter 1.

### Physical bounds and credit

Take 126 on third zero of region 1. Let $i,p$ be the ninths of 270 and 378, respectively. For region $z$, binary eighth $q$ and ternary ninth $j$, the compulsory lengths before replacement and before marking are

```math
\begin{aligned}
1000a &=208+200[z=0]+40[q\text{ odd}]+200[q\bmod4=1]\\[1pt]
&\quad+200[z=0][q\text{ odd}]+40[z=0][q\bmod4\ne1]\\[1pt]
&\quad+200[z=0][q\text{ odd}][3\mid j]+200z[j=i],\\[1pt]
7b&=[q\text{ even}]+z(1+[3\mid j]+[j=p]),\qquad 11c=1+z .
\end{aligned}
```

The first line counts 10, 250, 30, 100 and 40, the next 60 and the nominal part of 150, then 180 and 270. At 7 count 28, 42, 126 and 378. At 11 count 22 and 66. Mark 70 at 7 in both regions, and 210 at 7 and 330 at 11 in region 1. Use [the joint bounds](../halves02/README.md#one-pair-and-additional-marks), grouping the pair in region 1 when $2\gamma_7/7\le1$.

The changes in singleton length occur on the following fibres.

| Case | Quarter in $Y$ | Nominal thousandths | Physical thousandths |
|---|---:|---:|---:|
| `D` | 1 | 1048 | 888 |
| `F` | 3 | 888 | 848 |

Write $A$ for the nominal sum including optional labels. Put $s=160$ or $40$ on the respective fibres. Both $A$ and $A-s/1000$ are at least $4/5$. Hence [the capped discount and all suppression widths](../six/events.md#suppression-order-and-events) are unchanged, as are the high, pure and mixed intersection bounds. At cap $\delta_5=d/1000$ the singleton loss decreases by $s/(1000-d)$. As in [the repeated row argument](../cross100T/README.md#the-repeated-row), this replaces the usual excess credit on these fibres. Thus the verifier adds just $112/(1000-d)$ in `D` on quarter 1 of $Y$, and $40/(1000-d)$ in `F` on quarter 3 of $Y$. In `F` quarter 1 keeps the ordinary excess credit of $48/(1000-d)$.

The saving applies only to the complete physical list before compression. Charge the nominal singleton labels in the original order on all prefixes. Take the [seven simultaneous representatives](../half280T/README.md#simultaneous-ninths) of $(i,p)$ with the extrema taken separately in each test. The two positive margins contradict coverage.

## Verification

The [verifier](check.py) uses [integer weights](weights.gz) on 220 regional tests including 53 grouped tests. The minimum floor in units of $10^{-15}$ occurs in case `F` and is 4329600962 in both [fast](fast.txt) and [signed](signed.txt) arithmetic. The [audit](audit.txt) checks 625 assignments of digits and lifts after normalization, 62,944 projected residues, all 81 simultaneous positions of the ninths, physical and rank profiles and the grouped prices.

Use the [same external inputs and compiled evaluators](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
~~~
