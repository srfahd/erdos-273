# Locating 462 when 198 and 378 lie with 42 but 396 does not

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and estimates used for the four placements](../fourOddDV/README.md#conditional-theorem). In word `0100100`, geometry `555T` and orientation `111`, put 150 in the progression $R_0$ of 30 modulo 6 and 210 in the progression $R_1$ of 42. Let 70 and 210 agree with 60 modulo 5. Suppose 112, 240, 250 and 270 have odd residues, 270 has a private point, 198, 330 and 378 lie in $R_1$, and 396 is absent or lies outside $R_1$.

**The class at 462 lies in $R_1$ and has a private point.**

## Proof

Suppose 462 is absent or outside $R_1$. Use the [sixteen normalized prefixes and physical counts](../fourOddDV/README.md#proof) with the following replacements in the price maxima. Impose transformed residue 4 modulo 6 at each of 198, 330 and 378. Allow all residues other than 4 modulo 6 at both 396 and 462. These maxima include absence since prices are nonnegative. At 280 impose transformed even parity alone, and leave 336 unrestricted.

In $R_1$ write $x=2t$ and $x\equiv1+3j\bmod27$ in transformed coordinates with 126 on third 0. For a tag `qdLi` use the individual counts at 7 and 11

```math
\begin{aligned}
b&=1+[t\equiv0\bmod2]+[t\equiv i\bmod8]+[j\equiv0\bmod3],\\[2pt]
c&=2+[t\equiv q\bmod4].
\end{aligned}
```

Thus $b\le4$ and $c\le3$. The classes at 198 and 378 retain their full mixed prices. They contribute no mark, so their ternary positions need no specification. Keep the grouped pair 70 and 210, the mark at 330 and the mixed intersection saving. There is no rectangle contribution from 462. The counts, credits and clipping on $R_0$ are unchanged.

All sixteen margins are positive. Removing a redundant class at 462 would preserve the hypotheses, including privacy of 270. This proves the private point assertion.

## Verification

The [verifier](check.py) uses [eight integer lists](weights.gz) on 1,082 regional tests per mode. It reuses the B lists for C and the D lists for F, recalculating prices and physical counts. Normalize the base and credit separately by total regional weight, round each down in units of $10^{-15}$ and sum. The smallest final floor is 3269191607 at `3DL0` in both [fast](fast.txt) and [signed](signed.txt) arithmetic.

The [audit](audit.py) checks [503,552 projected addresses and 21,276 physical cells](audit.txt) with multiplicity. The [direct integration](review.py) checks [7,238 prices for 14 distinct clipped tests](review.txt).

Use [the external inputs and evaluators](../grouped40V/README.md#verification) from this directory with assertions enabled.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
