# Locating 270 when 40 and 150 agree modulo 5

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and estimates of the agreement theorem](../agree101W/README.md#conditional-theorem). Thus the word is `0100100`, the geometry `555T` and the orientation `101`, with 150 in the progression $R_0$ of 30 modulo 6 and 210 in the progression $R_1$ of 42. Suppose that 40 and 150 agree modulo 5.

**The class of 270 lies in $R_0$ and has a private point.** There is no assumption on the digit of 100 modulo 5.

## Proof

In the [transformed coordinates](../routes389/README.md#proof) write $x=2t$ on the large parity. Use quarter 1 of $t$ for 40. On that quarter 40 covers 150, so the first [witness set](../liftR1/README.md#two-tests-on-the-same-grid) misses 1. By [the three-quarter theorem](../closeCross/README.md) the two sets are therefore `023` and `0123` in order. Apply [the placements through 198](../place198W/README.md) and their cited results. In particular 250 and 280 are odd, 198 and 330 lie in $R_1$, and 420 has transformed residue 0, 4 or 10 modulo 12. The class of 270 lies in one of the two regions.

Suppose 270 is in $R_1$. Use the [two representatives](../initial023W/README.md#proof) B and C for its ninth, 0 or 1 respectively, after putting 126 on third 0. Take the quarter of 88 to be 0, 1 or 3 by permuting quarters 0 and 2. For quarters 0 and 1 use only this information. For quarter 3 proceed as follows.

* X tests 336 absent or outside the even half of $t$ in $R_1$, by allowing all transformed residues other than 4 modulo 12.
* With that possibility excluded, put 336 on eighth 0 of $t$ by permuting the two even quarters and their respective pairs of eighths. This preserves quarters 1 and 3, the compulsory halves and both witness sets. Its transformed address is then 16 modulo 48. The final digit of the tag is the third of 198. For B it suffices to take 0 or 1 since the two thirds off 126 can still be permuted. For C use all three thirds.

Transport descendants in every permutation. No mixed address is fixed by the third of 198 or the ninth of 270, both of which enter the physical counts.

## Coefficients and credits

Use [the grouped pair of 70 and 210](../agree101W/README.md) throughout $R_1$ and the single mark of 70 throughout $R_0$. With $j$ the ninth in region $z$ and $r$ the quarter of 88, the individual length in thousandths at 5 is

```math
a=208+240[z=0]+40[t\text{ odd}]+200[t\bmod4=1]
+200[z=0][t\text{ even}]+200[z=1][j=j_{270}].
```

Count one individual at 7 for each active member of 28, 42, 126, and at 11 for each active member of 22, 66, 88. Thus the counts are $[t\text{ even}]+z(1+[3\mid j])$ and $1+z+[t\bmod4=r]$. In the five comparisons marking 336, add one at 7 in eighth 0 of $R_1$ and one at 11 on the chosen third of 198 in that region.

In $R_0$ use [the singleton saving](../left60W/README.md#physical-counts-and-prices) with $s=40[t\bmod4=1]$ for the repeated lift of 150. Use the resulting $a-s$ in physical bounds and the full nominal singleton inputs for mixed prices. At cap $d/1000$ retain only the credit

```math
\frac{(a-d)_+-(a-s-d)_+}{1000-d}.
```

In $R_1$ keep $a$ unchanged, add a mark at 11 for 330 and use [the joint calculation](../halves02/README.md#one-pair-and-additional-marks), including its mixed saving. In either region the adjusted length at 5 is at most 648 and the counted columns at 7, including the marks, number at most six. All tests in $R_1$ meet the cap condition for the pair. Average the two regions' credits on their respective physical fibres before sorting and round the aggregate credit down separately from the normalized base.

[All margins](signed.txt) are positive. This excludes $R_1$. If 270 were redundant, deleting it would preserve the agreement of 40 and 150. The witness sets would again be `023` and `0123`, contradicting [the necessity of 270](../initial023W/README.md).

## Verification

The [verifier](check.py) uses [four lists](weights.gz) for 11 comparisons and 1,726 regional tests per mode, 453 grouped. The least floor at scale $10^{-15}$ occurs at `3C1` and equals 4787131779 in [fast mode](fast.txt) and 4787131780 in [signed mode](signed.txt). The [audit](audit.py) checks [15,552 nominal placements, 346,192 address projections and 39,474 physical cells](audit.txt) with multiplicity. The [price review](review.py) independently integrates the mixed prices of both large regions. Use [the same external files and evaluators](../same60W/README.md#verification).

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
