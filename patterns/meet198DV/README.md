# The thirds of 198 and 396 when 88 and 112 are both in quarter zero

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and hypotheses used to locate 462](../tripleDV/README.md#conditional-theorem). Take word `0100100`, geometry `555T` and orientation `111`. Use the progression $R_0$ of 30 and the progression $R_1$ of 42. In [the normalization at 88 and 112](../fourOddDV/README.md#proof) let the quarter $q$ of 88 and the eighth $i$ of 112 both be zero.

**The residues of 198 and 396 agree modulo 18 and differ modulo 11.**

## Proof

Use [the placement of 462](../tripleDV/README.md), the locations of [280](../half280Q/README.md) and [336](../even336DV/README.md) and [the parity of 400](../parity400Q/README.md). Write $x=2t$ on the large parity and $x\equiv1+3j\bmod27$ in $R_1$. In the [normalized tags](../tripleDV/README.md#the-688-positions) `qdLiyueh` the classes at 198 and 396 lie on $j\equiv y$ and $j\equiv e$ modulo 3 respectively.

Suppose $y\ne e$. The exchanges of thirds used for the normalization preserve this condition. The remaining positions have the following counts, allowing both halves $h$ at 396.

| Case at 270 | Ordered pairs $ye$ | Ninth $u$ of 378 | Count |
|---|---|---|---:|
| B | 01, 10, 21 | 0, 1, 2, 3 | 24 |
| C | All six unequal pairs | 0, 1, 2, 4 | 48 |
| D | 01, 10, 12 | 0, 1, 2 | 18 |
| F | 01, 10, 12 | 0, 1, 2 | 18 |

Apply [the comparison with 296 deductions](../all296DV/README.md) with the same physical counts, clipping, unions and credits. Use transformed addresses 4 modulo 6 at 462 and 0 modulo 4 at 280. Require address 4 modulo 12 at 336 and even transformed parity at 400. Neither 336 nor 400 has an additional physical mark. At 336 apply the deduction on its allowed addresses and retain the zero option. All 108 margins are positive.

This forces the same third in $R_1$, hence equality modulo 18. The permutations of the ternary digits used here preserve equality of thirds, and the original classes have the same parity. If their residues also agreed modulo 11, they would agree modulo $18\cdot11=198$. Then the class at 396 would be contained in the one at 198, contradicting [the private point at 396](../place396DV/README.md#conditional-theorem).

## Verification

The [verifier](check.py) uses [four lists](weights.gz), one for each half in B and C together and one for each half in D and F together. Recompute the prices and all deductions for each tag. The 14,058 regional tests give a minimum normalized floor of 32,699,308,197 in units of $10^{-15}$ at `0DL01020` in both [fast](fast.txt) and [signed](signed.txt) arithmetic. The [audit](audit.py) checks [the positions, counts and deductions](audit.txt) independently. The [price review](review.py) checks [the unions and clipping](review.txt) by direct integration. Use [the same external files and evaluators](../even420V/README.md#verification) from this directory, with assertions enabled.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
