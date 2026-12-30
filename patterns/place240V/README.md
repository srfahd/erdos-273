# A class at 240 in one of the two regions for proper first witness sets

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and estimates for the twelve pairs](../trim88/README.md#conditional-theorem), the word `0100100`, [geometry `555T`](../loss0100/README.md#geometry) and orientation `111`. Suppose 150 lies in the progression $R_0$ of 30 and 210 in the progression $R_1$ of 42 modulo 6. Suppose the first set $A$ of [witnessing quarters](../liftR1/README.md#two-tests-on-the-same-grid) is proper.

**The class at 240 lies in $R_0$ or $R_1$.**

## Proof

Suppose 240 lies outside both regions. This test includes absence by assigning a nominal exterior address. The [pair restrictions](../batch111/README.md#nine-exclusions) put 270 in the union of the two regions and give 280 odd. The [joint restrictions](../joint111/README.md#conditional-theorem) give 250 odd, both 330 and 378 in region 1, and 336 in the union. Also [420 lies in the union](../full420/README.md).

Use the [seven choices](../batch111/README.md#seven-domains) of $A$ and the quarter $r$ of 88. In transformed addresses take 88 at residue $2r$ modulo 8, 250 and 280 even, 240 outside residues 0 and 4 modulo 6, 330 and 378 at residue 4 modulo 6 and 336 and 420 at either 0 or 4 modulo 6. Use four comparisons for each choice. The only extra address restriction in the mixed prices is residue $4p$ modulo 6 at 270 for the indicated region $p$.

| Tag | $p$ | Ninth $y$ of 270 | Digit of 270 at 5 |
|---|---:|---:|---|
| D | 0 | 0 | One of 10, 30, 40, 60 |
| F | 0 | 0 | That of 100 and 150 |
| B | 1 | 0 | Any |
| C | 1 | 1 | Any |

The [first witness in quarter 1](../locate270T/quarter.md) gives four distinct rows from 10, 30, 40 and 60, and distinct lifts from 100 and 150 on the fifth row. This exhausts the digits. Put 126 on third zero of region 1. In B and C the third of 270 agrees or disagrees with that of 126 respectively. The other contributing positions in region 0 have no dependence on the ternary ninth.

### Comparison on the physical fibres

Use [the retained support of 150](../sixQuarters/README.md#three-quarters-in-a-mixed-test) on $A$ and leave 210 unchanged. In a region $z$ with binary eighth $t$ and ternary ninth $j$, let $q=t\bmod 4$. Write $k$ for the ninth of 378 in region 1 and $Y$ for $z=p$, $j=y$. The nominal compulsory lengths at 5, 7 and 11 before marking are
```math
\begin{aligned}
1000a &=208+200[z=0]+40[t\text{ odd}]+200[q=1]\\[1pt]
 &\quad+200[z=0][t\text{ odd}]+40[z=0][q\in A]+200[Y],\\[1pt]
7b&=[t\text{ even}]+z(1+[3\mid j]+[j=k]),\qquad
11c=1+z+[q=r].
\end{aligned}
```
Mark 70 throughout, and 210 and 330 in region 1. Use [the physical bounds for one pair and additional marks](../halves02/README.md#one-pair-and-additional-marks), grouping 70 and 210 on [their common digit](../allLeft/README.md) in region 1 when $2\gamma_7/7\le1$. No mark is used for 280 or 420.

### Overlaps on the ninth of 270

The following changes are confined to $Y$ in D and F, on quarters in $A$. Use the actual positions on those fibres. They have not been reassigned by the failing first test.

* In D on quarter 1 the row of 270 repeats a compulsory row. Drop one copy, reducing the nominal length in thousandths from 1088 to 888.
* In F on quarters of $A$ other than 1 the row of 270 covers the lift of 150. It also covers 100 when active there. Drop those lifts, reducing 648 to 608 on an even quarter or 888 to 808 on quarter 3.
* In F on quarter 1 retain the entire nominal length 1088. On the quarter outside $A$ use only the ordinary omission of 150 in region 0, without any further deletion.

Let $s$ be the reduction in thousandths, zero elsewhere, and $u=1000a-s$. Apply the [duplicate row comparison](../row270T/README.md#counting-the-duplicated-row-once). It applies unchanged to a lift contained in a row since deleting it also preserves the physical forbidden set. Use $u/1000$ in all physical bounds, including the discount at 5, the suppression widths and the intersection credit. Keep all nominal positions and lengths on mixed prefixes. At cap $d/1000$ the additional singleton credit relative to the shortened list is at least
```math
\frac{(u+s-d)_+-(u-d)_+}{1000-d}.
```
Indeed the complete list has at least $u/1000$ after removal. Convexity of the positive part gives the displayed difference, and restoring the removed length in the comparison intervals only increases the suppressed widths. Add the ordinary singleton excess $`(u-1000)_+/(1000-d)`$ only on the shortened list. Thus the credit of 200 in D on quarter 1 replaces the excess of 88 there.

Use the [selected mass bound](../left112T/README.md#a-smaller-pure-coefficient-and-a-zero-measure) before sorting. On $u=1088$ the five rows cover all digits. Set every high and pure term to zero. On $800<u<1000$ the effective lengths are 808, 848 or 888. These fibres have no compulsory column at 7, no mark at 11 and only the mark of 70 at 7. Its enlarged event fills the selected measure, whose mass is at most $(1000-u)/(1000-d)$. Multiply the ordinary pure coefficient by $(1000-u)/200$ and retain the high coefficients.

For D and F take $k=0,1,2$ in region 1. In B and C add $k=y+3$ for a different ninth of the same third as 270. These choices cover all possibilities by permuting ninths within each third. The sorted discounts at 5 are independent of $k$. Take separate upper bounds for the high and pure terms and the lower bound for credit over these choices. The 28 positive margins exclude every exterior address of 240.

## Verification

The [verifier](check.py) uses [integer weights](weights.gz) on 2,275 regional tests, 776 grouped. The minimum floor in units of $10^{-15}$ occurs at `013-3-F` and is 4,942,603,845 [fast](fast.txt) and 4,942,603,846 [signed](signed.txt). The [audit](audit.py) checks 881,216 projected residues, reconstructs the overlaps by deleting labels on the physical grid, checks the sorted bounds over all nine positions of 378 for each normalized position of 270 and verifies the averaged and grouped prices. See [the audit transcript](audit.txt).

Follow [the input and build instructions](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
~~~
