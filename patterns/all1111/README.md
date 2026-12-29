# Exclusion of the orientation 1111 in 333D

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with 88 absent or even. **Orientation `1111` is impossible in `333D`.** The proof includes all positions of 112, 352, 448, 180, 240 and 420, with no restriction on the destination of 198 in the conclusion.

The [six coordinates](../thirds0103/status.md#counting-the-remaining-assignments) in this tuple are $(3,3,3,5,5,0)$. Thus 108, 162 and 486 occupy region 3, 96 and 192 occupy region 5, and 256 has odd original residue. Use [the retained rows](../lift331/README.md#transfer-to-333d) and the [support bound for unlisted moduli](../tail355/README.md). Both large regions keep 81 rows of width 128 before subdivision. Region 3 keeps 14 rows of width 48 and 27 rows of width 16. Region 5 keeps 54 rows of width 36.

Write $x=2q$ for the transformed large parity. In this orientation 28 uses even $q$, 40 uses $q=1\bmod4$, and 60 and 100 use odd $q$. The label 270 is in region 1. Use the [three alternatives at 112](../extend355/README.md#proof-of-the-comparison). The last two letters specify the parities of 352 and 448, with L for large and S for small.

## The first letter

The [ordinary calculation](confirm.py) excludes F and S, leaving the other two letters free. S allows 112 on the small parity or absent. F puts it on the large parity in the half opposite 28. Include the price of 112 at one compatible address in either case. In E, normalize 112 at $q=0\bmod8$ and include its contribution to the physical length at 7. These steps use the [binary normalization](../t355/aligned/README.md#address-of-112).

The same first two comparisons, with their own weights, exclude F and S in `555D-1111`. Here region 5 retains 41 rows of width 48. In region 3, after removing twelve columns per row, retain 27 rows of width 36 and 27 of width 4. In both assignments a single large-parity address is used for 256 across all tests.

## The parity string ELS

Use [the eight positions of 180](../double1111/README.md#partition). In the [comparison for ELL](../lift331/README.md) keep only the orders and multipliers, recomputing every cost with the geometry of `333D`, 352 on the large parity and 448 on the small parity.

* The five positions `010`, `100`, `101`, `SN` and `SY` have positive margins directly. In the last two positions 198 ranges outside and inside region 1 respectively.
* In `000`, `110` and `111` apply [the partition H, G and J](../g333/README.md#three-alternatives). On quarter 1 of region 0 neither 180 nor 270 is active. These digit restrictions do not use the parity letters. Recompute the low prices with the stated parities. Compare H using the ELL weights of `331D` and J using the ELL weights of `333D`. Both alternatives are excluded in all three positions. Thus 60 has digit $G$ modulo 5, the common digit of 70 and 210. The digits of 10, 30, 40 and 60 are distinct, and 100 and 150 use distinct lifts of the remaining digit modulo 25.
* The G comparison excludes `110` and `111` with the weights of `G-ELL-11`. In `000` the [two omissions of 70](../g333/README.md#the-digit-of-180-in-000) exclude 180 on $G$, using the weights of `J-ELL-00`. Its private point excludes the digits of 10 and 30. Thus in `000`, 180 has the digit of 40 or of 150.

These restrictions on ELS use no result of the next step.

## Completion

For ELL, ESL and ESS, the [original transfer](../lift331/transfer.txt) and the [digit comparisons](../g333/README.md) leave five positions. The [odd-half calculation](../odd333/README.md) excludes `110` and `111` in ESL. In `000` the original three strings and ELS now have the same restrictions on 60, 100, 150 and 180.

The [count of forbidden residues modulo 25](../case000/README.md) excludes `000` for all four strings. The last two calculations use the same split by 198, 330 and 336. In particular neither calculation assumes that an optional class is present without covering its absence in the partition. This exhausts the twelve parity strings.

## Verification

The [replay](replay.txt) checks four F and S comparisons on two assignments and fourteen ELS comparisons on `333D`. There are 1,860 uses of regional tests, including 815 double events. The minimum normalized margin multiplied by $10^{15}$ and rounded down is 18,761,840,598. The [14 odd-half comparisons](../odd333/replay.txt) and [28 even-half comparisons](../case000/replay.txt) have separate verifiers.

Use [the two external inputs](../choice389/README.md#replay) and run here. Append `--fast --paired` for the optional accelerators. Add `--cross` to check the altered mixed prices with the Python computation.

~~~sh
python3 -Bu confirm.py "$NOTE25" "$UPDATE"
python3 -Bu ../odd333/confirm.py "$NOTE25" "$UPDATE"
python3 -Bu ../case000/confirm.py "$NOTE25" "$UPDATE"
~~~
