# Quarter 3 for 240 when 70 and 270 agree in case T30

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and estimates used to locate 270](../rightDistinctW/README.md#conditional-theorem). The word is `0100100`, the geometry `555T` and the orientation `101`. The class at 150 lies in the progression $R_0$ of 30 modulo 6, that at 210 in the progression $R_1$ of 42 and the residues of 70 and 210 differ modulo 5. Suppose 88 occupies quarter 3. Use the [two distinct digits](../restrict70W/README.md) $G$ of 150 and $J$ of 270. Suppose 70 uses $J$ and 100 uses $G$.

**The class at 240 occupies quarter 3. Its digit modulo 5 is either the common digit of 40 and 60, or $J$. In the latter case 352 also occupies quarter 3.**

## The comparisons

Write $D$ for the [common digit](../avoid270W/README.md#the-common-digit-of-40-and-60) of 40 and 60. The digits of 10, 30 and 40, together with $G,J$, exhaust the five digits. By the [placement of 240](../finish240W/README.md) and its [private point](../batchDistinctV/README.md), 240 lies in $R_0$ and differs from 10 and 30 modulo 5. If 240 uses $D$, the same private point excludes the half of 60 and the quarter of 40, leaving quarter 3. We test digits $G$ and $J$.

Use transformed coordinates $x=2t$ on the large parity and $x\equiv z+3j\bmod27$ on $R_z$. Retain the [initial positions](../rightDistinctW/README.md#proof) with 270 on ninth 0 of $R_0$, 126 on third 0 of $R_1$, 88 on quarter 3, 112 on eighth 0 and 336 in $R_1$ on the half of 28. Leave 600 unrestricted.

The four tag symbols specify the digit of 240, the placement of 352, the eighth of 240 and the eighth of 336. For 352 use `3` for sixteenth 3, or `8` for any position outside quarter 3. For 336 use `9` for an arbitrary even eighth.

| Digit of 240 | Position code of 352 | Eighth of 240 | Eighth code of 336 |
|---|---|---|---|
| G | 3 | 0, 1, 2, 3, 4, 7 | 9 |
| G | 8 | 0, 1, 2, 3, 4 | 9 |
| J | 3 | 0, 2, 4 | 9 |
| J | 3 | 1 | 0, 2, 4 |
| J | 8 | 0, 1, 2, 3, 4 | 9 |

The exchanges of sibling eighths $1,5$ and $2,6$ fix the quarter of 88 and eighth 0 of 112. Use the latter exchange to normalize 336 only in the fourth row, where it fixes the eighth of 240. If 352 occupies quarter 3, exchange sibling eighths and sixteenths there to put it on sixteenth 3. Otherwise use eighth 3 to represent both eighths of that quarter for 240. Transport descendants throughout. The only omitted combinations have the claimed properties.

## Region 0

Start with the individual lengths of [the T comparison](../restrict70W/README.md), including 270 on ninth zero. In both regions add one condition at 11 on sixteenth 3 when specified for 352. In $R_0$ add 200 thousandths to the singleton length at 5 on the eighth of 240. Write $a$ for the retained length after deleting $s$ thousandths on that eighth, and set $s=0$ elsewhere.

* In G delete 150 and, on odd eighths, 100 as well. Both are covered there by 240. Thus $s=40$ or $80$.
* In J delete 270 on the intersection with ninth zero, giving $s=200$ there.

The cap $d$ at 5 in thousandths satisfies $d\le448\le a$. Take [the physical credit](../leftDigitsV/README.md#the-ninth-of-270-in-region-0) $(s+\max(0,a-1000))/(1000-d)$. Keep the nominal singleton labels in the price order. The only retained length over 1000 is 1008 in G on ninth zero within the eighth of 240. In such a cell the five rows 10, 30, 40 or 60, 240 and 270 cover every digit, so take zero high and pure charges.

Omit the event of 70 on ninth zero. In J also omit it on the whole eighth of 240. Indeed 270 covers the former trace and 240 covers the latter, including the intersection where 270 was deleted. Elsewhere retain the ordinary mark. Use the upper mass at 5 from the singleton length capped at 800 in the high and pure bounds. When the mark is omitted and $800<a<1000$, use the [smaller pure coefficient](../left112T/README.md#a-smaller-pure-coefficient-and-a-zero-measure) based directly on $(1000-a)/(1000-d)$, multiplying the capped coefficient by $(1000-a)/200$.

For mixed prices outside the special test below, the surviving support of 70 is a product. In the ternary direction [use height $8/27$](../left250FV/README.md#mixed-prices), with weights $5/6,1/6$ on exponents one and two. In G, or on a test missing the eighth of 240, the binary support is unchanged. For a test of binary depth $l$ meeting the eighth in J, it has length $2^{-l}-1/16$ after compression. If $l=4$, move 70 to the end and set its charge to zero. Otherwise the fraction of the strip $[2^{-l-1},2^{-l}]$ retained is $1-2^{l-3}$. Thus use binary exponents $l,l+1$ with weights $1-2^{l-3},2^{l-3}$. The [interval comparison](../ninthFV/README.md#ternary-compression-and-prices) applies on both coordinates since other indicators are constant inside each of their rank strips. Multiply the two sets of weights, keeping the same price order. The rank-zero term at 5 is independent of 70.

### The clipped test on eighth 1

In J on the test equal to eighth 1 of 240, omit 70 throughout. The compulsory prefix $10,30,40,100,150,240,250$ has nominal length $888/1000$. Apply [the clipping lemma](../roofFV/README.md#clipping-lemma) on the entire test with this prefix. Put the deleted label 270 immediately after this prefix and before the optional labels. Its singleton charge is linear since the prefix already exceeds the cap. This charge cancels exactly against the credit $200/(1000-d)$ on its ninth. Keep the optional labels over the entire ternary range of the test.

The compulsory comparison leaves $112/(1000-d)$ at 5. Replace the exponent $h$ at 5 of every optional label by $\max(h,1)$ and $\max(h,2)$ with weights $9/20$ and $11/20$, since $(112-40)/(200-40)=9/20$. Use no rank-zero correction and leave 70 last with charge zero. This change only reduces the mass allowed in the mixed comparison. The stated physical high and pure upper bounds still apply.

## Region 1

Retain the [union and rectangle bounds](../meetDistinctV/README.md#a-union-and-two-more-compulsory-classes), marking 336 at 7 on its eighth when specified. There are at most five individual conditions at 7 and four at 11 before the mixed marks. Retain the full mixed charges of 330 and 462. Use the [mixed intersection term](../six/events.md#mixed-intersection-term) for the union of 70 and 210 and the event for 330. With individual counts $b,c$ at 7 and 11, and caps $d,e,f$ in thousandths, write

```math
\begin{aligned}
U&=1-\frac{(a-d)_+}{1000-d},\qquad v=\frac{200}{1000-d},\qquad T=\min(U,2v),\\[2pt]
B_i&=\frac{(1000(b+i)-7e)_+}{7(1000-e)},\qquad
C_i=\frac{(1000(c+i)-11f)_+}{11(1000-f)}.
\end{aligned}
```

The union supplies **one** additional condition at 7 on comparison length $T$. The mark at 330 supplies one at 11 on length $v$. Integrating the two linear subtractions and the constant term of the mixed intersection bound gives the saving

```math
C_0\big(U B_0+T(B_1-B_0)\big)+B_0v(C_1-C_0).
```

This uses neither an extra intersection deduction for 462 nor any assumption of disjointness between the two marks.

All 22 comparisons are positive.

## Verification

The [verifier](check.py) uses [12 integer lists](weights.gz) for 2,691 regional tests per mode. The least resulting floors in units of $10^{-15}$ occur at `J314`, with 171942379 in [fast mode](fast.txt) and 171942381 in [signed mode](signed.txt). The [audit](audit.py) checks [8,064 tested positions, 692,384 projections, 47,268 physical cells and 672 endpoints](audit.txt). The [separate integration](review.py) checks [146,828 mixed prices in region 0](review.txt) using literal cuts on the binary and ternary ranks. Use [the same external files and evaluators](../batchDistinctV/README.md#verification).

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
