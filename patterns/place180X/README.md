# Two remaining positions for 180 when 270 has even residue

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and estimates of the separation of the two pairs](../thirdX/README.md#conditional-theorem). In word `0100100`, geometry `555T` and orientation `111`, put 150 in the progression of 30 modulo 6 and 210 in the progression of 42. Suppose 270 has even residue.

**The class at 180 either lies in the progression of 30 on the half of 28 or belongs to transformed region 5.** Its transformed address is therefore 0 or 11 modulo 12. In the latter case [180 and 270 agree modulo 9 and differ modulo 5](../meet5X/README.md).

## Proof

Use [the placement table at 180](../thirdX/README.md#proof). Its D and A are the two stated possibilities. Suppose the position is R, E or F. Use the same positions and coefficients as in that proof, with one change. The two pairs must now occupy **different** thirds of the progression of 42. Normalize 126 and 378 to third 0 with 378 on ninth 0. Put the common third of 198 and 396 at 1. Indeed the exchange of thirds 1 and 2, transporting the descendants and the position of 180, preserves every other prescribed address. In E and F all three positions of the third of 180 are tested after the normalization.

In the notation of [the fifth individual condition](../thirdX/README.md#counting-the-fifth-individual-condition-at-7), keep the individual count at 7 and use the following count at 11 in the progression of 42.

```math
c=2+[t\equiv q\bmod4]+[j\equiv1\bmod3](1+[t\equiv h\bmod2])+[s=\mathrm{I}][t=3].
```

Keep 180 unmarked in R. In E and F add 200 thousandths to the individual length at 5 on the corresponding half and third and recompute the mixed bands. Take the same grouped intersection saving and rectangle of 462, with the same truncation of the effective multiplicity at high and pure terms.

Use the tags `qXLihdsu` of the preceding proof. For each of the six triples $(q,i,h)$ try R once, E three times and F three times. Use U with 352 unrestricted except for $(3,0,1)$ in F, where we distinguish N and I at 352 as in [the split at 352](../outsideX/README.md#the-first-exclusion). This gives $6(1+3+3)+3=45$ cases. The new lists for `3XL01FN1` and `3XL01FI1` are specific to the third shared by 180 with 198 and 396. All 45 margins are strictly positive, excluding R, E and F.

## Verification

The [verifier](check.py) combines [ten new lists](weights.gz) with [previous lists](../thirdX/weights.gz) and recalculates the coefficients in 6,172 regional tests. Both [fast](fast.txt) and [signed](signed.txt) arithmetic give the minimum floor 2178723778 at `3XL01FI2` in units of $10^{-15}$. The [audit](audit.py) checks [1,416,240 address projections and 105,444 physical cells](audit.txt) with multiplicity. The [price check](review.py) directly integrates [28,435 prices in 55 distinct clipped tests](review.txt).

After reproducing [the supporting table](../supportX60V/README.md#verification) use [the external inputs and evaluators](../grouped40V/README.md#verification) from this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
