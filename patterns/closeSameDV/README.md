# Separating the two eighths in the last case

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and hypotheses of the comparison at 39 moduli](../markSmall60V/README.md#conditional-theorem). In particular 250 is absent or has even residue. The case `0DS2` of the [twelve initial comparisons](../same112DV/README.md#twelve-comparisons) is impossible.

In this case 88 is in quarter 0, the classes at 112 and 336 occupy eighth 2, and 270 is in the progression $R_0$ of 30 modulo 6 with the digit of 40 or 60. Let $R_1$ be the progression of 42.

## One comparison for 198 and 462

Use the physical coefficients and permitted addresses of the initial comparison `0DS2`. Retain the [original 39 restrictions](../markSmall60V/support.txt) and the restriction on the eighth of 336. Use [one new integer list](pair.gz) in the [simultaneous inequality](../fiveFV/README.md#one-inequality) to force both 198 and 462 into $R_1$. For each label take the difference between its current maximum and the maximum over its currently permitted transformed addresses outside residue 4 modulo 6. The smaller gain plus the base and credit is positive. Both absences are covered by this argument since a nominal forbidden placement is available at nonnegative price.

## Four final comparisons

Use the [76 additional restrictions](../same112DV/supportD.txt) obtained in the negative initial comparison `0DS2`. These use divisors of 48. In particular none needs a ternary digit beyond the region. All binary positions are kept in the same normalization as in that initial comparison.

Let $p$ be the third of 198 in $R_1$ and $q$ the quarter of 280. Place 126 on third 0 of $R_1$ as before. In $R_1$ exchange thirds 1 and 2 as needed, transporting their descendants. This leaves 270 unchanged in $R_0$, and the restrictions just used are preserved. Thus $p=0,1$. Since 280 lies on the half of 28, $q=0,2$. Tags `pq` give these two coordinates. Require transformed residue $2q$ modulo 8 at 280 and 4 modulo 6 at 198 and 462.

Increase the individual count $c$ at 11 by one on third $p$ of $R_1$, for 198. Keep the singleton deletion of 270 in the quarter of 40 on the ninth of 270 and the [clipping procedure](../small280V/README.md#clipping-on-quarter-1-of-region-0) there. Mixed prices and the other individual counts are unchanged, including the contribution of 336 to the count $b$ at 7 on eighth 2 of $R_1$.

For high and pure terms use [the simultaneous marks](../markRightFV/README.md#additional-marks-at-7-and-11) and [the rectangle of 462](../markRightFV/README.md#the-rectangle-of-462) with the following inputs. The earlier argument for these formulas is local in a physical cell. It uses only the individual counts, the stated events and their widths.

* In $R_0$ off quarter $q$ keep the initial coefficients. In quarter $q$ mark 70, then 280 at 7. There is no mark at 11 or rectangle term in $R_0$.
* In $R_1$ use the two marks at 7 for 70 and 210 on their common digit modulo 5, then 280 only on quarter $q$. Mark 330 at 11 throughout, with the rectangle from 462. Keep 420 unmarked in both regions.
* Use $T=W_1$ and $W_2$ in the notation of the simultaneous marks. There is no lift reduction on the common digit of 60. Where these formulas are used, $a\le640$ in thousandths, and $b\le5$. Use $g=\min(1+z,6-b)$ and $n=\min([t\bmod4=q],6-b-g)$, where $z$ is the region and $t$ the binary sixteenth. Thus when $b=5$ in region 1 only one target contributes to the high and pure correction. Both targets remain grouped in the mixed prices.

All four margins are positive. This excludes `0DS2` and completes the [separation proof](../same112DV/README.md).

## Verification

First regenerate [both support tables](../same112DV/README.md#verification) used by this argument. The [first comparison](pair.py) uses 96 regional tests and gives 18281377666 in both [fast](pair-fast.txt) and [signed](pair-signed.txt) arithmetic. The [final verifier](check.py) uses [four lists](weights.gz) over a further 513 tests. Its smallest margin occurs in `10` and equals 437056896 in [fast mode](fast.txt) and 437056897 in [signed mode](signed.txt). All floors are in units of $10^{-15}$. The [physical audit](audit.py) checks [157,360 projected residues and 9,882 physical cells](audit.txt) with multiplicity and recovers both gains from the 660 full residues of 198 and 462. A [literal integration](review.py) checks [8,272 prices](review.txt) on the sixteen clipped tests of the two stages.

Use [the external files and evaluators](../grouped40V/README.md#verification) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu pair.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "pair-$mode.txt" -
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
