# Six placements when 70 and 210 use the digit of 150

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and hypotheses of the agreement theorem](../agree101W/README.md#conditional-theorem). Thus the word is `0100100`, the geometry `555T` and the orientation `101`, with 150 in the progression $R_0$ of 30 modulo 6 and 210 in the progression $R_1$ of 42. Suppose that 70 and 210 use the digit of 150 modulo 5. No assumption on the witnessing quarters or on the digit of 100 is needed.

**At least one of 250 and 270 occurs with odd residue. If either is absent or has even residue, the other has an odd residue and a private point, 112 and 240 occur with odd residues, and 198, 330, 336 and 378 all occur in $R_1$.**

## Cases

Use [transformed coordinates](../routes389/README.md#proof) with $x=2t$ on the large parity and $x\equiv z+3j\bmod27$ on region $R_z$. Thus odd original residues correspond to even $x$. The halves $H,K$ have even and odd $t$ respectively. The classes of 28 and 60 are on $H$, those of 40 and 100 on $K$. Write $q$ for the quarter of 88, taking 40 on quarter 1. Permuting quarters 0 and 2 along with all their descendants lets us take $q=0,1,3$. Take [126 on third zero of region 1](../force126T/README.md#conditional-theorem).

Use small addresses for missing labels. The initial character is $q$. The next character specifies the following restrictions.

| Code | 250 | 270 |
|---|---|---|
| D | small | small |
| X | large | small |
| V | small | unrestricted |

The three D comparisons are positive. Thus in X and V the label on the other parity really occurs and has a private point, since a redundant class could be removed without changing the hypotheses and then D would apply.

For X and V the suffix is the placement tested by contradiction. For suffixes 112 and 240 give that label small parity. For 330, 336 and 378 give it any direction outside $R_1$. The same independent test works for 198 when $q=1,3$. For $q=0$ test 198 last and retain the five placements already obtained. Here we also give 378 a ninth and use 330 as an active mark. Only the third of 126 has been fixed on this ternary axis. By permuting thirds and descendants while preserving this third, the ninth of 378 reduces to 0 or 1, the last character after the underscore. Only its region is retained in mixed prices.

## Physical bounds and mixed prices

In the two large regions use individual lengths $a/1000,b/7,c/11$ at 5, 7 and 11. Let $I$ mean the final comparisons of 198 with $q=0$ and let $k$ be the prescribed ninth of 378 there.

```math
\begin{aligned}
a &= 200+240[z=0]+40[t\text{ odd}]+200[t\bmod4=1]\\[2pt]
  &\quad +200[z=0][t\text{ even}]+8[\text{X}],\\[2pt]
b &= [t\text{ even}]+z(1+[3\mid j]+[I][j=k]),\qquad
c=1+z+[t\bmod4=q].
\end{aligned}
```

In $R_1$ group the pair 70 and 210 throughout. They occupy distinct columns at 7 by [agreement and privacy](../agree101W/README.md#proof-by-contradiction). The caps satisfy $2\gamma_7/7\le1$. In the comparisons $I$ add the mark of 330 at 11. Apply [the joint calculation including the mixed credit](../six/events.md) and [the grouped price](../group420/README.md#grouping-the-targets). Keep both the ordinary and [weighted tests in region 3](../fifth180V/weighted3.md).

In $R_0$ the lift of 150 modulo 25 excludes one of the five lifts of the digit of 70. All tests here have cap $d/1000$ at 5 with $d\le a<800$. Write $v=200/(1000-d)$. Each surviving lift has mass at most $v/5$. Apply [the fractional charge at 5](../n5V/README.md#a-fractional-charge-at-5) with one forbidden lift throughout $R_0$. The enlarged event of 70 has capacity $T=4v/5$. Mix all the ordinary prices with weight $3/4$ and the prices obtained by raising the exponent of 5 at 70 from one to two with weight $1/4$. The order, the other exponents and the permitted directions remain fixed. On the full list all other intervals are constant between $v/5$ and $v$ and this target occupies three quarters of that strip. Rounding the average upwards gives the implementation.

Write $U=(1000-a)/(1000-d)$, $V=1-H_7(b/7)$, $Y=1-H_7((b+1)/7)$ and $W=1-H_{11}(c/11)$ in the [event notation](../six/events.md). Since $T\le v\le U$, use the pure coefficient $((U-T)V+TY)W$. For the high factors, apply [the same short-event calculation](../n5V/README.md#high-and-pure-bounds). At joint rank zero of 5 and 7 before the factor at 11, the numerator over the ordinary rank widths is

```math
\max\left(0,(U-v)(V-\gamma_7/7)-T(V-Y)\right).
```

Other ranks use separate factors. The [intersection saving](../six/events.md#mixed-intersection-term) in $R_0$ is $(1-W)(U(1-V)+T(V-Y))$. Indeed the first comparison interval now has length $T$ on the physical list, without any paid suppression. The remaining singleton counts can only increase the saving. Use this credit once before sorting, without a second credit for the shortened lift.

## Verification

The [verifier](check.py) uses [39 integer lists](weights.gz) for 41 comparisons, with 4,667 regional tests per mode. The least margin occurs at `3V112` and is 1415809729 units of $10^{-15}$ in both [fast](fast.txt) and [signed](signed.txt) arithmetic. The [audit](audit.py) checks [1,290,352 direction projections and 111,330 physical cells](audit.txt) with multiplicity. The [price review](review.py) checks the [mixed prices in both large regions](review.txt) by integrating the two lengths before rounding. Use [the same external files and evaluators](../grouped40V/README.md#verification).

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~


## Two more placements

Under the same assumptions, with either 250 or 270 absent or even, **396 and 462 also occur in $R_1$**. For X and V keep the six placements just proved and test either new label outside $R_1$, allowing a nominal address for absence. Use precisely the final comparison above with the physical marks of 378 and 330 in $R_1$. The ninth of 378 again has representatives 0 and 1 because no ternary third other than that of 126 has been fixed on this axis. In particular 198 has a region but no prescribed third and contributes no physical mark.

All eight placed classes have private points. Removing a redundant one would preserve the premise about 250 and 270 and the fixed data of the theorem, so the placement results would require the removed class still to be present.

The [additional verifier](more.py) uses [12 lists](more.gz) for 24 comparisons and 2,400 regional tests per mode. The least margin occurs at `0V396_1` with 5618522855 units of $10^{-15}$ in [fast](more-fast.txt) and [signed](more-signed.txt) arithmetic. The same [audit](audit.py) checks [755,328 projections and 59,364 physical cells](more-audit.txt), with multiplicity. The [price review](review.py) also checks [both large regions](more-review.txt).

~~~sh
for mode in fast signed
do
    python3 -Bu more.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "more-$mode.txt" -
done
python3 -B audit.py --more | diff -u more-audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed --more | diff -u more-review.txt -
~~~
