# Distinct digits in 111 force 270 into the progression of 30

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the hypotheses of the quarter theorem](../quarterDistinctV/README.md#conditional-theorem). In particular we are in word `0100100`, geometry `555T`, orientation `111`, with 150 in the progression $R_0$ of 30, 210 in the progression $R_1$ of 42 and distinct digits of 70 and 210 modulo 5.

**Then 270 lies in $R_0$.**

## Cases

By [the odd placement](../unionOdd/README.md) it suffices to exclude 270 in $R_1$. Suppose it lies there. Use [the five distinct digits](../private32V/README.md#conditional-theorem) $10,30,40,60,F$ at 5, where $F$ is shared by 100 and 150. By [the location of 70](../cut40V/README.md#conditional-theorem), 70 uses digit 60 and 210 uses digit 30 or $F$. The private point of 270 rules out digit 10.

Use [the positions and physical counts of the quarter theorem](../quarterDistinctV/README.md#proof). Put 88 in quarter 3 and 112 in eighth 0. Put 126 on third 0 in region 1. In cases `B` and `C` put 270 on ninth 0 and 1 respectively according as its third agrees with 126 or differs. Append the following suffixes in each case.

| Suffix | Digit of 270 | Extra condition |
|---|---|---|
| `D` | 40 | None |
| `R` | 60 or 30 | If 30 then 210 uses 30 |
| `L` | $F$ | None |
| `F` | 30 | 210 uses $F$ |

In both `L` and `F` add `i` or `o` according as 352 is in quarter 3 or outside, including absence in `o`. As in [the earlier subdivision](../n5LeftV/README.md#seven-comparisons), in `i` transport 352 to sixteenth 3, impose transformed residue 6 modulo 16 in projections and add $1/11$ to its physical cells in both large regions. In `o` exclude transformed residue 6 modulo 8 and use no contribution to the physical counts from 352.

Finally in `Fi` append the eighth of 336. This belongs to the half of 28. Interchanging eighths 2 and 6 preserves 112, 88, 352 and all other fixed positions, leaving representatives 0, 2 and 4. In these cases only, impose that eighth for 336 in region 1 and add $1/7$ there to the physical count. Transport all unspecified finer positions along with the changes. Thus there are eight suffixes for each of `B` and `C`.

## Physical changes

Write $a,b,c$ for compulsory individual lengths on the axes 5, 7 and 11 before marking 70 or 210, and $d/1000$ for the cap at 5. All tests in region 0 lie within a half, with $d\le448$. Every test in region 1 has $d=208$. Write $v=\gamma_5/5$, $U=1-H_5(a)$, and $T$ for the upper length of the marked event at 5.

### Region 0

* On the half of 28 use the ordinary single mark of 70 with $T=v$, since $1000a=448\ge d$.
* On the other half, 60 covers the entire trace of 70 because its digit at 5 is the digit of 70. Omit 70 there and take $T=0$. Each such test prices 70 last in its mixed order. Dropping this last increment therefore leaves all other charges unchanged.
* In quarter 1 the selected mass is at most $112/(1000-d)$ since $1000a=888$. There is no mark there. Multiply the ordinary pure coefficient by $112/200$ as in [the selected mass bound](../left112T/README.md#a-smaller-pure-coefficient-and-a-zero-measure).

### Region 1

Use the [enlarged union of 70 and 210](../other0100/README.md#enlarged-union-in-region-1) with the following changes. Write $Y$ for the ninth of 270.

* In `D` the row of 270 duplicates 40 on quarter 1 of $Y$. In `L` it covers the lift of 100 on both odd quarters of $Y$. On these cells reduce $1000a$ by $s=200$ and $40$, respectively. Elsewhere set $s=0$. Apply [the duplicate comparison](../place240V/README.md#overlaps-on-the-ninth-of-270) using this reduced length in all physical bounds, keeping the complete nominal list in mixed prefixes. Since even the reduced length in thousandths is at least $d$, the credit is $s/(1000-d)$ on each such cell. Each sixteenth of a ninth has measure $1/864$ in the full space. Use the usual $T=\min(U,2v)$.
* In `R`, one of the marked digits is covered by 270 on $Y$. Use $T=v$ on $Y$ and $T=\min(U,2v)$ elsewhere.
* In `F`, 100 excludes one lift of the digit of 210 on the half opposite to 28. At most nine lifts modulo 25 remain for the union there, each of mass at most $\gamma_5/25$. Take $T=\min(U,9v/5)$ on that half and $T=\min(U,2v)$ on the half of 28.

In every case $v\le T\le U$. The marked union contains at most one extra requirement at 7 for each point of the 5-axis since the digits are distinct. Its mass is bounded by $T$. Enlarge it to mass $\min(m,T)$ for selected singleton mass $m$, so the mass outside is at most $U-T$. Use the [high and pure coefficients](../union126/README.md#proof) with this $T$.

The [mixed union price](../unionR1L/README.md#union-in-region-1) uses the ordinary compulsory target throughout the positive ranks of 5. At rank zero sort the products with coefficients $T-v$ and $U-T$ **separately**. As in [the sorting across ninths](../union250/README.md#the-union-across-ninths) larger coefficients go first on the binary axis and then on the ternary axis. The eight ordinary ninths agree, and neither coefficient increases in $Y$. For `R` this last fact follows because $U$ drops by exactly $v$ on $Y$, and $T$ drops by at most $v$. Indeed $208\le1000a\le648$ and the cap is 208 in thousandths. In the other cases at each binary position $T$ is the minimum of $U$ and a fixed bound, so both coefficients are nondecreasing functions of $U$. Thus one can keep the ordinary values for the inner three ninths and average over the outer six.

All sixteen comparisons are positive after the indicated credits. This proves the claim.

## Verification

The [verifier](check.py) uses eight weight lists, recomputing the prices for both ninths. The [audit](audit.txt) checks 36,864 placements, 503,552 projected residues and 34,092 physical cells with multiplicity. There are 2,100 regional tests. Both minimum normalized floors, in units of $10^{-15}$, occur in `BR`. They are 1510423881 in [fast mode](fast.txt) and 1510423885 in [signed mode](signed.txt).

With [the same external inputs and evaluators](../batchDistinctV/README.md#verification), run in this directory with assertions enabled.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
