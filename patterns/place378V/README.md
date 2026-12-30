# A private point at 378 in the progression of 42 for proper first witness sets

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and placements of the comparison at 280](../place280V/README.md#conditional-theorem). Thus the geometry is `555T` with orientation `111`, 150 in the progression $R_0$ of 30 and 210 in the progression $R_1$ of 42. The first witness set $A$ is proper.

**The class at 378 occurs in $R_1$ and has a private point there. Its residue modulo 7 differs from that of 42. If 378 and 126 agree modulo 9 they also differ modulo 7.**

## Proof

Suppose 378 is absent or outside $R_1$. Assign a nominal outside address in case of absence. The [pair exclusions](../batch111/README.md#nine-exclusions) put 270 in the union of the two regions. Use [odd 250](../place250V/README.md), [odd 280](../place280V/README.md) and [the location of 420](../full420/README.md). In transformed coordinates use a residue other than 4 modulo 6 at 378, even parity at 250 and 280, and either 0 or 4 modulo 6 at 420. In particular we need no placement at 240, 330, 336 or 600.

For each of the [seven choices](../batch111/README.md#seven-domains) of $A$ and the quarter $r$ of 88 use three comparisons. They are labelled by these two entries and a final letter. The transformed residue of 88 is $2r$ modulo 8. The only other new restriction in the mixed prices is that of 270 modulo 6.

* In D and F put 270 in region 0, with transformed residue 0 modulo 6. Normalize its ninth to zero. In D its digit at 5 is one of those of 10, 30, 40 and 60. In F it is the fifth digit, that of 100 and 150. The [witness in quarter 1](../locate270T/quarter.md) gives these five distinct digits and two distinct lifts of the last digit.
* In R put 270 in region 1, with transformed residue 4 modulo 6, without a digit restriction. Write $k$ for its ninth.

### Physical terms

Use [the retained support of 150](../sixQuarters/README.md#three-quarters-in-a-mixed-test) on $A$ and leave 210 unchanged. Put [126](../force126T/README.md) on third zero of region 1. In region $z$ with binary eighth $t$ and ternary ninth $j$, let $q=t\bmod4$. Write $Y$ for the event $z=0,j=0$ in D or F, and $z=1,j=k$ in R. The nominal individual lengths before marking are
```math
\begin{aligned}
1000a &=208+200[z=0]+40[t\text{ odd}]+200[q=1]\\[1pt]
&\quad+200[z=0][t\text{ odd}]+40[z=0][q\in A]+200[Y],\\[1pt]
7b&=[t\text{ even}]+z(1+[3\mid j]),\qquad 11c=1+z+[q=r].
\end{aligned}
```

Mark 70 throughout and 210 in region 1. Use [the physical bounds for one pair](../halves02/README.md#one-pair-and-additional-marks), grouping 70 and 210 on [their common digit](../allLeft/README.md) in region 1 when $2\gamma_7/7\le1$. There is no mark at 11.

Apply the [overlap argument on the ninth of 270](../place240V/README.md#overlaps-on-the-ninth-of-270) only on $Y$ in D and F. The changes use original positions in the retained quarters in region 0.

* In D on quarter 1 delete the repeated row, reducing 1088 to 888 thousandths.
* In F on a retained even quarter delete the lift of 150 covered by 270, reducing 648 to 608. On retained quarter 3 delete both the lift of 150 and that of 100, reducing 888 to 808.
* Make no further deletions. In particular, in F on quarter 1 all five rows occur. On the quarter outside $A$ in region 0 count the nominal lengths after the initial omission of 150 without using any digit coincidence.

If the reduction is $s$ and $u=1000a-s$, use $u$ in the physical bounds and retain the nominal positions on mixed prefixes. At cap $d/1000$ add the singleton correction
```math
\frac{(u+s-d)_+-(u-d)_+}{1000-d}
```
to the credit computed on the reduced list. Thus the usual excess of 88 on quarter 1 of $Y$ occurs only in F. In D the correction there is $200/(1000-d)$. Apply [the selected mass bound](../left112T/README.md#a-smaller-pure-coefficient-and-a-zero-measure) before sorting. On $u=1088$ set the high and pure terms to zero. At $u=808,848,888$ multiply the ordinary pure term by $(1000-u)/200$. Here the only mark is 70 and there is no compulsory column at 7.

In R use the [one-ninth rule](../row270/README.md#one-ternary-row-in-nine). The sorted bands at 5 are independent of $k$. Take separate upper bounds for the high and pure terms and a lower bound for credit over $k=0,1,2$. Only the third of 126 distinguishes ninths in the other physical terms. The [audit](audit.txt) tests all nine choices. In D and F no other contributing length or mark in region 0 depends on the ternary ninth.

All 21 margins are positive. Thus 378 occurs in region 1. Deleting a redundant 378 there leaves $A$ unchanged, contradicting the same exclusion of absence. Finally, 42 divides 378. Equality at 7 would put the entire class of 378 inside 42 since both are in region 1. Similarly, 126 divides 378 and the additional agreement at 9 would give containment if the digits at 7 agreed.

## Verification

The [verifier](check.py) uses [integer weights](weights.gz) on 2190 regional tests, 686 grouped. The minimum normalized floor in units of $10^{-15}$ occurs at `013-0-R` and equals 2725092879 [fast](fast.txt) and 2725092880 [signed](signed.txt). The [audit](audit.py) checks 660912 projected residues, 240 physical profiles, 822 rank profiles, 49 averaged requests and the grouped prices.

Use the [external inputs and compiled evaluators](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
~~~
