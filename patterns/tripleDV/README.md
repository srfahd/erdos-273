# Locating 462 when 198, 378 and 396 lie with 42

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and estimates used for the four placements](../fourOddDV/README.md#conditional-theorem). Take word `0100100`, geometry `555T` and orientation `111`, with 150 in the progression $R_0$ of 30 modulo 6 and 210 in the progression $R_1$ of 42. Let 70 and 210 have the digit of 60 modulo 5. Suppose the classes at 112, 240, 250 and 270 have odd residues, 270 has a private point, and 198, 330, 378 and 396 lie in $R_1$.

**The class at 462 lies in $R_1$ and has a private point.**

Together with [the comparison when 396 is absent or outside this progression](../need462DV/README.md), this removes the hypothesis on 396. The locations of [198](../place198DV/README.md) and [378](../tail378X/README.md) are already necessary after the four parity restrictions and the placement of 330.

## The 688 positions

Suppose 462 is absent or outside $R_1$. Start with the [sixteen normalized prefixes](../fourOddDV/README.md#proof). Write $x=2t$ on the large parity and $x\equiv1+3j\bmod27$ in $R_1$. In `qdLi` the quarter $q$ of 88 and eighth $i$ of 112 have pairs $00,02,10,30$. Normalize 126 to third 0. Append `yueh` for the third $y$ of 198, ninth $u$ of 378, third $e$ and half $h$ of 396.

* B and C place 270 on ninth 0 and 1 of $R_1$, respectively. Use [the 448 positions](../right240X/README.md#from-448-possibilities-to-455-comparisons) before any split at 352. The swaps fix third 0 of 126 and the prescribed ninth of 270. In B take $ye$ in $00,01,10,11,21$ and $u$ in $0,1,2,3$. In C keep all nine pairs and take $u$ in $0,1,2,4$.
* D and F place 270 in $R_0$. Swapping thirds 1 and 2 in $R_1$, and permuting sibling ninths in each third, gives $ye$ in $00,01,10,11,12$ and $u$ in $0,1,2$. This gives another $4\cdot2\cdot5\cdot3\cdot2=240$ positions.

Carry finer descendants throughout. Both halves of 396 are allowed. The earlier case sets are used solely to enumerate these positions.

## Counts and prices

Retain the [four-placement comparison](../fourOddDV/README.md#proof) with the following changes. Require transformed residue 4 modulo 6 at 198, 330 and 378, and $4+6h$ modulo 12 at 396. Allow every residue except 4 modulo 6 at 462. This includes absence by nonnegativity. In particular 280 is restricted only to even transformed parity, 336 and 400 are unrestricted, and 240 has even transformed parity.

On $R_1$ add the individual conditions at 198, 378 and 396. Use

```math
\begin{aligned}
b&=1+[t\equiv0\bmod2]+[t\equiv i\bmod8]+[j\equiv0\bmod3]+[j=u],\\[2pt]
c&=2+[t\equiv q\bmod4]+[j\equiv y\bmod3]
+[j\equiv e\bmod3][t\equiv h\bmod2].
\end{aligned}
```

Thus $b\le5$ and $c\le5$. The compulsory length at 5 is at most 648 thousandths. Apply [the five-condition rule](../thirdX/README.md#counting-the-fifth-individual-condition-at-7) with the mark of 330, omitting the rectangle at 462. For the high and pure bounds the grouped multiplicity from 70 and 210 is $\min(2,6-b)$. Keep multiplicity two for the mixed intersection saving. There are no additional address deductions.

Use [the two unions and the variable discount](../end0BCDV/README.md#where-the-excess-discount-goes). The union at 198 applies when $y\ne e$ and the binary test is contained in half $h$. The union at 126 applies when $u$ is outside third 0. The contribution of 270 to the variation is zero in D and F. The comparison in $R_0$ retains all its credits and clipped prices.

All margins are positive. Removing a redundant class at 462 would preserve the hypotheses, including privacy of 270. This proves the private point assertion.

## Verification

The [verifier](check.py) uses [eighteen lists](weights.gz). Index by the prefix with C replaced by B and F by D, followed by $h$. Replace that last index by H when $q=3$, $h=1$ and $y\ne e$. Recompute the physical counts and prices for every tag. Normalize the base and credit separately by total regional weight, round each down in units of $10^{-15}$ and sum. There are 64,806 regional tests per mode. The least resulting floor at `3CL01011` is 3280228510 in both [fast](fast.txt) and [signed](signed.txt) arithmetic.

The [audit](audit.py) checks [2,592 raw positions, 21,652,736 projected addresses and 1,218,816 physical cells](audit.txt) with multiplicity. The [direct integration](review.py) checks [265,221 union prices and 15,510 clipped prices](review.txt).

Use [the external inputs and evaluators](../even420V/README.md#verification) from this directory with assertions enabled.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
