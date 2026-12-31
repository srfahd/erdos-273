# Locating 198 on the four-odd branch

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and estimates used for the four placements](../fourOddDV/README.md#conditional-theorem). In word `0100100`, geometry `555T` and orientation `111`, put 150 in the progression $R_0$ of 30 modulo 6 and 210 in the progression $R_1$ of 42. Let 70 and 210 agree with 60 modulo 5. Suppose the classes at 112, 240, 250 and 270 have odd residues, 270 has a private point, and 330 is in $R_1$.

**The class at 198 occurs in $R_1$ and has a private point.**

## Proof

Suppose 198 is absent or outside $R_1$. Apply [the four simultaneous placements](../fourOddDV/README.md) and [the location of both 198 and 396](../zone198DV/README.md). In the price maxima require transformed residue 5 modulo 6 for both members of this pair. Keep the restrictions on 280, 336, 378 and 462, respectively 0 modulo 4, 4 modulo 12 and 4 modulo 6 for the last two.

Use the sixteen four-character prefixes `qdLi` of the four-placement comparison. Keep the [physical comparison with the rectangle of 462](../zone198DV/README.md#the-ninth-of-378), now omitting the mark of 378 from the physical counts. Its full mixed price remains. Explicitly, in $R_1$ write $x=2t$ and $x\equiv1+3j\bmod27$ in transformed coordinates with 126 on third 0. Use the individual counts at 7 and 11

```math
\begin{aligned}
b&=1+[t\equiv0\bmod2]+[t\equiv i\bmod8]+[j\equiv0\bmod3],\\[2pt]
c&=2+[t\equiv q\bmod4].
\end{aligned}
```

Thus $b\le4$ and $c\le3$. Retain both members of the grouped pair 70 and 210 in every bound in $R_1$, the marked event at 330 and the mixed intersection saving. The counts, credits and clipping on $R_0$ are unchanged. The small regions use their original profiles and prices. No relation between the two thirds of 198 and 396, or between the thirds of 126 and 378, is needed.

All sixteen margins are positive. Removing a redundant class at 198 would preserve the hypotheses, including privacy of 270. This proves the private point assertion.

## Verification

The [verifier](check.py) uses [eight integer lists](weights.gz) on 766 regional tests per mode. It reuses the B lists for C and the D lists for F, recalculating the prices and physical counts. Normalize the base and credit separately by total regional weight, round each down in units of $10^{-15}$ and sum. The smallest final floor is 3461998732 at `1DL0` in both [fast](fast.txt) and [signed](signed.txt) arithmetic.

The [audit](audit.py) checks [503,552 projected addresses and 18,396 physical cells](audit.txt) with multiplicity. The [direct integration](review.py) checks [4,136 prices for eight distinct clipped tests](review.txt).

Reproduce [the placement of both labels in the small grid](../zone198DV/README.md#verification) first. Use [the external inputs and evaluators](../grouped40V/README.md#verification) from this directory with assertions enabled.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~

## Combined replay

After the four parity restrictions and the placement of 330, the [combined check](replay.py) covers [120 comparisons and 8,447 regional tests](check.txt) per arithmetic mode. It verifies both placement stages at every representative ninth of 378. With `--full` it regenerates all twelve transcripts. Run from this directory.

~~~sh
python3 -B replay.py | diff -u check.txt -
python3 -B replay.py --parallel 4 --full "$NOTE25" "$UPDATE"
~~~

The [union](../union55DV/README.md), [quarter](../quarter55DV/README.md), [height](../height55DV/README.md) and [position](../avoid40Q/README.md) tests are independent checks of necessary conditions under the excluded assumption. They are unnecessary for this shorter proof.
