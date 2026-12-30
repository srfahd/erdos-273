# Locating 336 when 270 lies with 30

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and placements for a proper first witness set](../proper111/README.md#conditional-theorem). In particular we are in `0100100`, `555T`, orientation `111`, with 150 in the progression $R_0$ of 30 and 210 in the progression $R_1$ of 42 modulo 6.

**If 270 lies in $R_0$, the class at 336 lies in $R_1$ on the half of 28.**

## Proof

Suppose 270 is in $R_0$. By [the location of 180](../cross180V/README.md#conditional-theorem), 180 lies in $R_0$ on the half of 28. Also [the location of 240](../right240V/README.md#conditional-theorem) puts it in $R_0$. By [the quarter of 88](../quarter2V/README.md#conditional-theorem), only `012-3` and `013-3` can remain. The simultaneous placement theorem puts 336 in one of the two regions and on the half of 28. Suppose it is in $R_0$.

Use [the comparison at 88](../low88V/README.md#physical-bounds) with suffix `88A`. The transformed residue of 88 is now 6 modulo 8, so the singleton at 11 from 88 is on quarter 3 in each large region. Impose transformed residues 0 modulo 6 at 240 and 0 modulo 12 at 336. Use no physical contribution from 112, 240, 336 or 396. Keep only the half restriction for 112 and the region restriction for 396. All other mixed restrictions are unchanged.

For each domain use the digit cases `D` and `F` of 270 and put 270 in ninth zero of $R_0$. Append the third of 180, either 0 or 1. This covers both coincidence and separation of the thirds. Keep the same deletions and credit on the ninth of 270. In $R_1$ put 126 on third 0. Take the third of 198 and the ninth of 378 independently in $\lbrace 0,1,2\rbrace$. As only 378 distinguishes ninths within a third there, this suffices for the upper bounds on high and pure terms and lower bound on credit. The bands at 5 are independent of these two choices.

Use [the adjustment for 462](../charge462V/README.md#reproduction) in $R_1$ with both marks at 7 and the mark of 330 at 11. Keep [the weighted alternative in region 3](../fifth180V/weighted3.md), adding the charges for each address before maximizing. Each of the eight comparisons yields a positive margin, excluding $R_0$ for 336.

## Verification

The [verifier](check.py) uses [two lists of integer weights](weights.gz), one per domain, recalculating prices separately for each digit case and each third. There are 988 regional tests with multiplicity, including 192 grouped tests. The smallest lower bounds are 97,230,498,016 in [fast](fast.txt) and 97,230,498,017 in [signed](signed.txt) arithmetic, in units of $10^{-15}$, both in `013-3-D0`.

The [audit](audit.py) checks projected addresses, physical profiles, rank sorting, the adjustment for 462 and mixed prices. See [the audit transcript](audit.txt). The [direct calculation](direct.py) reconstructs the areas of the two rectangles in region 3 and checks all 6,695 increments in the 13 distinct weighted tests against signed arithmetic. See [its transcript](direct.txt).

Follow [the input and build instructions](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
python3 -Bu direct.py "$NOTE25" --signed | diff -u direct.txt -
~~~
