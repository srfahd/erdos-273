# The digit of 280 on the half of 28

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and placements yielding the digit of 70](../digit70T/README.md#conditional-theorem). Thus the geometry is `555T`, orientation `111`, with witness sets `023` and `0123`. The progression $R_0$ of 30 contains 150 and the progression $R_1$ of 42 contains 210. Write $G$ for the common digit modulo 5 of 60, 70 and 210.

**The digit of 280 modulo 5 is $G$. Its residue modulo 7 differs from both 70 and 210.**

## Proof

Assume that 280 has digit different from $G$. By [the location of 270](../finish240T/README.md), 270 lies in region 0. Use the [two-digit comparison](../join420T/README.md) with the following changes. Leave 420 at its parity restriction. In region 0 exclude the quarter of 40 at [240](../left240T/README.md). Require [462](../left462T/README.md) and [336](../left336T/README.md) in region 1 with [336 on the half of 28](../opp336T/README.md). Retain the same two excluded residues modulo 12 at 180. Count all prices with the four separate binary discount bands.

### Joint positions

Each tag has five characters $qtdhw$. In transformed coordinates use $y=\lfloor x/2\rfloor$ on the even parity. Quarters use $y$ modulo 4 and eighths use $y$ modulo 8.

* The [half restriction on 280](../low280T/README.md) lets us normalize it to quarter zero, interchanging quarters zero and two if necessary. Transport all addresses with that permutation. The [half restriction on 112](../low112T/README.md) then gives eighth $t=0,2$ after interchanging children within its own quarter. Take all four quarters $q$ of 88. Prescribe these positions in the mixed prices. Count 88 at 11 on its quarter and 112 at 7 on its eighth. As [before](../moreLeftT/README.md#physical-changes) use at most four compulsory individual columns at 7, keeping all labels in the mixed prices.
* The ninth of 270 is zero in region 0. Independently normalize 126 to third zero and [378 to ninth zero](../left126T/README.md) in region 1. Put [198 and 396 on their common third](../leftUnionT/README.md), with $d=0,1$ according as they coincide with 126 there or occupy one of the interchangeable other thirds. Count 198 at 11 on that third. When $h=0,1$, prescribe transformed residue $2h$ modulo 4 at 396 and count 396 at 11 on the indicated half of that third. The placeholder $h=9$ leaves its half free and omits this physical contribution. None of these ternary refinements changes the mixed addresses.
* For $w=$ `U` use the nominal comparison at 270 without assuming its digit. Otherwise split by [the two digits of 270](../left60T/README.md). As in [the substitution at 180](../left180T/README.md#two-disjoint-sets-of-fibres), use the original digits on the changed fibres. In `B` the row of 270 is that of 40. In quarter 1 of ninth zero of region 0 this row is redundant. Use its position for the lift of 150, changing 1048 to 888 thousandths. In `F` the row of 270 is that of 100. In quarter 3 of this ninth it covers the lift at 100, changing 888 to 848. Use the effective length for the physical comparison and add the difference of the singleton losses at 5. All other lengths and the nominal mixed prices on prefixes remain unchanged.

The [selected mass restriction](../left112T/README.md#a-smaller-pure-coefficient-and-a-zero-measure) still applies at physical lengths of 848, 888 and 1048 thousandths. The union tests below are entirely inside quarter zero, disjoint from any substitutions or from any local choices omitting 150 on quarter 1.

### One quarter, two regions

Use [the two-digit union with unequal column counts](../join420T/README.md#a-union-with-unequal-column-counts) wherever a regional test lies entirely in quarter zero, subject in region 1 to $1000\delta_5\le208$ and $2\gamma_7/7\le1$. Use the previous prices elsewhere. The role of 420 in that calculation is now played by 280. On the digit of 280 there is one column, and on $G$ there is one in region 0 and two in region 1. Enlarge the union first and then $G$ inside it. The same high, pure and intersection bounds follow by counting the usual marks on the enlarged $G$. In particular no extra mark is needed on the rest of the union.

Here $1000a$ at 5 is 448 in region 0 except on the ninth of 270, where it is 648. In region 1 it is 208. The verifier checks $\delta_5\le a$ on all union tests. In region 0 the eight identical larger values of $U=1-H_5(a)$ come first. Use the common value on the inner third and average the other six values separately for $1-T$ and $U-T$, with $T=\min(U,2\gamma_5/5)$. In region 1 these widths are constant.

All compressed cells of positive weight in a union test have binary rank at least three and ternary rank at least one. Thus 70, 210 and 280 are interchangeable in the kernel for these cells. Its virtual 210 represents the first column and is charged to 280. Its skipped 70 represents 70 in region 0 and 210 in region 1. In region 1 the kernel label 280 represents the second ordinary target at 70. Place 10 and 250 before this target, so that the singleton length is at least the threshold on every prefix containing the target. Restore all names when combining prices over addresses.

All 26 margins are positive. Thus 280 uses $G$. In region 1 quarter zero admits a [second witness](../liftR1/README.md#private-lifts-in-the-progression-of-42), and 280 is present throughout that quarter. Its cell must differ from each of 70 and 210 there. Since the digit modulo 5 is common, both distinctions hold modulo 7.

## Verification

The [verifier](check.py) reads [integer weights](weights.gz) on 2,643 regional tests, including 572 grouped tests and 152 union tests. In units of $10^{-15}$ the smallest certified margin occurs at `0019F` and is 1609059376 in [fast](fast.txt) and 1609059377 in [signed](signed.txt) arithmetic. The [audit](audit.txt) enumerates 818,272 projected residues and the simultaneous positions, checks the individual lengths and rank profiles and directly integrates all 78,584 union increments.

Use [the external inputs and compiled evaluators](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
~~~
