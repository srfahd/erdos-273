# The location of 336 when 270 lies with 42

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and placements for a proper first witness set](../proper111/README.md#conditional-theorem). In particular we are in `0100100`, `555T`, orientation `111`, with 150 in the progression $R_0$ of 30 and 210 in the progression $R_1$ of 42 modulo 6.

**If 270 lies in $R_1$, then 336 lies in $R_1$ on the half of 28.** This leaves at most 16 of [the 32 address tuples](../late240V/README.md#conditional-theorem) in this branch.

## Proof

Assume that 270 lies in $R_1$. By [the placement of 240](../late240V/README.md) we have $240$ in $R_0$. By [the earlier restrictions](../proper111/README.md#conditional-theorem) the class of 336 lies in one of the two regions and agrees with 28 modulo 4.

Suppose 336 is in $R_0$. Apply [the restrictions on 88, 396 and 420](../meet180V/README.md#conditional-theorem). Use the two domains `012-3` and `013-3` with suffix `8E009` as in [those comparisons](../meet180V/README.md#the-comparisons). This puts 180 and 420 in $R_0$ on the half of 28 and 396 in $R_1$ on the half of 60, in a third different from the third of 198. Retain all 48 representatives of the ninths of 270 and 378 and the thirds of 198 and 396. Keep the same physical counts and the same bounds on the mixed prices with two changes in the permitted transformed residues.

* At 240 require residue 0 modulo 6.
* At 336 require residue 0 modulo 12.

Neither label contributes an additional physical row in this comparison. Both margins are positive. This excludes $R_0$ for 336 and proves the assertion.

## Verification

The [verifier](check.py) reads [integer weights](weights.gz) for 197 regional tests, including 35 grouped tests. The smallest lower bound in units of $10^{-15}$ is 90,608,911,521 in `013-3-8E009` in [fast](fast.txt) and [signed](signed.txt) arithmetic. The [audit](audit.py) checks transport, the physical counts and projected addresses, the correction for 462, the weighted test, the rank profiles and the mixed prefixes. See [the transcript](audit.txt).

Follow [the input and build instructions](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
~~~
