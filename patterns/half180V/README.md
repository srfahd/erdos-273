# A necessary class at 180 and a restriction on its half

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame for the twelve pairs represented by (10,6)](../trim88/README.md#conditional-theorem) and [the external estimates of Sergio Pérez](../high389/README.md). Work in word `0100100`, [geometry `555T`](../loss0100/README.md#geometry), orientation `111`, with 150 in the progression $R_0$ of 30 and 210 in the progression $R_1$ of 42 modulo 6. Write $A$ for the [first set of witnessing quarters](../liftR1/README.md#two-tests-on-the-same-grid).

**If $A$ is proper, 180 occurs. If it lies in $R_0$, it agrees with 28 modulo 4.** This applies in both possible regions of 270.

**If 180 is absent, $A$ is full and in each of quarters 1 and 3 first witnesses occur in at least two distinct ternary thirds of $R_0$.** Here the quarters are the four odd classes modulo 8, numbered so that 40 occupies quarter 1 and 28 the even-numbered quarters. A third inside $R_0$ is one class modulo 18 there.

## Excluding one half

Assume $A$ is proper and suppose 180 occurs in $R_0$ on the half of 60. Use [the simultaneous placement theorem](../proper111/README.md#conditional-theorem), including the common digit of 70, 210 and 60 at 5. Take its seven domains of $A$ and the quarter $r$ of 88. In transformed addresses use residue 6 modulo 12 at 180 and $2r$ modulo 8 at 88. The other mixed restrictions beyond the frame are as follows.

| Labels | Transformed residues |
|---|---|
|112, 280|0 modulo 4|
|250|0 modulo 2|
|198, 330, 378, 396, 462|4 modulo 6|
|240|0 or 4 modulo 6|
|336|0 or 4 modulo 12|
|420|0, 4 or 10 modulo 12|
|600|0, 6 or 10 modulo 12|

Use three cases in each domain. Prescribe only the region of 270 in the mixed prices, residue 0 or 4 modulo 6. The ternary positions in the table are used in the physical counts.

| Tag | Region of 270 | Ninth of 270 | Third of 180 in region 0 |
|---|---|---:|---:|
| `S` | 0 | 0 | 0 |
| `T` | 0 | 0 | 1 |
| `R` | 1 | 0 or 1 | 0 |

In region 0 the third of 180 either contains the ninth of 270 or misses it when both are there. Permuting thirds and then ninths within thirds gives the representatives shown. In region 1 put 126 on third 0. For `S` and `T` take the ninth of 378 to be 0, 1 or 2. In `R` put 270 on ninth $y=0,1$ according as its third agrees with that of 126 or differs. Then put 378 on ninth $v=0,1,2,y+3$, covering in particular coincidence with 270 and a different ninth of the same third. Take upper bounds for high and pure terms and lower bounds for the credit over these choices. The sorted bands at 5 are independent of this choice since the entire contribution of 270 in region 1 moves with its ninth.

When $r=3$ split `T` into `T0` and `T2`. Use the specified eighth $h=0,2$ of 112 in the mixed prices (residue $2h$ modulo 16) and in both regions physically. Indeed 112 occupies an even quarter. Swapping the two children of each quarter with all their descendants preserves the other restrictions. This gives $7\cdot3+2=23$ comparisons.

## Physical counts

Apply [the mixed support rule for 70 and 150](../proper270T/README.md#when-the-common-digit-is-the-digit-of-60). In region 0 retain 150 on $A$ and omit 70 on odd quarters in $A$, where 60 covers it. On the missing quarter use the reassignment omitting 150 and keep 70. In region 1 keep 70, 210 and 330 and use [the usual pair rule](../halves02/README.md#one-pair-and-additional-marks). Use no extra mark for 280, 420 or 462.

For region $z$, binary eighth $t$, ternary ninth $j$ and quarter $q=t\bmod 4$, let $I_{180}$ and $I_{270}$ indicate the supports in the table, with 180 restricted to odd $t$ in region 0. Let $I_{112}$ indicate $t=h$ in `T0` or `T2` and be zero in the other cases. The lengths before marks are
```math
\begin{aligned}
1000a &=208+200[z=0]+40[t\text{ odd}]+200[q=1]\\[1pt]
 &\quad+200[z=0][t\text{ odd}]+40[z=0][q\in A]+200I_{180}+200I_{270},\\[1pt]
7b &=\min(4,[t\text{ even}]+z(1+[3\mid j]+[j=v])+I_{112}),\\[1pt]
11c &=1+z+[q=r].
\end{aligned}
```
As in [the placement of 600](../right600V/README.md#proof) retaining at most four compulsory singletons at 7 leaves room for the two marks in region 1.

When $800<1000a<1000$, the only possibilities are 848 and 888. There is no compulsory singleton at 7 and at most one mark there, with no mark at 11. Multiply the pure term by $(1000-1000a)/200$ by [the selected mass bound](../left112T/README.md#a-smaller-pure-coefficient-and-a-zero-measure).

When $1000a$ is 1048, 1088 or 1288, at least five rows are available. They may be assigned locally to the five distinct digits, including on the missing quarter. Use [zero selected mass and the excess of the singleton loss](../rows180/README.md#the-physical-lengths). Keep the capped discount at 5 for mixed prices, set high and pure terms to zero and add credit $(1000a-1000)/(1000-d)$ at cap $d/1000$. This proof does not need any coincidence of the actual digits of 180 and 270. All 23 margins are positive, excluding the stated half.

## Insertion and private points

Take a cover without 180 under the other hypotheses of the theorem, with no assumption on $A$. Use a common partition into fibres modulo $2^a3^b$ fine enough for the classes before and after the insertion, in particular with $b\ge2$. Refining further just repeats the test on identical grids. Insert 180 on the half of 60 in $R_0$ with any prescribed third there. This is possible since $180=4\cdot9\cdot5$ and 181 is prime. All the frame and orientation data in the hypotheses are unchanged.

In the first grid test an extra type 5 row can only remove witnesses. It leaves the residual grid of the fixed labels unchanged while increasing the row allowance. In fact there is no witness anywhere on its support. Use the original positions of the other grid labels and assign the new row to the digit of 150, which allows the lift of 150 to be omitted. This is a choice inside the test, so the actual new row may have any digit.

The new cover must have full $A$ by the exclusion just proved. Thus the original cover already had full $A$. If all witnesses in quarter 1 or in quarter 3 were confined to one third, choosing that third would remove every witness in that quarter. This proves both conclusions about absence.

It follows that in a cover with proper $A$, a redundant 180 could occur **only** in region 0 on the half of 28, with $A$ equal to `013` up to symmetry. Indeed deleting a redundant 180 must restore the missing quarter, and only the quarters on its support can be affected. In that exceptional case the two odd quarters already have witnesses in at least two thirds each. In the deleted cover all witnesses in the formerly missing quarter must be in the third of 180. This reasoning alone still permits redundancy in that case. The [full omission argument](../absent180V/README.md#conditional-theorem) excludes it independently in every orientation of this geometry.

Conversely a class at 180 in region 0 on the half of 60 forces full $A$. In quarter 1 its third has no witness since five type 5 rows are active. In quarter 3 a witness on that third would require the digit of 40 at 180. Indeed on a [first witnessing fibre](../liftR1/README.md#private-columns-in-the-progression-of-30) the rows of 10, 30, 60 and 180 are distinct and avoid the common digit of 100 and 150. The [witness in quarter 1](../locate270T/quarter.md#existence-of-the-fibre) identifies the remaining digit as that of 40.

## Verification

The [verifier](check.py) uses [integer weights](weights.gz) in 2,449 regional tests including 628 grouped tests. The smallest lower bound in [fast](fast.txt) and [signed](signed.txt) arithmetic is 573,372,926 in units of $10^{-15}$ in `013-3-T2`. The [audit](audit.py) checks 723,856 projected residues, reconstructs the physical counts directly from 42,192 positions, checks the sorted bounds over all ninths of 378 for the normalized positions of 270, and verifies the grouped and averaged prices. See [the audit transcript](audit.txt).

Follow [the input and build instructions](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
~~~
