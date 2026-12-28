# Locating 162 in the region of 108

**Fahd AfwAllah** · 28 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with 88 absent or even. **The classes at 108 and 162 occupy the same small region. Their original residues agree modulo 6 and differ modulo 27.** Each has a private point by the [previous result](../opposite/locations.md#conditional-theorem).

To prove the first conclusion, suppose the regions differ. The reduction below leaves just two tuples. In `313T` the [comparison using 396 and 330](../m396/README.md) excludes `1111-ESL`. The [four cases at 5](../fine70/README.md) exclude both remaining cells in `313T` and all four in `353T`. This proves the claimed equality of regions. The [octant argument](../oct240/README.md) gives an independent exclusion of `313T-1010Y-ESL`. The width restrictions below are auxiliary and are not needed for this implication.

The transformed regions preserve agreement modulo 6 on this parity. In original coordinates both classes are even and 108 has residue 2 modulo 4 by its private point. If they agreed modulo 27, every point of 162 outside the frame would be 2 modulo 4 and therefore belong to 108. This contradicts the private point of 162. Equivalently, **the two congruence classes are disjoint**, since their moduli have greatest common divisor 54.

## Reduction to two tuples

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with 88 absent or even. Use [the transformed regions](../routes389/README.md#proof). Suppose **162 lies outside the region of 108**. The only possible tuples for 108, 162, 486, 96, 192 and the parity of 256 are then

~~~text
313T   (3,1,3,5,5,3)
353T   (3,5,3,5,5,3)
~~~

In particular, **108 and 486 occupy the same region and differ modulo 27**. Both have private points by the [previous result](../opposite/locations.md#conditional-theorem). Their original residues are even. At a private point of 486 the residue modulo 4 is 2 since the class 0 is in the frame. The same holds for 108. Agreement modulo 27 would therefore put the private point in 108 as well.

## Nine tuples

Write $x,y,z$ for the regions of 108, 162 and 486. By [the first reductions](../opposite/locations.md), 96 and 192 are in $8-x$ and 256 has small parity. This explains the suffix `T` even for $y=1$, where the [coarser notation](../opposite/coverage.py) used `11` or `1S`. There are nine possibilities. If $y=1$ the third coordinate can be 1, 3 or 5. If $y=8-x$ it can be 3 or 5, and `533T` was [excluded already](../by112/533T/replay.txt). The [two proofs for 355T](../t355/joint.md) remove one of the nine.

The [verifier](confirm.py) handles the other eight. Here is its first partition, before any subsequent refinements. Each certificate has a strictly positive margin. The last column gives the minimum normalized margin in units of $10^{-15}$ rounded down.

| Tuple | Files | Tests | Cells excluded out of 168 | Minimum |
|---|---:|---:|---:|---:|
| [311T](311T/replay.txt) | 28 | 2,421 | 168 | 2,387,862,965 |
| [313T](313T/replay.txt) | 42 | 3,391 | 165 | 1,306,587,519 |
| [315T](315T/replay.txt) | 24 | 2,171 | 168 | 216,205,293 |
| [353T](353T/replay.txt) | 36 | 2,870 | 164 | 496,672,629 |
| [511T](511T/replay.txt) | 16 | 1,386 | 168 | 9,590,438,547 |
| [513T](513T/replay.txt) | 14 | 1,177 | 168 | 3,681,666,895 |
| [515T](515T/replay.txt) | 28 | 2,403 | 168 | 2,472,011,506 |
| [535T](535T/replay.txt) | 35 | 2,786 | 168 | 275,466,398 |

## Proof of the comparison

Use the [simultaneous deletions](../opposite/locations.md#comparisons-with-two-small-ternary-destinations). Discard nine, three and one of the widest rows in regions $x,y,z$ respectively. This gives a lower bound on every sorted surviving width even if the deleted rows coincide. On each remaining row remove twelve binary columns in $8-x$ for 96 and 192, and one in each small region for 256. The smallest initial width in a nonempty row is 16. The region of 30 keeps 81 rows. The region of 42 keeps $81-3[y=1]-[z=1]$ rows of width 128 before binary subdivision. The [sorting rule for 77 through 81 rows](../more210/README.md#changes-when-a-large-region-loses-rows) allows the lost rows to be anywhere.

For each of [fourteen orientations](../more70/README.md#comparison) split 112 into three cases. On the transformed large parity write the integer as $2q$, with 28 on the even half of $q$. The codes `E` and `F` mean 112 on that parity with $q$ even or odd respectively. The code `S` is the small parity. Next split each of 352 and 448 by parity `L` or `S`. Thus there are $14\cdot3\cdot2\cdot2=168$ cells. In a filename `L` for 112 covers both `E` and `F`. A missing letter or `A` allows every choice at that position. The script checks multiplicity one off the stated exceptions and zero on them. A missing class may receive a nonnegative price at a nominal destination. For a missing 112 choose `S`, which uses no compulsory length from this class.

An individual `E` or `F` code is used only when 40 is at $q=1\bmod4$. Apply the [binary normalization and compulsory length of 112](../t355/aligned/README.md#address-of-112). The permutation in `E` preserves both halves, including when 60 or 100 has even $q$. Its additional length at 7 is constant down each binary column, so the deletion rule for region 1 still applies. These refinements use [the high and pure discount](../full331/README.md#an-additional-discount-off-the-common-digit) and keep the full mixed price of 70 in region 0. For `1110` use [the 44-unit saving](../t355/joint.md#recovering-the-overlap-at-5) in region 0 for the full region and the half containing 40. Only the ordinary saving is used on the quarter. The [independent expansion](../full331/audit.py) recomputes the high and pure widths before and after the deletions.

The seven remaining cells of this comparison are `1010Y-ESL`, `1010Y-ESS` and `1111-ESL` in `313T`, and all four cells of `1010Y-E` in `353T`. In particular **112 has a private point in the half of 28**. Otherwise remove it and assign it to `S`. The same reasoning forces 352 on the small parity in `313T`. In that tuple 88 has a private point as well, by [replacing 352 with 88](../t355/README.md#conditional-theorem).

A [second comparison](widths.md) determines the residue of 256 modulo 16, the common ternary digit of 108 and 486, and three disjointness conditions.

## Reproduction

Use the [two external inputs](../choice389/README.md#replay) and run from this directory. The [optional accelerators](../digit210/README.md#exact-checks) are selected by adding `--fast --paired`.

~~~sh
for grid in 311T 313T 315T 353T 511T 513T 515T 535T
do
  python3 -Bu confirm.py "$NOTE25" "$UPDATE" "$grid"
done
~~~
