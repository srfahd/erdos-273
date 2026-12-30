# Excluding six tags with 88 in quarter 0 by the third of 180

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and estimates for the compulsory placements](../bothDV/README.md). In word `0100100`, geometry `555T` and orientation `111`, put 150 in the progression $R_0$ of 30 modulo 6 and 210 in the progression $R_1$ of 42. Suppose 250 is even or absent.

**The six normalized tags `0BS0`, `0BS2`, `0CS0`, `0CS2`, `0FS0` and `0FS2` are impossible.** Here 88 is on quarter 0 and the suffix gives the eighth of 112. In B and C the class at 270 is in $R_1$ on or off the third of 126, respectively. In F it lies in $R_0$ on the digit of 100 and 150 modulo 5.

Use [the placement of 198 and 462](../bothDV/README.md) in $R_1$ and [the placement of 180](../leftDV/README.md) in $R_0$ on the half $H$ of 28.

## Eight comparisons

Use the [comparison with 330 marked in region 1](../markSmall60V/README.md#the-additional-event-in-region-1) and the [39 simultaneous restrictions](../markSmall60V/support.txt). In the price maxima require transformed address 4 modulo 6 at 198 and 462, and 0 modulo 12 at 180. Exclude the eighth of 112 at 336 by [the distinct eighths theorem](../same112DV/README.md). Only the addresses of 198, 462 and 336 are used. The calculation does not mark 280 or 420.

In F place 270 on ninth 0 of $R_0$ and take the third $u$ of 180 to be 0 or 1. The two thirds off the prescribed ninth are interchangeable in this region, transporting their descendants. In B and C take $u=0$ since all three thirds in $R_0$ are interchangeable. Indeed the fixed third of 126 lies in $R_1$ and the address restrictions outside the prescribed physical counts use only the region at 3. In B and C retain the [prescribed ninth of 270](../even420V/README.md#reduction) in $R_1$.

The only change to the physical counts is to add 200 thousandths to the individual length at 5 on $H$ in third $u$ of $R_0$. Indeed $180=4\cdot9\cdot5$. In F keep [the deletion](../leftCommon40V/README.md#lengths-in-the-progression-of-30) of the lift of 150 on the ninth of 270. All other repeated digits may be counted with multiplicity by enlarging the deleted set to the nominal length. No digit of 180 is prescribed.

On $H$ the length $a$ after this deletion is 440 thousandths, increased by 200 in the third of 180 and in F by 160 on the ninth of 270. Thus the length reaches at most 800. The mark of 70 remains active on $H$. At 800 the mass retained on the 5-axis is at most $v_5=1/(5(1-\delta_5))$. The [enlarged event](../six/events.md#suppression-order-and-events) for 70 then fills the retained space. This is included in the ordinary one-mark formula. The opposite half and the [clipping in quarter 1](../small280V/README.md#clipping-on-quarter-1-of-region-0) are unchanged. Apply only the singleton credit, keeping the complete nominal list in mixed prefixes.

The [four lists of integer weights](weights.gz) give eight positive comparisons, excluding all six tags. For C use the weights of B with all coefficients evaluated in the geometry of C.

## Verification

The [verifier](check.py) uses 1,078 tests in total. The minimum floor in units of $10^{-15}$ is **3871822497** in both [fast](fast.txt) and [signed](signed.txt) arithmetic. The [audit](audit.py) checks [251,776 projected addresses and 21,852 physical cells](audit.txt) with multiplicity. It also checks the exchange of thirds 1 and 2 in F, including equality of the resulting compressed envelopes.

First reproduce the earlier placement results and [the support table](../markSmall60V/README.md#verification). Use [the external inputs and evaluators](../grouped40V/README.md#verification) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
~~~
