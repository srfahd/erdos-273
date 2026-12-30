# Locating 420 whenever the first witness set misses a quarter

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, word and placements for the three-quarter bound](../closeCross/README.md#conditional-theorem). Thus the geometry is `555T`, the orientation is `101` or `111`, 150 lies in the progression $R_0$ of 30 and 210 lies in the progression $R_1$ of 42. Suppose the first witness set $A$ is proper.

**The class at 420 occurs and lies in one of $R_0,R_1$.** In $R_1$ it has a private point in each of its two quarters. In $R_0$ it has a private point if its half does not contain the missing quarter of $A$.

## Proof

By [the three-quarter bound](../closeCross/README.md), $A$ contains exactly three quarters and $B$ contains all four. If quarter 1 is missing, use [the separate comparison for 023](../try023/README.md#conditional-theorem). Otherwise the missing quarter is 0, 2 or 3. Let $r$ be the quarter of 88.

* If 3 is missing, $A$ is `012`. Interchanging quarters 0 and 2 preserves $A$, so take $r=0,1,3$.
* If 0 or 2 is missing, interchange 0 and 2 as necessary to write $A$ as `013`. The same interchange acts on every other address. Retain all four choices of $r$.

Thus there are seven cases in each orientation. The tag records the orientation, the three quarters of $A$ and $r$.

Suppose 420 is absent or even, taking an even nominal address when absent. In transformed coordinates impose odd parity at 420 and $2r$ modulo 8 at 88. Use [the physical comparison for 023](../try023/README.md#proof) with the actual retained support. In particular put 126 on third zero of region 1, use the common digit of 70 and 210 in that region, and count the column of 88 on the same fibres before sorting. The only change in the physical lengths is the contribution of 150 to $1000a$, now $40[z=0][q\bmod4\in A]$ for binary eighth $q$ and region $z$.

In the [mixed prices](../sixQuarters/README.md#three-quarters-in-a-mixed-test) retain 150 only on $A$. At depth one average depths one and two. In the half containing the missing quarter use depth three and in the other half use depth two. In quarter or eighth tests, clip a retained label to the tested width and move an omitted one last with price zero. Region 1 remains intact. No additional location at 250, 270 or 330 is required.

All fourteen margins are positive without mixed credit. A class contained in the progression of 6 could first be deleted without changing either witness set. This proves the claimed placement.

If 420 lies in $R_1$, each quarter of its half has a [second-test witness](../liftR1/README.md#two-tests-on-the-same-grid), giving a private point to every active cell there. If 420 lies in $R_0$ and its half avoids the missing quarter, deleting a redundant 420 would leave that quarter unchanged. The resulting cover would still have $A$ proper, contradicting the placement just proved.

## Verification

The [verifier](check.py) uses [integer weights](weights.gz) and 1,605 regional tests, 541 grouped. The minimum floor in units of $10^{-15}$ occurs at `111-013-3` and is 310233089 in [fast](fast.txt) and 310233090 in [signed](signed.txt) arithmetic.

The [audit](audit.txt) checks 440,608 projected residues, 128 physical profiles and 485 rank profiles. It splits all 158 distinct grouped requests and recomputes 47 distinct averaged requests using the intermediate threshold, checking the one-unit rounding allowance.

Use [the same inputs and compiled evaluators](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
~~~
