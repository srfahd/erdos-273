# The halves of 88 and 396 in YX

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the YX hypotheses](../yxfixed/README.md#conditional-theorem) for `0101100` and `555T`. **Both 88 and 396 agree with 28 modulo 4.**

## Proof

Use [the placement of 112 and the other five labels](../yxfixed/README.md). In transformed coordinates put 112 on eighth $q=0$. Indeed it has even $q$ and the two even quarters can be exchanged without moving the quarter of 40. The two eighths in the resulting quarter may also be exchanged. These permutations preserve every binary congruence partition.

Retain [the ninth comparison for 270](../yxfixed/README.md#physical-terms-and-compression). Thus $y=0,1$ are the two normalized ninths of 270 relative to the third of 126. Use the same mixed comparison in the half of 28 and preserve the original mixed charge of 112, restricting its address to its normalized quarter. The two eighths in this quarter have identical eligibility on the whole, half and quarter tests used here.

Increase the compulsory length at 7 in each large region by $1/7$ on $q=0$ from 112. With $z=0,1$ for the two large regions, the new length $b/7$ is given by

$$
b=[q\text{ even}]+[q=0]+z(1+[3\mid j]).
$$

The high and pure bounds use the same common digit correction with the updated length, and $b+1+z$ never exceeds six. No separate mixed credit is taken. In the address comparison assume odd $q$ at 88 or at 396, separately for each $y$. Neither comparison uses the location being proved in the other one. No physical input from either 88 or 396 is needed here.

A cover requires a nonpositive normalized comparison. The four margins are positive. They prove the claim.

## Verification

The [verifier](check.py) uses 482 regional tests with 24 union tests. The [audit](audit.txt) enumerates 288 nominal placements of 112, 88, 396 and 270 after normalizing 126, and checks 4,374 physical cells. The [fast](fast.txt) and [signed](signed.txt) minima in units of $10^{-15}$ are 590315008 and 590315012 respectively in `88-0`.

Use the [external inputs](../choice389/README.md#replay) and [accelerators](../more198Z/README.md#replay), then run here with assertions enabled.

~~~sh
python3 -B audit.py | diff -u audit.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
~~~
