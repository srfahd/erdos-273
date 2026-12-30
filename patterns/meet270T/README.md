# The digit of 270 when it lies with 42

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and placements of the comparison at 280](../moreRightT/README.md#conditional-theorem). Thus the geometry is `555T`, the orientation is `111`, the witness sets are `023` and `0123`, and 270 lies in the progression $R_1$ of 42.

**The digit of 270 modulo 5 differs from the common digit of 70 and 210.** In particular it must be one of the three digits of 30, 40 and 100.

## Proof

Suppose 270 uses the common digit $G$ of [70 and 210](../allLeft/README.md). On the ninth $Y$ of 270 in region 1 the whole row $G$ is forbidden by 270. Both cells of the group at 70 and 210 lie in this row.

Use [the placement of 126](../force126T/README.md), odd residues at [420](../try023/README.md) and [280](../even280T/README.md), [the three placements forced by 270](../right270T/README.md) and [four further placements](../moreRightT/README.md). The mixed prices prescribe only parity at 112, 240, 250, 280 and 420 and region 1 at 126, 198, 270, 330, 378 and 396. Keep [the original mixed supports](../try023/README.md#proof) with 150 omitted on quarter 1 of region 0. Keep the original digits in region 1.

Normalize 126 to third zero. Let $i,p$ be the ninths of 270 and 378, and $r$ the quarter of 88. Interchanging quarters 0 and 2 preserves the hypotheses, so use $r=0,1,3$. For region $z$, binary eighth $q$ and ternary ninth $j$ the compulsory counts before marking are

```math
\begin{aligned}
1000a &=208+200[z=0]+40[q\text{ odd}]+200[q\bmod4=1]\\[1pt]
&\quad+200[z=0][q\text{ odd}]+40[z=0][q\bmod4\ne1]+200z[j=i],\\[1pt]
7b&=[q\text{ even}]+z(1+[3\mid j]+[j=p]),\\[1pt]
11c&=1+z+[q\bmod4=r].
\end{aligned}
```

Mark 70 at 7 and in region 1 also 210 at 7 and 330 at 11. Use [the joint comparison](../halves02/README.md#one-pair-and-additional-marks), grouping 70 and 210 in region 1 if $2\gamma_7/7\le1$. In region 0 on quarter 1 use [the shortening with one lift](../share100T/README.md#shortening-the-first-event), valid for any digit of 70 since $1000a=848$ there.

### A completely forbidden row

Only on $Y$ in tests with grouped prices, omit the two marks at 7 in the physical high and pure bounds and the physical mixed intersection credit. Keep the mark at 11. In the actual singleton selection the row has no available mass. Reserve the usual first suppression for the group, spending nothing extra on other targets. The bounds for the remaining events are thus still valid. For the grouped event use the empty set.

For the mixed comparison add the following credit to the credit computed with zero marks at 7, in [the notation of the event comparison](../six/events.md).
```math
w_1(a)(B_2-B_0).
```
Indeed, on the full physical list with actual individual length $A\ge a$, apply the initial interval comparison for $P^\ast$ with the grouped event absent. Restore the group on the comparison interval of length $w_1(A)$. At the compulsory inputs with no mixed terms between 7 and 11, the pair function $P$ is the sum of the two individual losses. By increasing differences the restoration increases $P^\ast$ by at least $(1-C)(B_2-B_0)$ throughout its interval. Since $w_1(A)\ge w_1(a)$, the resulting saving is at least $(1-C)w_1(a)(B_2-B_0)$ in addition to the ordinary mixed credit with two grouped marks. The latter exceeds the credit with zero marks by $Cw_1(a)(B_2-B_0)$. Their sum gives the formula.

The empty group is used only in the physical bound for the complete list. After restoration the interval has length at least $\gamma_5/25$, as required by the original grouped calculation on prefixes. No mixed prices change.

Apply [the simultaneous ninth comparison](../half280T/README.md#simultaneous-ninths), taking the extrema separately in each test over all seven representatives. All three margins are positive. This contradicts the assumed common digit.

Finally [the digit of 100](../other100T/README.md) is the fifth digit and gives $G$ equal to the digit of 60 under the present hypotheses. The digit of 270 also differs from 10, since otherwise 10 covers the whole class of 270, contradicting [the private point at 270](../right270T/README.md). This leaves 30, 40 and 100.

## Verification

The [verifier](check.py) uses [integer weights](weights.gz) on 331 regional tests including 75 grouped tests. The minimum floor in units of $10^{-15}$ occurs at `3` and is 7034714030 in [fast](fast.txt) and 7034714031 in [signed](signed.txt) arithmetic. The [audit](audit.txt) checks 94,416 projected residues, all 81 simultaneous positions of the ninths, physical and rank profiles and the two expressions for the additional credit.

Use the [same inputs and compiled evaluators](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
~~~
