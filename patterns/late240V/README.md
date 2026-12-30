# The location of 240 when 270 lies with 42

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and placements for a proper first witness set](../proper111/README.md#conditional-theorem). In particular we are in `0100100`, `555T`, orientation `111`, with 150 in the progression $R_0$ of 30 and 210 in the progression $R_1$ of 42 modulo 6.

**If 270 lies in $R_1$, then 240 lies in $R_0$.** This leaves at most 32 of [the 64 address tuples](../meet180V/README.md#conditional-theorem) in this branch.

## Proof

Assume that 240 and 270 both lie in $R_1$. Apply [the restrictions for this placement of 270](../meet180V/README.md). In particular 88 is in quarter 3, 180 and 420 lie in $R_0$ on the half of 28, and 396 lies in $R_1$ on the half of 60 and in a third different from the third of 198.

Use both remaining domains `012-3` and `013-3`. In each, take the binary eighth $e=0,1,2,3$ of 240 separately. The two eighths inside each quarter are interchangeable together with their descendants, since no other label has a prescribed eighth. In the mixed prices require the transformed residue at 240 to be $4$ modulo 6 and $2e$ modulo 16. Use all the other conditions and physical counts from [the preceding comparisons](../meet180V/README.md#the-comparisons) with suffix `8E009`. Thus 112 and 280 keep only their half constraint. All 48 choices of the ninths of 270 and 378 and the distinct thirds of 198 and 396 are retained.

There is one change in the physical counts. Since $240=16\cdot3\cdot5$, increase the length at 5 by one row on eighth $e$ of region 1. In that region we thus use
```math
1000a=\min\big(800,208+40[t\text{ odd}]+200[t\equiv1\pmod4]+200[j=y]+200[t=e]\big),
```
where $t$ is the binary eighth, $j$ the ternary ninth and $y$ the ninth of 270. The only uncapped value above 800 is 848. Replacing it by 800 keeps the capped discount at 5 unchanged and gives the same widths for every marked event since the cap parameter is at most 800. The ordinary singleton excess is zero at both lengths. Take no additional credit and apply [the marked coefficients with the rectangle of 462](../charge462V/README.md#reproduction) at the displayed lengths. The discount bands at 5 are independent of $y$ since moving the ninth merely permutes the rows.

All eight margins are positive. This excludes $R_1$ for 240. The [placement of 240 in one of the two regions](../proper111/README.md#conditional-theorem) gives the result.

## Verification

The [verifier](check.py) reads [integer weights](weights.gz) for 746 regional tests, including 152 grouped tests. The smallest lower bounds in units of $10^{-15}$ are 62,004,807,124 in [fast](fast.txt) and 62,004,807,125 in [signed](signed.txt) arithmetic, in `012-3-1`. The [audit](audit.py) checks transport, the physical counts and projected addresses, the correction for 462, the weighted test, the rank profiles and the mixed prefixes. See [the transcript](audit.txt).

Follow [the input and build instructions](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
~~~
