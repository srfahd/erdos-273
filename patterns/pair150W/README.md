# Two excluded lifts when 270 lies with 42

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and estimates used to place 250](../odd250W/README.md#conditional-theorem). Thus the geometry is `555T` in word `0100100`, orientation `101`, with 150 in the progression $R_0$ of 30 and 210 in the progression $R_1$ of 42 modulo 6. Suppose 70, 100, 150 and 210 all agree modulo 5 and 270 lies in $R_1$. There are no further hypotheses on the two witness sets.

**The quarter of 88 differs from that of 40. The moduli 240 and 420 occur in $R_0$ or $R_1$, 280 occurs with odd residue and 330, 336 and 378 occur in $R_1$. All six have private points.**

## Representatives and physical data

[Both 250 and 270 are odd](../odd250W/README.md). Their parity corresponds to even $x$ after the usual normalization. On $R_z$ write $x=2t$ and $x\equiv z+3j\bmod27$. Put 40 on quarter 1 of $t$, and 126 in third 0 of $R_1$. Permuting the two even quarters leaves three choices $q=0,1,3$ for the quarter of 88. The ninth of 270 can be taken to be 0 if its third is that of 126 and 1 otherwise. These give B and C respectively. Only the regional restrictions on 126 and 270 enter the address maxima.

Write $o=[t\text{ odd}]$ and $j_*=0,1$ for B, C. The compulsory length at 5 in thousandths and counts at 7 and 11 before marking are

```math
\begin{aligned}
a&=208+240[\,z=0\,]+40o+200[\,t\bmod4=1\,]
   +200[\,z=0\,](1-o)+200[\,z=1\,][\,j=j_*\,],\\[2pt]
b&=1-o+z(1+[\,j\bmod3=0\,]),\\[2pt]
c&=1+z+[\,t\bmod4=q\,].
\end{aligned}
```

The [witness in the half of 100](../close111/README.md) ensures that 100 and 150 differ modulo 25. Thus $k=1-z+o$ distinct lifts of the common digit modulo 5 are forbidden to 70 on each physical fibre. On $R_1$ the same exclusions apply to 210. The two labels have distinct targets at 7 by [agreement and privacy](../agree101W/README.md). They use a single event at 5 there.

## High, pure and mixed terms

Apply [the shortening of the first event](../share100T/README.md#shortening-the-first-event) only to the high and pure bounds. At cap $d/1000$ in the 5 coordinate let $v=200/(1000-d)$. The shortened width is

```math
\max\left(\frac v5,\frac{5-k}{5}v-\frac{(d-a)_+}{1000-d}\right).
```

The [first-region calculation](../cut100W/check.py) is used with all its additional marks and reductions zero. The [second-region calculation](../proper100W/check.py) uses the single joint event of 70 and 210. There is no mixed saving added to the margin.

For mixed prices take $r$ from the table if the cap satisfies the indicated bound. Otherwise use $r=0$, also used outside the table. The depth $l$ and index $u$ specify $t\equiv u\bmod 2^{l-1}$.

| Region and tests | Bound on $d$ | $r$ |
|---|---:|---:|
| 0, whole region | 440 | 1 |
| 0, even $t$ | 640 | 1 |
| 0, odd $t$ | 480 | 2 |
| 1, quarter 1 or a subset | 448 | 1 |
| 1, other tests contained in odd $t$ | 248 | 1 |

When $r>0$, every physical fibre has $a\ge d$ and $k\ge r$. We may take the common event at 5 to have width at most $(5-r)v/5$. Use the [whole-test lift argument](../ninthFV/README.md#lift-restrictions-on-a-whole-test). On complete inputs there is no suppression. All other comparison lengths are constant or have an endpoint outside the open interval $(v/5,v)$. The integral is therefore a mixture of the costs at widths $v$ and $v/5$ with weights $1-r/4$ and $r/4$. In the second cost change the exponent of 5 on 70 in $R_0$, and on both 70 and 210 in $R_1$, to two. Their addresses are unchanged. In $R_1$ take both first in the order, using grouped prices for the first endpoint and ordinary prices for the second. The latter charges both labels, which have identical support there. No shortening in the ternary direction is used. Each endpoint can be compressed separately. The verifier rounds the weighted upper prices upwards.

## Address restrictions

Take the [loss of moving one label at a time](../more100W/README.md#five-consequences-of-each-of-seven-comparisons), recomputed with no restrictions on any of the six labels. The last character of a tag selects the list for its quarter. For quarter 1, list A gives a positive margin directly. For quarter 0, A gives a positive margin for each of the six violations separately. For quarter 3, A tests the five labels other than 330 and X tests 330. Include the zero price for absence in every violating maximum. Thus all six restrictions hold simultaneously. Deleting any redundant one of the six would preserve the hypotheses and contradict its necessity.

## Verification

The [verifier](check.py) uses [four lists](weights.gz) and eight comparisons with 1,264 regional tests per arithmetic mode. The least margin at `3BX` is 2,610,717,579 units of $10^{-15}$ in [fast mode](fast.txt) and 2,610,717,580 in [signed mode](signed.txt). The [audit](audit.py) checks [108 assignments, 251,776 projected residues and 21,852 physical cells](audit.txt) with multiplicity. The [price review](review.py) forms the rectangular strips directly and uses the low-level integer kernels on each endpoint. The [134,420 prices](review.txt) have 1,012 differences of one unit, all from rounding upwards before taking the mixture. Use the same external inputs and compiled evaluators as for [the placement of 250](../odd250W/README.md#verification).

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
