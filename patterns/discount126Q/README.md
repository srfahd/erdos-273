# Keeping the overlap of 126 and 270 in the rank-zero discount

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and hypotheses used to separate the two pairs in the progression of 42](../common0Q/README.md#conditional-theorem). In word `0100100`, geometry `555T` and orientation `111`, take the normalized quarter of 88 equal to zero. Write $R_0,R_1$ for the progressions of 30 and 42 modulo 6 respectively, and $H$ for the half of 28. Thus 180 lies in $R_0$ on $H$.

**If 270 lies in $R_1$ on the third of 126, then 270 and 378 agree modulo 54.**

## The four positions

Use [the placement of the two pairs](../common0Q/README.md). In the [normalized tags](../tripleDV/README.md#the-688-positions) `qdLiyueh` the assumption places 270 on ninth 0 in B. Thus $y=e=1$ and $u=0$ or 3. Suppose 378 is on ninth 3. Take `0BL01310`, `0BL01311`, `0BL21310` and `0BL21311`. Use [the same domains and physical comparison](../common0Q/README.md#physical-counts-and-prices) with suffix `90`. Thus 336 is unmarked and 180 is marked in $R_0$ on $H$ and third 0. No condition on 352 or on the eighth of 400 is used. Retain the grouped pair 70 and 210, the mark at 330, the rectangle of 462, the mixed intersection saving and all [296 additional deductions](../all296DV/README.md).

## An increment before sorting

Work in one test of $R_1$. Write $x=2t$ and $x\equiv1+3j\bmod27$. Let $T$ be the set of sixteenths $t$ in the test. Write $I$ for the indicator of the third of 126, so $I=[j\equiv0\bmod3]$. At every fixed $t$, the length at 5 on ninth 0 is 200 thousandths larger than on each of the other eight ninths. Write $D(t,j)=H_5(a(t,j))$ for the [discount](../loss0100/README.md#constant-term-at-rank-zero) at the compulsory length $a(t,j)$. Thus $D(t,0)\ge D(t,1)$, with the latter equal to the discount on all eight ordinary ninths.

Let $C$ be the [pair loss](../rederive339/README.md#pair-loss) at rank zero of 5, so only labels prime to 5 enter $C$. Use the following conditions that occur **throughout** the test.

* At 7, count 42, also 28 if the test lies in $H$, and 112 if the test lies in its eighth. Call the count $b$.
* At 11, count 22 and 66, and 88 if the test lies in its quarter. Call the count $c$.
* Count one rectangle from 462.

For $V_p=1/(p(1-\delta_p))$, the pair loss on this fixed list is

```math
P(b,c)=\max_{\substack{s\in\{0,V_7,1\}\\t'\in\{0,V_{11},1\}}}
\left\{t' V_7(b-7\delta_7)+s V_{11}(c-11\delta_{11})
       +\min(s,V_7)\min(t',V_{11})\right\}.
```

Put $\tau=P(b+1,c)-P(b,c)\ge0$. Since the pair loss has increasing differences, adding the condition from 126 increases $C$ by at least $\tau$ on every list containing the fixed conditions.

In the physical comparison **before compression**, condition on those fixed labels. Then $C'=C-\tau I$ is increasing and nonnegative. It remains supermodular since the subtracted term is modular. This argument only concerns the complete physical list. In particular no condition on the placement of these fixed labels in a price order is needed.

## Keeping the modular contribution

In [the sorting argument](../loss0100/README.md#sorting-the-discount), write the mixed upper comparison at the cell as

```math
(G-D_{\max} C)+(D_{\max}-D)C,\qquad D_{\max}=1-V_5.
```

Here $G$ is the usual comparison without the discount. The first term has the usual compression bound. For the second term separate off $\tau(D_{\max}-D)I$ and compress only $(D_{\max}-D)C'$. This works by the same level-set argument, since $D_{\max}-D\ge0$ and $C'$ is increasing, nonnegative and supermodular on the conditioned lists. The fixed labels remain active under compression as each occupies the full test.

The ordinary sorted expression includes the modular contribution with $I$ supported on the first three ninths, and discounts sorted increasingly. On each row first sort the discounts in the binary direction. The sorted values for ninth 0 dominate those for an ordinary ninth at every binary position. Hence after ternary sorting the first three ninths all have the ordinary profile. Before compression the third of 126 contains ninth 0 and two ordinary ninths. The modular contribution in the ordinary sorted bound therefore exceeds its physical value by

```math
\frac{\tau}{864}\sum_{t\in T}\big(D(t,0)-D(t,1)\big)
```

in the global normalization. Indeed, each cell of a sixteenth and a ninth has mass $1/864$, and $I$ is constant across the whole binary width of each occupied ninth. The binary sort preserves the sum within every row.

Subtract this amount from the ordinary comparison. The rest of that comparison still uses exactly the original sorted expression, so the usual prefix bounds apply unchanged even to prefixes missing a fixed label. The extra deduction is taken once on the complete list. In particular it uses the rank-zero loss $C$ from the original mixed comparison, before the separate physical intersection saving. The latter is subtracted before compression as usual.

All four margins are positive. The only possible ninth is therefore 0. Since the classes are in the same progression modulo 6, equality of ninths gives equality modulo 54.

## Verification

The [verifier](check.py) uses [four integer lists](weights.gz). Normalize the base, intersection saving, each of the 296 gains and the overlap deduction separately by the total regional weight, round each down in units of $10^{-15}$ and sum. There are 578 regional tests per mode. The least resulting floors at `0BL2131190` are 903198586 in [fast mode](fast.txt) and 903198587 in [signed mode](signed.txt).

The [audit](audit.py) checks the projected addresses, physical comparison, deductions and overlap by direct integration. The [price review](review.py) checks [5,170 clipped prices](review.txt) by direct integration. From this directory use [the external inputs and evaluators](../even420V/README.md#verification).

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
