# Separating 352 and restoring 198 in Q0 of 333T

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Scope

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem), word `0101100` and [geometry `333T`](../loss0100/README.md#geometry). This is an experiment on **one branch**. We do not assume the conclusions proved for `555D` in this geometry.

Use orientation `111`, 250 on the large parity, 126 and 198 in region 1, and 270 in region 0. Normalize the third of 126 and the ninth of 270 to zero. Take [case Q0](../finish555D/README.md#the-last-seven-comparisons), with 112 on eighth 0 and 88 on quarter 0. The [common digit theorem](../unionPortfolio/README.md) applies. All large rows remain. Use the actual `333T` deletions of 108, 162 and 486 in region 3, 96 and 192 in region 5 and 256 in both small regions. No charge from these six labels remains.

## Comparison

The baseline uses the [ordinary joint width correction](../common555D/README.md#joint-bound) and discards the length of 198 at 11. The other four weights use third 0 of region 1 for 198 in D and third 1 in E. As in the [original split](../unionR1L/README.md#locations), a permutation of the other two thirds suffices. The digit 3 in the filename restricts 352 to the small parity and 0 to the large parity. Absence can be included in the former. We keep all projected addresses on that parity and take no physical discount from 352. In region 1 on the prescribed third the individual count at 11 is now $3+[q\bmod4=0]$.

The [verification](check.py) reconstructs the lengths from the congruence conditions and computes the normalized floors in units of $10^{-15}$. In the [fast](fast.txt) and [signed](signed.txt) runs every floor is negative. The best fast value is **−22293760248** in E3, compared with **−83980102368** for the baseline. This shows only that these particular comparisons fail to exclude Q0. It supplies neither a feasible assignment nor a cover. See also the [split at 180](../q0180/README.md) and [extended event comparison](../expand333T/README.md).

## Reproduction

Use the [external inputs](../choice389/README.md#replay) and [accelerators](../more198Z/README.md#replay). In this directory run with assertions enabled.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
~~~
