# The digit of 100 differs from the common digit of 70 and 210

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and placements used to locate 280](../half280T/README.md#conditional-theorem). Thus the geometry is `555T`, the orientation is `111`, the witness sets are `023` and `0123`, and 270 lies in the progression $R_1$ of 42.

**The class at 100 differs modulo 5 from the classes at 70 and 210.** This strengthens [the result for two simultaneous lifts](../share100T/README.md#conditional-theorem).

## Proof

Suppose 100 uses the common digit $G$ of 70 and 210. Apply [the comparison with a shortened first event](../share100T/README.md#shortening-the-first-event) using the weaker count
```math
d=[q\text{ odd}]
```
in both regions, where $q$ is the binary eighth. On the odd eighths the class at 100 removes a lift of $G$. On quarter 1 of region 0 the local choice omitting 150 can change the digits, but the selected mass is at most $152\gamma_5/1000$ since $1000a\ge848$. This suffices for the same shortening for any digit of 70. There is no assumption on the digit of 150.

As before the tag records the quarter $r$ of 88 followed by the region and half $vh$ of 420. For seven tags use [the previous positions, physical lengths and integer weights](../share100T/README.md#physical-data) with just the above change of $d$. Recompute all affected coefficients and credits.

For `3-00` and `3-10` use [the further placements](../moreRightT/README.md) and [the half of 280](../half280T/README.md). In these two cases 88 lies in quarter 3. We may interchange quarters 0 and 2, transporting the finer addresses with them, to put 280 in quarter 0. This preserves all other prescribed addresses and the digit hypothesis.

Use [the simultaneous positions of 270 and 378](../half280T/README.md#simultaneous-ninths) with $s=0$ in the physical counts. In particular include the contribution of 378 to $7b$ and mark 280 on quarter 0. Truncate at $6-7b$ marks, keeping 70 and then 210 when present before any other mark. The bound $7b\le4$ keeps the pair together, and unmarked targets retain their ordinary mixed prices. The marked pair and the count $d$ are unchanged by this truncation. Compute the profiles for the seven representatives as in that proof and take the extrema separately in each test. In the other seven cases the ninth of 378 has no effect, so the same representatives also suffice there.

All nine margins are strictly positive. This excludes the proposed common digit.

## Verification

The [verifier](check.py) loads [two additional lists of integer weights](weights.gz) and reuses [seven lists](../share100T/weights.gz). The minimum floor in units of $10^{-15}$ is 494192126 at `3-00` in both [fast](fast.txt) and [signed](signed.txt) arithmetic. The [audit](audit.txt) checks all 81 simultaneous positions of 270 and 378 as well as the projected residues and the shortened widths.

Use [the external inputs and compiled evaluators](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
~~~
