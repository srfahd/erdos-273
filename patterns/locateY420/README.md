# Locating 330, 396 and 112 when 420 differs from 70 modulo 5

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem), word `0101100` and [geometry `555T`](../loss0100/README.md#geometry). Write $R_0,R_1$ for the original progressions modulo 6 containing 30 and 42, respectively. Suppose the digits of 420 and 70 modulo 5 differ.

**Both 330 and 396 lie in $R_1$, and 112 has odd residue. Each of these three classes has a private point.** There is no assumption on the location of 270.

## Proof

Use [the exceptional half theorem](../join420R1/README.md) to put 420 in $R_1$ on the half of 28. By [the location of 198](../product420/README.md), 198 is in $R_1$. This combines cases Y0 and YX of [the four trials](../limits420/README.md). Use the same coordinates and orientation as the location proof.

First use three tests.

* File 330 excludes any address of 330 outside region 1.
* File 396 puts 330 in region 1 and excludes 396 in region 0.
* File 112 puts 330 in region 1 and excludes the small parity for 112, allowing 396 anywhere.

It remains to exclude 396 on the small parity. Under this assumption and with 330 in region 1, use files 378, 462 and 336 separately. Each excludes its named class outside region 1 without requiring the other two placements.

With all three in region 1, file H excludes 112 on the large parity on the half opposite 28, and file 88 excludes 88 on that opposite half with 112 on the large parity. Therefore 112 and 88 both agree with 28 modulo 4. In the [physical eighths](../unionR1L/README.md#locations) exchange the two quarters on the half of 28 if necessary and then the two eighths in one quarter. This preserves the quarter of 40 and puts 112 on eighth 0. The quarter of 88 can now be either 0 or 2. File N0q excludes the former and file N2q the latter. These local file names refer to the quarter of 88 and impose no location on 270.

An absent class can be assigned a nominal destination in the corresponding exclusion. In particular missing 396 is allowed in file 396. Deleting a redundant 330, 396 or 112 would preserve all hypotheses and contradict the exclusions. The intermediate restrictions on 378, 462, 336 and the binary halves of 88 and 112 apply only inside the contradiction for 396 on the small parity.

## Calculation

Use the [product and union comparison](../product420/README.md#physical-lengths). The address of 198 is confined to region 1 throughout, but no physical length from 198 is used. Nor is there any input from 396 or 270 in the compulsory lengths. All three are kept in the mixed comparison. In the first eight files use

$$
L=208+240[z=0]+40[q\text{ odd}]+200[q\bmod4=1]+200z[q\text{ odd}],
$$

$$
b=[q\text{ even}]+z(1+[3\mid j]),\qquad c=1+z .
$$

These represent lengths at 5, 7 and 11 of $L/1000,b/7,c/11$. In N0q and N2q increase $b$ by $[q=0]+z[j=k]$ from 112 and 378, and $c$ by $[q\bmod4=e]$ from 88, where $e$ denotes its quarter. The ninth $k$ of 378 ranges over 0, 1 and 2 by permuting ninths within thirds. As in the preceding comparison, maximize the high and pure bounds separately over these choices. Keep all addresses of 378 within the region for its mixed price.

Use the union of 70 and 420 in region 1 on tests confined to the half of 28, with 210 in its original relative order. In the high and pure bounds use the two successive cuts on the digit of 70 and the union of both digits, as in the same comparison. The [verifier](check.py) also computes the available intersection credit, with the extra target at 330 used except in file 330. For these ten weight files the integrated credits after minimization are all zero. The base comparisons alone suffice.

The [audit](audit.txt) enumerates 65,536 nominal choices of the regions of 330, 396, 378, 462 and 336 and the transformed residues of 88 and 112 modulo 8 and 16. It checks 2,100 address projections on the nonempty regions, reconstructs the lengths on 15,480 physical cells and verifies the zero credits. The [fast](fast.txt) and [signed](signed.txt) runs contain 968 regional tests, including 51 union tests. Their minimum normalized floors are 1777173809 and 1777173812 in units of $10^{-15}$. All margins are positive, contradicting the nonpositive comparison required of a cover in each excluded case.

## Reproduction

Use the [external inputs](../choice389/README.md#replay) and [accelerators](../more198Z/README.md#replay), then run here with assertions enabled.

~~~sh
python3 -B audit.py | diff -u audit.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
~~~
