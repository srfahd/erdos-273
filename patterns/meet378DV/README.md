# The thirds of 126 and 378 when 88 and 112 are both in quarter zero

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the same frame, estimates and hypotheses used to locate the third of 396](../meet198DV/README.md#conditional-theorem). Thus the word is `0100100`, the geometry `555T` and the orientation `111`, with 150 in the progression $R_0$ of 30 and 210 in the progression $R_1$ of 42. The quarter $q$ of 88 and the eighth $i$ of 112 both equal zero in the normalization at 88 and 112.

**The residues of 126 and 378 agree modulo 18 and differ modulo 7.**

## Proof

Use [the coincidence of the thirds of 198 and 396](../meet198DV/README.md) in the [normalized tags](../tripleDV/README.md#the-688-positions) `qdLiyueh`. Thus $y=e$. Put $x\equiv1+3j\bmod27$ on $R_1$. The third of 126 is $j\equiv0\bmod3$ and 378 occupies $j=u\bmod9$. Suppose $u\not\equiv0\bmod3$. This condition and $y=e$ are preserved by the same exchanges of thirds and ninths used for the normalized tags. The remaining cases, allowing both halves $h$ at 396, are as follows.

| Case at 270 | Common third $y=e$ | Ninth $u$ | Count |
|---|---|---|---:|
| B | 0, 1 | 1, 2 | 8 |
| C | 0, 1, 2 | 1, 2, 4 | 18 |
| D | 0, 1 | 1, 2 | 8 |
| F | 0, 1 | 1, 2 | 8 |

Use exactly [the preceding comparison](../meet198DV/README.md#proof) with the same address restrictions, physical counts, clipping, credits and [296 deductions](../all296DV/README.md). The [union rule](../end0BCDV/README.md#where-the-excess-discount-goes) now applies to 126 and 378 throughout $R_1$. Keep 198 and 396 separate.

All 42 margins are positive. Hence 126 and 378 share the same third in $R_1$, which means their residues agree modulo 18. Agreement modulo 7 as well would imply agreement modulo $18\cdot7=126$. This would put the entire class at 378 inside the one at 126, contrary to [the private point at 378](../tail378X/README.md#conditional-theorem).

## Verification

The [verifier](check.py) uses [four integer lists](weights.gz), one for each half in B and C together and one for each half in D and F together. Recompute all prices and deductions for each tag. The 6,033 regional tests give a minimum normalized floor of 2,015,535,462 in units of $10^{-15}$ at `0DL01211` in both [fast](fast.txt) and [signed](signed.txt) arithmetic. The [audit](audit.py) checks [the positions, counts and deductions](audit.txt) independently. The [price review](review.py) checks [the union and clipping](review.txt) by direct integration. Use [the same external files and evaluators](../even420V/README.md#verification) from this directory, with assertions enabled.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
