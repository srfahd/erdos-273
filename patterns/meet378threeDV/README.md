# The thirds of 126 and 378 when 88 lies in quarter 3

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and hypotheses used to locate the third of 396](../meet30DV/README.md#conditional-theorem). Take word `0100100`, geometry `555T` and orientation `111`, with 150 in the progression $R_0$ of 30 and 210 in the progression $R_1$ of 42 modulo 6. The normalized quarter of 88 is 3 and the normalized eighth of 112 is 0.

**The residues of 126 and 378 agree modulo 18 and differ modulo 7.**

## The 157 comparisons

By [the calculation at 198 and 396](../meet30DV/README.md) their thirds $y,e$ agree in $R_1$. Put 126 on third 0. Suppose the ninth $u$ of 378 lies outside third 0. Use the same [42 positions](../meet378DV/README.md#proof) `3dL0yueh` with $y=e$ and $3\nmid u$, now for quarter 3. In B, C, D and F there are respectively 8, 18, 8 and 8 positions, including both choices of the half $h$ of 396.

Use [the three suffix digits](../meet30DV/README.md#the-175-comparisons) $k,r,s$ for 336, 400 and 352. In transformed coordinates put $x=2t$ on the large parity. A digit 9 leaves the address free subject to the known locations. Each prescribed $k$ or $r$ specifies $t$ modulo 8. At 352 use $s=8$ outside quarter 3 of 88, including absence, and $s=3$ in sixteenth $t\equiv3\bmod16$. The latter projects to $x\equiv6\bmod16$ in its price.

| Condition | Tags | Suffixes | Comparisons |
|---|---:|---|---:|
| $h=0$ | 21 | `999` | 21 |
| $h=1$, $y=0$ | 9 | `099`, `299`, `499` | 27 |
| $h=1$, $y\ne0$ | 12 | `909`, `929`, `949`, `099`, `219`, `239`, `439`, `413`, `418` with one split | 109 |

In `3DL01211` alone replace `219` by `213` and `218`.

In the second row, interchange sibling eighths 6 and 2 as necessary to normalize the eighth of 336. In the third row, first consider the even eighths of 400. Use 0, 2 or 4 for 400 and leave 336 free. Otherwise use eighths 1 or 3 for 400 and independently 0, 2 or 4 for 336. For 336 in eighth 0 drop the condition on 400. In each split at 352, the eighths prescribed at 336 and 400 are even and 1 respectively. This leaves eighths 3 and 7 interchangeable. Swapping them and then the sibling sixteenths inside eighth 3 as needed gives the stated normalization for 352. All swaps transport finer descendants, preserve the quarter of 88 and the eighth of 112, and leave the ternary digits unchanged.

## Physical counts and prices

Use [the comparison in quarter 3](../meet30DV/README.md#physical-counts-and-prices) with the price of 180 restricted to $x\equiv0,4\bmod6$ by [its location](../active180Q/README.md). Leave 180 unmarked. In $R_1$ write $x\equiv1+3j\bmod27$. Include the prescribed mark of 336 in the count at 7,

```math
b=1+[t\equiv0\bmod2]+[t\equiv0\bmod8]+[t\equiv k\bmod8,\ k\ne9]
   +[j\equiv0\bmod3]+[j=u].
```

The last two indicators are disjoint, so $b\le5$. Add 40 thousandths to the individual length at 5 on each prescribed eighth of 400 in $R_1$ whenever the result is at most 648 thousandths. For $s=3$ increase the count at 11 on sixteenth 3 in both progressions. The resulting count at 11 is at most six. Keep the original credits and clipped prices in $R_0$. All prescribed marks retain their full mixed prices. In the [296 additional deductions](../all296DV/README.md) omit 336 when $k\ne9$ and omit 352 when $s=3$.

Use [the ternary union of 126 and 378](../end0BCDV/README.md#where-the-excess-discount-goes) in every test in $R_1$, placing the excess discount on the outer five ninths. The union of 198 and 396 is inactive since $y=e$.

Every margin is positive. Equality of thirds gives equality modulo 18. Agreement also modulo 7 would put the entire class at 378 inside that at 126, contradicting [the private point at 378](../tail378X/README.md#conditional-theorem).

## Verification

The [verifier](check.py) uses [29 integer lists](weights.gz). Share lists between B and C, and between D and F. For $h=1$ use one list per suffix in each group, except for a separate list at `3CL01211929`. For $h=0$ use one list per group when $y\ne0$ and $y\not\equiv u\bmod3$, and one more per group otherwise. Recompute the prices and counts at each placement. Normalize the base, credit and each increment separately by the total regional weight, round each down in units of $10^{-15}$ and sum.

There are 23,521 regional tests per mode. The least resulting floor at `3DL01211909` is 2073184151 in both [fast](fast.txt) and [signed](signed.txt) arithmetic.

The [audit](audit.py) checks [144 raw ternary positions and 44,352 binary placements on the normalized tags](audit.txt) as well as the price domains, physical cells and deductions. The [price review](review.py) checks [187,671 union and 13,442 clipped prices](review.txt) by direct integration. From this directory use [the external inputs and evaluators](../even420V/README.md#verification).

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~

## Both coincidences

Under the common assumptions on the family `0100100`, `555T`, `111` with 150 in the progression of 30 and 210 in the progression of 42, write $a_m$ for the residue at modulus $m$. Applying the preceding results to [the three remaining placements of 88 and 112](../freeQ1DV/README.md) gives

```math
\begin{aligned}
a_{198}&\equiv a_{396}\pmod{18}, & a_{198}&\not\equiv a_{396}\pmod{11},\\[2pt]
a_{126}&\equiv a_{378}\pmod{18}, & a_{126}&\not\equiv a_{378}\pmod{7}.
\end{aligned}
```

| Pair | At 198 and 396 | At 126 and 378 |
|---|---|---|
| `00` | [108 comparisons](../meet198DV/README.md) | [42 comparisons](../meet378DV/README.md) |
| `02` | [108 comparisons](../meet02DV/README.md) | [126 comparisons](../meet378twoDV/README.md) |
| `30` | [175 comparisons](../meet30DV/README.md) | [157 comparisons](#the-157-comparisons) |

Each row eliminates 108 of the 172 positions with distinct thirds at the first pair and 42 more with distinct thirds at the second pair. This leaves 22 positions per row. The two common thirds need not coincide with one another.
