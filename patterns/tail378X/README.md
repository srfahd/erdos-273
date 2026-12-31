# Locating 378 in the progression of 42

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and hypotheses of the five placements](../five378X/README.md#conditional-theorem). Take word `0100100`, geometry `555T` and orientation `111`, with 150 in the progression $R_0$ of 30 and 210 in the progression $R_1$ of 42. Suppose 198 is in $R_1$.

**The class at 378 occurs in $R_1$ and has a private point.**

## The last thirty positions

Suppose 378 is absent or outside $R_1$. Apply [the five placements](../five378X/README.md) and [the comparison at 352 and 378](../pair378X/README.md). Then 378 lies in transformed region 5 and 352 lies in the quarter $q$ of 88. Use exactly [the thirty positions](../pair378X/README.md#surviving-positions) `qdLiyeh` from that comparison.

Write $x=2t$ on the large parity. Append `su` to each position, giving the sixteenth $s$ of 352 and the eighth $u$ of 336. Use $u=9$ to leave 336 unmarked, retaining its earlier restriction to the half of 28 in $R_1$.

| Positions | Count | Values of $s$ | Values of $u$ |
|---|---:|---|---|
| $q=3$ | 4 | 3 | 9 |
| $q=0$, $i=0$ | 10 | 0, 4 | 0, 2, 4 |
| $q=0$, $i=2$, $yeh=000$ | 2 | 0 | 9 |
| $q=0$, $i=2$, $yeh\ne000$ | 14 | 0 | 0, 2, 4, 6 |

If $q$ differs from the quarter of 112, exchange sibling eighths in quarter $q$ and then sibling sixteenths to place 352 at $s=q$. When $q=i=0$, preserve the eighth of 112 and exchange sibling sixteenths to obtain $s=0$ or 4. In this case the two eighths 2 and 6 remain interchangeable for 336. All permutations transport finer descendants. They preserve quarter 1 of 40, all the other required halves and quarters, and the small parity. The only restriction on 400 is its parity. This gives $4+60+2+56=122$ comparisons.

## Physical counts and prices

Retain [the previous comparison](../pair378X/README.md#the-192-positions) with the same positions and projected price restrictions. Use transformed address 5 modulo 6 at 378. For each of the two new positions impose the following changes.

* At 352 use $x\equiv2s\bmod16$ for the prices. Add one physical condition at 11 in each of $R_0,R_1$ when $t\equiv s\bmod16$.
* For $u\ne9$, require $x\equiv4\bmod6$ and $x\equiv2u\bmod16$ in the prices at 336. Add one physical condition at 7 in $R_1$ when $t\equiv u\bmod8$.

These price addresses are the projections modulo $\gcd(144,m)$ for the relevant label $m$. In $R_1$ the new counts satisfy $b\le5$ at 7 and $c\le6$ at 11 before mixed marks. The compulsory length at 5 is unchanged. Apply [the five-condition rule](../thirdX/README.md#counting-the-fifth-individual-condition-at-7) with [the rectangle at 462](../markRightFV/README.md#the-rectangle-of-462). Use grouped multiplicity $\min(2,6-b)$ for 70 and 210 in the high and pure bounds only. Retain the full mixed intersection saving and [all six additional deductions](../end240DX/README.md#six-additional-deductions) at these counts. Keep [the disjoint union at 11](../end0BCDV/README.md#where-the-excess-discount-goes) when $y\ne e$ and the whole test is in half $h$.

Every margin is positive. This exhausts the thirty positions. Removing a redundant class at 378 would preserve the hypotheses, including privacy of 270. Hence 378 also has a private point.

## Verification

The [verifier](check.py) uses [43 lists](weights.gz) on 14,640 regional tests per mode. It reuses the B lists for C and D lists for F, recalculating prices and physical counts. Divide the base, credit and six deductions separately by total regional weight, round each down in units of $10^{-15}$ and sum. The smallest final floor at `0DL211006` is 1073880115 in both [fast](fast.txt) and [signed](signed.txt) arithmetic.

The [audit](audit.py) checks [480 raw placements, 3,839,584 projected addresses, 177,822 physical cells and 19,840 subsets](audit.txt) with multiplicity. The [price review](review.py) checks [27,918 union prices and 13,959 clipped prices](review.txt) by direct integration. Of the 54 distinct union evaluations, 17 have a variable discount.

Reproduce [the previous comparison](../pair378X/README.md#verification) first, including its audit of the table of thirty positions. Use [the external inputs and evaluators](../even420V/README.md#verification) from this directory with assertions enabled.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~

## Combined replay

After locating 198 the [combined check](replay.py) covers [362 comparisons and 43,912 regional tests](check.txt) per arithmetic mode. It recovers the thirty surviving positions from both tables of margins and verifies that the final tests cover all of them. With `--full` it regenerates all twelve transcripts. Run from this directory.

~~~sh
python3 -B replay.py | diff -u check.txt -
python3 -B replay.py --parallel 4 --full "$NOTE25" "$UPDATE"
~~~
