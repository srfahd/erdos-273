# The digit of 60 is required at 70 and 210

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and placements of the comparison at 270](../proper270T/README.md#conditional-theorem). Thus the geometry is `555T` with orientation `111`, 150 in the progression $R_0$ of 30 and 210 in the progression $R_1$ of 42. The first witness set $A$ is proper.

**70 and 210 both agree with 60 modulo 5.** Consequently the class at 70 can have private points in region 0 only on the half of 28. No assumption on 600 is required.

## Setup

The [digit alternative](../proper270T/README.md#seven-domains) gives a common digit $G$ of 70 and 210 modulo 5 equal to the digit of 60 or 100. Suppose it is the digit of 100, hence also that of 150. The [witness on quarter 1](../locate270T/quarter.md) gives distinct lifts of this digit at 100 and 150. The rows at 10, 30, 40 and 60 occupy the four other digits.

Use [240](../place240V/README.md), [270](../proper270T/README.md) and [420](../full420/README.md) in the two regions, [250](../place250V/README.md) and [280](../place280V/README.md) odd, and [330](../place330V/README.md) and [378](../place378V/README.md) in region 1. In transformed coordinates use residues 0 or 4 modulo 6 for the two regions and even parity for odd original residues.

The first two fields of a tag are $A$ and the quarter $r$ of 88 from the [seven domains](../batch111/README.md#seven-domains). Prescribe $2r$ modulo 8 at 88. Use the [four comparisons](../place240V/README.md#proof) for 270 as the third field. The mixed prices prescribe only its region. For the physical counts put 126 on third zero in region 1 and take these representatives.

| Field | Region of 270 | Ninth | Digit at 5 |
|---|---:|---:|---|
| D | 0 | 0 | One of 10, 30, 40, 60 |
| F | 0 | 0 | $G$ |
| B | 1 | 0 | Any |
| C | 1 | 1 | Any |

For $r\ne3$ the final field `x` leaves 420 free in the two regions. For $r=3$ start the field with two bits $vh$, the region and half of 420, imposing residues $4v$ modulo 6 and $2h$ modulo 4. Only for `10` is a further distinction needed.

* For `013`, append `e` for even or absent 112, or its eighth $i=0,1,2,3$ on the odd parity, prescribing $2i$ modulo 16. The exchange of the two eighths inside each quarter gives these representatives.
* For `012` in F, append the quarter $i=0,1,3$ of 280, prescribing $2i$ modulo 8. Quarters 0 and 2 can be interchanged since $r=3$ and both are retained.

The permutations transport all finer binary addresses and preserve the specified halves. There are 20 comparisons for $r\ne3$ and $18+32$ more for $r=3$.

## Physical comparison

Use the [retained support](../sixQuarters/README.md#three-quarters-in-a-mixed-test) of 150 on $A$ in region 0 and retain all of 210 in region 1. The failing first test reassigns positions only on the missing quarter in region 0. Start with the [lengths and reductions on the ninth of 270](../place240V/README.md#overlaps-on-the-ninth-of-270). For a binary eighth $t$, ternary ninth $j$ and region $z$ put $q=t\bmod4$. Write $Y$ for membership in the region and ninth of 270 and $k$ for the ninth of 378 in region 1. Let $I$ count 112 on its prescribed eighth when given. The nominal lengths are
```math
\begin{aligned}
1000a &=208+200[z=0]+40[t\text{ odd}]+200[q=1]\\[1pt]
 &\quad+200[z=0][t\text{ odd}]+40[z=0][q\in A]+200[Y],\\[1pt]
7b&=\min\{4,[t\text{ even}]+z(1+[3\mid j]+[j=k])+I\},\\[1pt]
11c&=1+z+[q=r].
\end{aligned}
```

Mark 330 in region 1. Start the marks at 7 with 70, and with 210 in region 1. Add 420 on its given region and half and 280 on its given quarter in both regions, only when specified. Retain at most $6-7b$ marks at 7, keeping 70 and 210 first. Use the [bounds with additional marks](../halves02/README.md#one-pair-and-additional-marks), grouping 70 and 210 in region 1 when $2\gamma_7/7\le1$.

### Combining the two savings

On $Y$ in D, quarter 1, the row of 270 duplicates another row. Remove one copy, reducing 1088 to 888 thousandths. On $Y$ in F and in a retained quarter other than 1, 270 covers the lift at 150 and also that of 100 when active. Delete those lifts, reducing 648 to 608 on an even quarter or 888 to 808 on quarter 3. Use no other deletions. In particular there is no further adjustment on the missing quarter.

Write $s$ for the deleted length in thousandths and $u=1000a-s$. Apply [the shortened first event](../share100T/README.md#shortening-the-first-event) using $u/1000$ in every physical formula. The number of forbidden lifts of $G$ used in that argument is

* $1+[t\text{ odd}]$ in the retained quarters in region 0,
* zero in the missing quarter in region 0,
* $[t\text{ odd}]$ on grouped tests of region 1, with no shortening on ordinary tests there.

In F the deleted lifts **remain forbidden by the row of 270 itself**. Thus these counts apply to the shortened physical list. In D deleting a duplicate row also leaves the forbidden set unchanged. On the reassigned fibres we use no digit information on 70.

For precision, compare the complete physical list before sorting. On the shortened list use the intersection credit and restore the shortened event to its ordinary assigned width as in [the first event calculation](../share100T/README.md#shortening-the-first-event). The mixed prefix charges still include all nominal labels. To restore the deleted singleton labels, every ordinary assigned width is nondecreasing in the singleton length, so the pair comparison cannot decrease. By [convexity of the singleton charge](../row270T/README.md#counting-the-duplicated-row-once) add
```math
\frac{(u+s-d)_+-(u-d)_+}{1000-d}
```
at cap $d/1000$ on 5. Count the ordinary singleton excess only on $u$. Retain the usual high and pure bounds of the shortened event throughout, without any further reduction for $u>800$.

For each test take separate upper bounds for high and pure terms and the lower bound for credit over $k=0,1,2$. In B and C also include $k=3$ and $k=4$ respectively for a different ninth in the same third as 270. The representatives follow by permuting thirds and then ninths within thirds. The sorted bands at 5 are independent of $k$.

Every comparison is positive. This excludes the digit of 100, proving the digit assertion. The trace of 70 in region 0 on the half of 60 is then contained in 60, proving the consequence for private points.

## Verification

The [verifier](check.py) uses [integer weights](weights.gz) on 5,675 regional tests, 1,606 grouped. The minimum normalized floor is 72,095,214 in units of $10^{-15}$ at `013-2-D-x` for both [fast](fast.txt) and [signed](signed.txt) arithmetic. The [audit](audit.txt) checks 2,203,040 projected residues, reconstructs the physical deletions and the shortened event, checks all nine possible positions of 378 after normalizing 270, and verifies the averaged and grouped prices.

Use the [external inputs and compiled evaluators](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
~~~
