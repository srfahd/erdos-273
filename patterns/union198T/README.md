# The common third of 198 and 396

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and placements used to locate 462 and 336](../alsoRightT/README.md#conditional-theorem). In particular we are in `555T` with orientation `111` and witness sets `023` and `0123`. The progression $R_0$ contains 30 and 150, and $R_1$ contains 42, 210 and 270.

**The residues of 198 and 396 agree modulo 9 and differ modulo 11.** There is no assumption on the digit of 270 modulo 5.

## Proof

Use [the placement of 126](../force126T/README.md), odd residues at [420](../try023/README.md) and [280](../even280T/README.md), [the three placements forced by 270](../right270T/README.md), [four further placements](../moreRightT/README.md) and [the placements of 462 and 336](../alsoRightT/README.md). In transformed coordinates use even parity for 112, 240, 250, 280 and 420 and region 1 at 126, 198, 270, 330, 336, 378, 396 and 462. Keep [the original mixed supports](../try023/README.md#proof) with 150 omitted on quarter 1 of region 0.

Write $r$ for the quarter of 88 and $h$ for the half of 396. Prescribe $2r$ modulo 8 at 88 and $2h$ modulo 4 at 396 in transformed coordinates. Interchanging quarters 0 and 2 preserves the hypotheses, so use $r=0,1,3$ with either half $h=0,1$. The two digits of a tag are $r,h$ in that order.

Suppose 198 and 396 occupy different thirds of region 1. In a test lying entirely within half $h$ of this region, both labels are compulsory. Their third supports are disjoint, and each covers the entire binary width of the test on its own third. Both impose one individual requirement at 11.

### Combining disjoint ternary supports

Replace the two labels in this test by a single indicator on the union of their supports. On each active fibre use the requirement belonging to the original label there. Its residue at 11 may vary with the fibre. The physical restriction is unchanged, and the low comparison on each fibre uses only the type and multiplicity. There is no change to the original covering system.

For the mixed comparison this replacement is made **before** telescoping on subsets. The new indicator has the same low type and binary width as 198 in the test. Its ternary width is two thirds. The [initial interval comparison](../rederive339/README.md#compression-and-one-hand-calculation) applies since after binary compression that binary width is constant on every occupied row. The individual ternary supports of the two original labels no longer enter this comparison. Give the indicator the index 198 and move 396 to the end of the price order with charge zero. This is legitimate in the aggregation of test prices since 198 is compulsory and its projected address meets this test. Use the original list in tests outside region 1 and in tests not contained in half $h$.

Here is the strip calculation, also given for the later case of a disjoint third and ninth. The union occupies the first 27 of 81 ternary rows and a fraction $1/D$ of the next 54. For two thirds $D=2$, and for four ninths $D=6$. Write $H_0,H_1$ for the usual mixed discounts at rank zero of 5 on the inner and outer strips respectively, at any fixed binary band.

In region 1 only 270 distinguishes one ninth at 5. After [sorting the physical discounts](../ninth555T/README.md#compression-and-verification), eight ninths have the minimum discount $H_0$ and the ninth remaining has discount at least $H_0$. Thus the first $54/D$ rows of the outer strip have discount $H_0$. Its remainder has mean discount
```math
H_*=(D H_1-H_0)/(D-1).
```
At any fixed binary rank all other mixed indicators are constant throughout the outer strip. Keep the inner discount $H_0$ throughout. On the outer strip the indicator is present on the first piece, absent on the second. Hence for **every** mixed prefix, and therefore for every increment, use the average
```math
\frac{1}{D} P(1;H_0) + \frac{D-1}{D} P(2;H_*),
```
where the first argument is the indicator's ternary depth and the second is the outer discount. Use the same price order in both terms. The discount has to be split too, since the combined indicator is coprime to 5. Round the resulting average upward. In the grouped comparison the group at 70 and 210 is unchanged throughout the test.

### Physical bounds

Normalize 126 to third zero. Let $i,p$ be the ninths of 270 and 378 respectively. Before marking use region $z$, binary eighth $q$ and ternary ninth $j$ and count
```math
\begin{aligned}
1000a &=208+200[z=0]+40[q\text{ odd}]+200[q\bmod4=1]\\[1pt]
&\quad+200[z=0][q\text{ odd}]+40[z=0][q\bmod4\ne1]+200z[j=i],\\[1pt]
7b&=[q\text{ even}]+z(1+[3\mid j]+[j=p]),\\[1pt]
11c&=1+z+[q\bmod4=r].
\end{aligned}
```
The lengths omit both individual contributions from 198 and 396 at 11. Mark 70 throughout, and 210 and 330 in region 1. Use [the joint comparison](../halves02/README.md#one-pair-and-additional-marks), grouping 70 and 210 in region 1 when $2\gamma_7/7\le1$. Use [the seven simultaneous representatives](../half280T/README.md#simultaneous-ninths) of the two ninths with the extrema taken separately in each test. The mixed bands at 5 are independent of their choice.

All six margins are positive. Thus the two labels use the same third. If they also agreed at 11, then 198 would contain 396 since both have odd residues and $198=2\cdot9\cdot11$. This contradicts [the private point at 396](../moreRightT/README.md).

## Verification

The [verifier](check.py) uses [integer weights](weights.gz) on 519 regional tests including 80 grouped tests. The minimum floor in units of $10^{-15}$ occurs at `31` and is 5978079019 in both [fast](fast.txt) and [signed](signed.txt) arithmetic. The [audit](audit.txt) checks 188,832 projected residues, all 81 simultaneous positions of the ninths and 27 distinct combined pricing requests. Splitting the outer strip directly before rounding gives 13,467 identical increments and 492 for which the verifier rounds up by one further unit.

Use the [same external inputs and compiled evaluators](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
~~~
