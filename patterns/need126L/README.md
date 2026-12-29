# A private point at 126 and seven more necessary positions in NG-A

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem), word `0101100` and [geometry `555T`](../loss0100/README.md#geometry). Write $R_0,R_1$ for the original progressions modulo 6 containing 30 and 42 respectively.

**The class at 126 occurs in $R_1$ and has a private point there.** In particular its digit at 7 differs from that of 42.

If 250 is absent or has even residue, **112 has odd residue and 198, 330, 336, 378, 396 and 462 occur in $R_1$**. Each of these seven classes then has a private point.

## Proof

If 250 has odd residue, [the B comparisons](../caseB555T/README.md) already give the conclusion at 126. Otherwise [the shorter interval at 5](../stripG/README.md) implies that the digit of 100 at 5 differs from the common digit $G$ of 70 and 210. This leaves `NG-A`.

Use exactly the [joint width and ordinary mixed comparison for NG-A](../caseB555T/README.md#joint-width-at-5-and-7), with the binary orientation `111`. There is no additional mixed credit. The [verifier](check.py) uses the following order.

1. In `126.gz` disallow region 1 for 126. The positive margin forces 126 into region 1.
2. In `198.gz` use 126 there and disallow region 1 for 198. The positive margin forces 198 into region 1.
3. For each of 112, 330, 336, 378, 396 and 462 separately, use 126 and 198 in region 1. Disallow the large parity for 112 in its file. For each of the other five disallow region 1 in its file. All six margins are positive.

In steps 2 and 3 include the physical length $1/7$ at 7 from 126 on the first third of region 1. A permutation of thirds achieves this normalization. Leave the address within the region free in the mixed comparison. We do not count any additional physical length from 198 or the six labels of step 3. Thus there are no assumptions about relative thirds. Every disallowed location test includes absence by allowing a small location.

A cover requires a nonpositive comparison. The minimum normalized floors, attained for 336, are 2599717994 and 2599717995 in units of $10^{-15}$ in the [fast](fast.txt) and [signed](signed.txt) runs. Deleting any one redundant class from these conclusions would preserve the frame, word, geometry and parity condition on 250. This gives the private points. Agreement with 42 modulo 7 would make 126 redundant in $R_1$.

The [audit](audit.txt) enumerates 32,768 nominal choices of the parity and regions of the eight labels, checks 4,352 address projections and recomputes 11,484 physical entries in 759 regional tests.

## Reproduction

Use the [external inputs](../choice389/README.md#replay) and [accelerators](../more198Z/README.md#replay), then run here with assertions enabled.

~~~sh
python3 -B audit.py | diff -u audit.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
~~~
