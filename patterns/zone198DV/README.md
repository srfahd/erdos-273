# Locating the pair at 198 and 396 in the small grid

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and hypotheses of the four-placement theorem](../fourOddDV/README.md#conditional-theorem). Take word `0100100`, geometry `555T` and orientation `111`. Write $R_0,R_1$ for the progressions modulo 6 of 30 and 42, and $H$ for the half of 28. Put 150 in $R_0$ and 210 in $R_1$. Let 70 and 210 have the digit of 60 modulo 5. Suppose the classes at 112, 240, 250 and 270 have odd residues, 270 has a private point, and 330 is in $R_1$.

**If 198 is absent or outside $R_1$, both 198 and 396 must occur in transformed region 5. Each has a private point.**

## Two comparisons

Use the [sixteen normalized prefixes and all four required placements](../fourOddDV/README.md#proof). Impose transformed residue 0 modulo 4 on 280, residue 4 modulo 12 on 336 and residue 4 modulo 6 on 378 and 462. Keep 280 and 336 unmarked. Append the letter A or B and the normalized ninth of 378.

* In A suppose 198 is absent or outside both $R_1$ and region 5. Restrict its maximum cumulative price to transformed residues different from 4 and 5 modulo 6. Leave 396 unrestricted.
* In B use the conclusion of A to restrict 198 to transformed region 5. Suppose 396 is absent or outside region 5. Restrict its price maximum to residues different from 5 modulo 6.

An absent class can be assigned a nominal violating address by nonnegativity. The two labels are unmarked and have their full mixed prices. No relation between their thirds or digits at 11 is used.

## The ninth of 378

Write $x=2t$ on the large parity and $x\equiv1+3j\bmod27$ on $R_1$. The normalized third of 126 is 0. Denote by $u$ the ninth of 378. Permute the other two thirds when allowed by 270, and within each third permute sibling ninths while preserving the ninth of 270 if present in $R_1$. Transport all finer placements as well. This gives the following representatives.

| Second character | Ninth of 270 in $R_1$ | Possible $u$ |
|---|---|---|
| B | 0 | 0, 1, 3 |
| C | 1 | 0, 1, 2, 4 |
| D or F | absent from $R_1$ | 0, 1 |

In $R_1$ add one individual condition at 7 on ninth $u$. With $(q,i)$ the quarter of 88 and eighth of 112 the individual counts at 7 and 11 are now

```math
\begin{aligned}
b&=1+[t\equiv0\bmod2]+[t\equiv i\bmod8]+[j\equiv0\bmod3]+[j=u],\\[2pt]
c&=2+[t\equiv q\bmod4].
\end{aligned}
```

Use the [rectangle at 462](../markRightFV/README.md#the-rectangle-of-462) and the [five-condition rule](../thirdX/README.md#counting-the-fifth-individual-condition-at-7). Retain the grouped pair 70 and 210 with effective multiplicity $\min(2,6-b)$ in the high and pure bounds. Keep multiplicity two in the mixed intersection saving with 330. The compulsory length at 5 is at most 648 thousandths. Keep the original mixed prices of 330, 378 and 462. The comparison in $R_0$ including the clipped prices and credits is unchanged.

Every margin in both stages is positive, proving the locations. Removing a redundant class at either label preserves the hypotheses, including privacy of 270. This gives both private points.

## Verification

The [verifier](check.py) uses [sixteen lists](weights.gz) in 88 comparisons with 6,443 regional tests per mode. It reuses each B list for C and each D list for F, recalculating prices and physical counts. Normalize the base and credit separately by total regional weight, round each down in units of $10^{-15}$ and sum. The smallest final floor is 5621090777 at `0DL0A1` in [fast mode](fast.txt) and [signed mode](signed.txt).

The [audit](audit.py) checks [36 raw positions for 378, 2,769,536 projected addresses and 137,322 physical cells](audit.txt) with multiplicity. The [direct integration](review.py) checks [14,476 prices on 28 distinct clipped tests](review.txt).

Reproduce [the four placements](../fourOddDV/README.md#verification) first. Use [the external inputs and evaluators](../grouped40V/README.md#verification) from this directory with assertions enabled.

```sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
```
