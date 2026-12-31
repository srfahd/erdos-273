# Excluding the opposite half at 180 with 112 on eighth 0

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and hypotheses used to locate the third of 378](../meet378DV/README.md#conditional-theorem). In word `0100100`, geometry `555T` and orientation `111`, take the quarter of 88 to be zero and the normalized eighth of 112 to be 0. Write $R_1$ for the progression of 42 modulo 6 and $H$ for the half of 28.

**If 180 lies in $R_1$, it must be on $H$.**

## Proof

Use [the 22 positions with 112 on eighth 0](../opposite0180Q/README.md#proof). The tags `0dL0yueh` of [the triple comparison](../tripleDV/README.md#the-688-positions) satisfy $y=e$ by [the first coincidence](../meet198DV/README.md) and $3\mid u$ by [the second coincidence](../meet378DV/README.md). Neither ternary union applies.

Suppose 180 lies in $R_1$ on the half opposite to $H$. Use the price domains and physical counts of [the calculation in the progression of 30](../opposite0180Q/README.md#proof) with the following changes. Write $x=2t$ on the large parity and $x\equiv1+3j\bmod27$ in $R_1$ in transformed coordinates.

* Require $x\equiv10\bmod12$ at 180. Append its third $v=0,1,2$ to the tag.
* In $R_1$, where $t$ is odd and $j\equiv v\bmod3$, increase the individual length at 5 by 200 thousandths whenever this preserves the upper bound of 648 thousandths. This marks the single condition at 5 of $180=4\cdot9\cdot5$ on the indicated cells. Keep the full ordinary price for 180.

As in [the position calculation at 352](../outer180Q/README.md#proof), the ordinary comparison uses the physical length in each cell. At fixed binary rank only the three ninths of 180 and possibly the additional ninth of 270 can increase it above its baseline. Hence the three least discounts agree and the remaining six use their ordinary mean. Apply the [296 increments](../all296DV/README.md) with the new lengths. No deduction duplicates the mark of 180.

All $22\cdot3=66$ comparisons give positive margins. This excludes the assumed half with the eighth of 400 free and no restriction on 352.

## Position of 180

Under [the hypotheses of the two congruences](../meet378threeDV/README.md#both-coincidences), **180 has a private point, lies in the progression of 30 modulo 6 and agrees with 28 modulo 4**. Indeed, it must be in one of the two progressions by [quarter 0](../active0180Q/README.md) and [quarter 3](../active180Q/README.md). In the progression of 42 the [half of 28](../half180Q/README.md) is excluded, as is the other half by the present proof for `00`, [the eighth 2 calculation](../second180Q/README.md) for `02` and [both](../outer180Q/README.md) [placements](../inner180Q/README.md) of 352 for `30`. In the progression of 30 the other half is excluded for [quarter 0](../opposite0180Q/README.md) and [quarter 3](../opposite180Q/README.md). This argument uses no restriction on the third of 180 in the progression of 30.

## Verification

The [verifier](check.py) uses [eleven integer lists](weights.gz) and recomputes every price and physical count. Normalize the base, intersection saving and each increment by total regional weight, round each down in units of $10^{-15}$ and sum. There are 9,458 tests per mode. The least resulting floor at `0BL010112` is 1149619019 in [fast mode](fast.txt) and 1149619019 in [signed mode](signed.txt).

The [audit](audit.py) checks [2,077,152 addresses, 118,512 cells and 1,131,834 address corrections](audit.txt) with multiplicity. The [price review](review.py) checks [10,857 clipped prices](review.txt) by direct integration. Use [the external inputs and evaluators](../even420V/README.md#verification) from this directory with assertions enabled.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~

## Combined replay

After [the preceding six blocks](../active180Q/README.md#combined-replay), [the replay](replay.py) checks the remaining partitions for the two congruences and the position of 180. It starts with 258 positions and reconstructs the suffixes independently of the price evaluators. It compares both arithmetic modes against these sets and verifies the floor additions. The [eleven blocks](check.txt) give 1,030 comparisons with 143,972 tests per mode. The full option regenerates 44 transcripts, including audits and clipped price reviews. As in the previous replay, the external estimates remain hypotheses.

~~~sh
python3 -B replay.py | diff -u check.txt -
python3 -Bu replay.py --parallel 3 --full "$NOTE25" "$UPDATE"
~~~
