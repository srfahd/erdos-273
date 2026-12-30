# Eight compulsory placements if 112 is even

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and hypotheses of the single-digit theorem](../markLeftFV/README.md#conditional-theorem). In word `0100100`, geometry `555T` and orientation `111`, the class at 150 lies in the progression $R_0$ of 30 modulo 6, and the class at 210 lies in the progression $R_1$ of 42. Write $H$ for the half of 28. Suppose 112 has even residue.

**Both 240 and 250 have odd residues. The class at 270 lies in one of the two progressions. The five classes at 198, 330, 336, 378 and 462 all lie in $R_1$, with 336 on $H$. Each of these eight classes has a private point.**

The [independent comparison at 112](../half112DV/README.md) already requires 112 to occur. There are no hypotheses on the positions of 250 or 270.

## Reductions

The common digit of 70 and 210 modulo 5 is that of 60. By [the comparison with a small 250](../small250V/README.md), 250 must have odd residue, since otherwise 112 would be on $H$. By [the comparison in case X](../parity60V/README.md), 270 cannot be absent, even or already covered by 6, 10 and 30. Thus it lies in $R_0$ or $R_1$. Removing a redundant class at either 250 or 270 would preserve the hypotheses, giving the first two private points.

Use the [transformed coordinates and comparison for 280](../small280V/README.md#cases-and-individual-counts). Here 280 has even transformed address, and [the location of 420](../quarter420DV/README.md) restricts its address to 0, 4 or 10 modulo 12. Neither contributes a mark. In both large regions 250 adds eight thousandths to the individual length at 5, while 112 has no individual contribution.

Use quarters 0, 1, 3 of 88 after exchanging the two even quarters when necessary, transporting all finer placements as well. This preserves $H$. Append the case of 270, then `L9` for the large 250 and small 112. In B and C, 270 lies in $R_1$ on the third of 126 or outside it respectively. In D and F it lies in $R_0$, using the digit of 40 or 60 in D and that of 100 and 150 in F. Use the same singleton deletions, credits and [clipped prices in quarter 1 of region 0](../small280V/README.md#clipping-on-quarter-1-of-region-0) as in those cases. The residual width there is 112 thousandths.

## Six simultaneous requirements

Use [the simultaneous inequality](../fiveFV/README.md#one-inequality) with the following requirements in transformed coordinates, listed in the order of the gain columns.

| Group | Label | Required residue |
|---|---:|---|
| First | 240 | 0 modulo 2 |
| First | 330 | 4 modulo 6 |
| First | 378 | 4 modulo 6 |
| Second | 198 | 4 modulo 6 |
| Second | 462 | 4 modulo 6 |
| Second | 336 | 4 modulo 12 |

For each tested label take the difference between the maximum cumulative price over all addresses and its maximum over addresses violating the requirement. Add the least of these gains to the base margin including the singleton credit. Positivity excludes every violation tested on that row. Absence is included among the violations, since a nominal violating address has nonnegative price.

* For quarters 1 and 3, test all six requirements at once.
* For quarter 0, first test the first three. Then use these three conclusions in the address maxima and test the last three. In this second step keep 240 out of the physical counts. Include 330 and 378 as follows.

Throughout $R_1$ include [the mark of 330 at 11](../newLeftFV/README.md#the-mark-at-11). Its width at 5 is $v_5=200/(1000-d)$ with cap $d$ in thousandths. Use the ordinary suppressed width of the pair 70 and 210, with no lift reduction. The bound also applies when 270 occupies a ninth in this region. Indeed the individual length $a$ there is at most 648 thousandths, so $U=\min(1,(1000-a)/(1000-d))\ge v_5$. All other hypotheses on the mark are unchanged.

In the coordinate $1+3j$ modulo 27 in $R_1$, the normalized third of 126 is $j=0$ modulo 3. In B or C, 270 is on $j=0$ or $j=1$ modulo 9 respectively. After this normalization let the ninth of 378 range over all nine possibilities, recorded by the final character of the extended tag. Increase the individual count at 7 by one there. Including 28, 42, 126 and 378 it is at most four, so adding the two marks of 70 and 210 gives at most six. Keep the ordinary mixed prices of 330 and 378.

All margins are positive. Removing any redundant class at the six tested labels preserves the hypotheses, so each has a private point.

## Verification

The [verifier](check.py) uses [five integer lists](weights.gz). The first stage uses a list for each quarter of 88. The second stage uses one list for B and C and one for D and F. Prices and physical counts are recomputed for each tag. The 48 comparisons comprise 4,526 tests with multiplicity. The smallest normalized floor is 1295801738 in units of $10^{-15}$ at `0BL91` in [fast mode](fast.txt) and [signed mode](signed.txt).

* The [physical audit](audit.py) checks [1,510,656 projected residues and 123,228 cells](audit.txt) with multiplicity.
* The [price check](review.py) performs [106,502 direct integrations on 206 clipped tests](review.txt).
* The [separate replays](split.py) exclude [each of the 168 individual violations](split.txt).

Use [the external inputs and evaluators](../grouped40V/README.md#verification) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
for script in review split
do
    python3 -B "$script.py" "$NOTE25" "$UPDATE" --signed | diff -u "$script.txt" -
done
~~~
