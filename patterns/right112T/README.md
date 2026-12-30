# The half of 112 when 270 lies with 42

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and placements used to locate 462 and 336](../alsoRightT/README.md#conditional-theorem). Thus the word is `0100100`, the geometry is `555T`, the orientation is `111` and the witness sets are `023` and `0123`. The progression $R_0$ of 30 contains 150 and the progression $R_1$ of 42 contains 210 and 270.

**The residue of 112 agrees with that of 28 modulo 4. It differs modulo 7 from both 28 and 42.**

## Proof

Use [odd 112](../moreRightT/README.md) and suppose 112 is on the half opposite 28, giving transformed residue 2 modulo 4. In the mixed prices use only parity for 88, 240, 250, 280 and 420 and region 1 at 126, 198, 270, 330, 336, 378, 396 and 462. Keep 180 unrestricted. In particular there is no assumption on the digits of 150 or 270 at 5.

Use [the placement of 126](../force126T/README.md), odd residues at [420](../try023/README.md) and [280](../even280T/README.md), and the [three](../right270T/README.md), [four](../moreRightT/README.md) and [two](../alsoRightT/README.md) further placements. Use [the physical bounds before replacement](../high180T/README.md#physical-bounds-and-credit) with the contribution of 180 omitted throughout. Thus in region 0 use the [failing choices of the first grid test](../liftR1/README.md#two-tests-on-the-same-grid) to omit 150 on all of quarter 1. Keep 210 on all of region 1. Count 378 on its ninth in region 1. Mark 70 at 7 in both regions, adding 210 at 7 and 330 at 11 in region 1.

Apply [the joint comparison](../halves02/README.md#one-pair-and-additional-marks), grouping 70 and 210 in region 1 when $2\gamma_7/7\le1$. Use [the seven simultaneous representatives](../half280T/README.md#simultaneous-ninths) of the ninths of 270 and 378, with 126 on third zero. The positive base margin alone gives a contradiction.

Thus 112 and 28 agree modulo 4. Agreement modulo 7 would make the class at 112 a subset of that at 28. Agreement with 42 modulo 7 would cover the entire trace of 112 in region 1. Either contradicts the [private point of 112 in this region](../alsoRightT/README.md).

## Verification

The [verifier](check.py) uses [integer weights](weights.gz) on 100 regional tests including 29 grouped tests. The floor in units of $10^{-15}$ is 52371102044 in both [fast](fast.txt) and [signed](signed.txt) arithmetic. The [audit](audit.txt) checks 31,472 projected residues, all 81 simultaneous positions of the ninths, physical and rank profiles and the grouped prices.

Use the [same external inputs and compiled evaluators](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
~~~
