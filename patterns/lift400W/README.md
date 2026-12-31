# Two lifts of the digit of 70 in orientation 101

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and estimates for the location of 270](../rightDistinctW/README.md#conditional-theorem). Thus the word is `0100100`, the geometry `555T` and the orientation `101`, with 150 in the progression $R_0$ of 30 modulo 6, 210 in the progression $R_1$ of 42 and distinct digits of 70 and 210 modulo 5. Suppose that 70, 100 and 150 all have the same digit $G$ modulo 5.

**352 shares quarter 3 with 88 and 240. If 336 and 112 occupy different eighths, then 400 also occupies quarter 3.** Number the quarters with 40 on quarter 1 and 28 on the even quarters.

## Binary positions

By [the quarter of 240](../quarter240W/README.md) both 88 and 240 lie on quarter 3, with 240 in $R_0$. Use the coordinates and placements there, in particular 112 on eighth 0 and 336 in $R_1$ on the half $H$ of even $t$. Write $K$ for the other half. By [the simultaneous support theorem](../support101W/README.md) both 352 and 400 occur and each has a private point.

Use tags starting with `o` for 352 outside quarter 3 and `i` for 352 inside. The next symbols $k,h$ give the eighths of 336 and 240. In `o` put $h=3$ by interchanging eighths 3 and 7 if necessary. In `i` put 352 on sixteenth 3 by permuting the two eighths and the two sixteenths within the selected eighth. Now $h=3,7$ are both needed. In either case we can interchange 2 and 6 to obtain $k=0,2,4$. Carry all descendants along. The `o` cases leave 400 free.

In `i` consider here only $k=2,4$ and 400 outside quarter 3. Append $f$ for the eighth of 400, or 8 if 400 has small parity. For $k=2$ we keep both $f=2,6$ and for $k=4$ we can normalize 6 to 2. In both cases 5 can be interchanged with 1. This preserves all required positions. The remaining choices are $f=0,1,2,4,6,8$ for $k=2$ and $f=0,1,2,4,8$ for $k=4$. For $f=1$ append one further symbol as below. There are 3 outside comparisons and $2(7+6)=26$ inside comparisons here.

Use [the physical counts and price domains](../support101W/README.md#the-seven-comparisons) for `L30` with the specified $k$. Restrict 240 to $R_0$ in eighth $h$ and add 200 thousandths to the individual length at 5 there. In `o` exclude $x\equiv6\bmod8$ for 352. In `i` restrict 352 to $x\equiv6\bmod16$ for its price and add one condition at 11 in sixteenth 3 of both regions. In `i` restrict 400 to odd $x$ for $f=8$, or to $x\equiv 2f\bmod16$ for $f<8$ and in this case add 40 thousandths at 5 on eighth $f$ in both regions. Retain all these prices. Leave 600 unrestricted.

## The lift of 400

For $f=1$ the class of 400 cannot have the digit of 10 or 40 since either would cover it. Nor can it share the lift modulo 25 of 100, since $100\mid400$ and they agree modulo 4. These exclusions use the private point of 400. By [the five distinct digits](../quarter240W/README.md#positions-and-digits) we have the following alternatives.

* In `1J`, 400 has the digit of 30 or of 270. On eighth 1 in ninth 0 of $R_0$ at least one of these two classes covers 400. Delete 40 thousandths there and take the singleton saving $40/(1000-d)$ before compression, where $d$ is the cap at 5 in thousandths. Each test on $R_0$ satisfies $d\le448\le a$, with $a$ the retained length in thousandths.
* In `1G`, 400 has the digit $G$. On eighth 1 in $R_1$ the individual deletions include two distinct lifts of this digit, at 100 and 400. Thus in the two digits of 70 and 210 there are at most eight lifts left out of ten.

For all cases the largest retained length in $R_0$ is bounded by 928 thousandths. As in [the one-eighth comparison](../quarter240W/README.md#deletions-on-the-individual-axis) use $\min(a,800)$ for the capped mass calculation. The implementation passes $\min(a,888)$ to the earlier coefficient routine, which truncates once more at 800. This gives exactly the same mass and coefficients. It supplies the credit separately and uses the full $a$ when calculating increments.

## Interval lengths and gains

Put $v=200/(1000-d)$, $U=\min(1,(1000-\min(a,800))/(1000-d))$. In $R_0$ use [the shortened event of 70](../quarter240W/README.md#the-mixed-events), with $r=1$ on $H$ and $r=2$ on $K$ since the lifts of 100 and 150 are distinct. Every test used on $R_0$ lies in one half. Use width $T=(5-r)v/5$ and the same mixed price interpolation with weights $1-r/4,r/4$ at exponents one and two of 5.

In $R_1$ use $r=0$ on $H$ and $r=1$ on $K$, except that $r=2$ on eighth 1 in `1G`. Use $T=\min(U,(10-r)v/5)$. Indeed each remaining lift contributes at most $v/5$ and we have at most $10-r$ of them. The [union argument](../lift270W/README.md#one-lift-less-on-the-digit-of-70) applies with this smaller upper bound since $v\le T\le U$. Use the same high and pure bounds involving 330 and 462 and sort the nonnegative widths $T-v,U-T$ separately. Use four binary strips since the lengths may depend on the eighth.

Apply [the five increments](../fiveGainW/README.md#saving-on-the-comparison-intervals) with exactly these $T$ in both regions. Here $b\le5,c\le4$ and $a\le488$ in $R_1$. As before, in $R_0$ the interval for 70 fits in $[0,v]$ and in $R_1$ the union is active throughout $[0,T]$. Thus the constant and the increments on the initial intervals apply with the same proofs. Use the same five labels and [consistent addresses](../fiveGainW/README.md#additional-labels-at-consistent-addresses). Every margin is positive, which proves the two assertions.

## Verification

The [verifier](check.py) uses [12 lists](weights.gz) and 4,105 regional tests per mode. The least floors in units of $10^{-15}$ are 2733422607 in [fast mode](fast.txt) and 2733422612 in [signed mode](signed.txt), attained at `i431G` and `i471G`. The [audit](audit.py) checks [7,840 placements, 912,688 projections, 71,442 cells, 826 endpoints, 4,640 subset inequalities and 3,132 charges](audit.txt). The [separate integration](review.py) checks the [mixed prices for the shortened event and the union](review.txt).

Use [the external inputs and evaluators](../batchDistinctV/README.md#verification).

~~~sh
for mode in fast signed; do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
