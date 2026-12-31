# Simultaneous restrictions at 3 and 5 for 70 in orientation 101

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and estimates used to locate 270](../rightDistinctW/README.md#conditional-theorem). Thus the word is `0100100`, the geometry `555T` and the orientation `101`. The class of 150 lies in the progression $R_0$ of 30 modulo 6, the class of 210 in the progression $R_1$ of 42, and 70 and 210 have distinct digits modulo 5. Write $G,J$ for the [distinct digits](../lift270W/README.md) of 150 and 270 modulo 5.

**When 70 has digit $J$, the digit of 100 is $G$.**

## Placements

The [earlier restriction](../restrict70W/README.md) proves the assertion unless 88 occupies quarter 3. Suppose it does, and both 70 and 100 use $J$. By [the location of 240](../finish240W/README.md), 240 lies in $R_0$.

Use the [same normalized coordinates](../support101W/README.md#the-seven-comparisons) with 40 on quarter 1 and 112 on eighth 0. Write $H,K$ for the halves of even and odd quarters, respectively. The digit of 60 is the digit of 40, and 100 is on $K$. Put 270 on ninth 0 of $R_0$ and 126 on third 0 of $R_1$. Leave 600 unrestricted.

* In `o99`, 352 lies outside quarter 3. Exclude the transformed residue 6 modulo 8 at 352. Keep 240 free within $R_0$ and 336 free within $R_1\cap H$.
* Otherwise put 352 on sixteenth 3 by permuting the descendants of quarter 3. Mark it at 11 in both regions there and use its transformed address 6 modulo 16. The tags `iek` use the following eighths $e,k$ for 240 and 336. The value 9 leaves 336 free within $R_1\cap H$.

| Eighth $e$ of 240 | Choices of $k$ |
|---|---|
| 0, 3, 7 | 0, 2, 4 |
| 1, 2, 4 | 9 |

The exchanges of sibling eighths 1 and 5 or 2 and 6 preserve the previous choices for 40, 88, 112 and 352. Use them to replace 5 by 1 or 6 by 2 at 240. If $e$ is 0, 3 or 7, one may still exchange 2 and 6 for 336. Each exchange transports all finer descendants. Require $x\equiv 2e\bmod16$ for 240, and $x\equiv2k\bmod16$ for 336 when $k$ is specified. Mark 240 at 5 on its eighth and 336 at 7 on its specified eighth. Retain the full mixed prices of both and use the [four binary strips](../spot240/README.md#comparison).

## Two simultaneous restrictions in the progression of 30

Use the [physical counts for the two digits](../restrict70W/README.md#proof) with the additional marks just described. In $R_0$ let $a$ be the original compulsory length at 5 in thousandths before deletions, $d$ the cap in thousandths and $v=200/(1000-d)$. On ninth 0 the class of 270 covers 70 everywhere and 100 throughout $K$. Remove the event of 70 on this ninth. Delete a length $s=40$ for 100 there on $K$, with $s=0$ elsewhere. Count the class of 270 everywhere on the ninth.

Each test has $d\le448\le a-s$. Keep the original singleton prices and use the [credit for repetitions and excess](../cut240V/README.md#physical-comparison-in-region-0)

```math
\frac{s+(a-s-1000)_+}{1000-d}.
```

In fact at the full physical list the retained singleton charge is bounded by the smaller of one and $(a-s-d)/(1000-d)$. Where $a-s\ge1000$ one may take zero selected mass, even in the presence of repeated digits, by the [clipping argument](../roofFV/README.md#clipping-lemma). Use the upper mass based on $\min(a-s,800)$ for high and pure terms throughout. On ninth 0 use the separate factors for 5, 7 and 11. Elsewhere the event of 70 has width bounded by $v$ on $H$ and $4v/5$ on $K$, since on $K$ the lift of 100 is excluded. Use [the same event enlargement as in M](../lift270W/README.md#one-lift-less-on-the-digit-of-70). In $R_1$ the calculation of M applies as well, including the union bound $T=\min(U,9v/5)$ on $K$.

In the mixed calculation every test of $R_0$ lies in one half. Compress the support of 70 on the ternary axis to length $8/27$. Between $1/9$ and $1/3$ the other active inputs stay fixed, so the [ternary interpolation](../third70X/README.md#interpolation-on-the-ternary-axis) uses exponents one and two at 3 with weights $5/6$ and $1/6$. On $K$ the [lift interpolation](../n5V/README.md#a-fractional-charge-at-5) also uses exponents one and two at 5 with weights $3/4$ and $1/4$. The width $4v/5$ holds on every retained ninth. It occupies three quarters of the strip $[v/5,v]$, on which the other positive-depth inputs have constant activity. Thus the endpoints for the two coordinates can be applied successively, with product weights. The correction at rank zero of 5 only uses inputs prime to 5 and is unchanged. For all endpoints use the same order and the actual address of 70, changing only the cost calculation. Round the weighted sum of the prices upwards for each label.

The thirteen positive margins exhaust the placements and give the contradiction.

## Verification

The [verifier](check.py) uses [six integer lists](weights.gz) and recomputes 2,175 regional tests in each mode. The least floors in units of $10^{-15}$ occur at `i34`, with 796010165 in [fast mode](fast.txt) and 796010167 in [signed mode](signed.txt). The [audit](audit.py) checks [1,024 binary placements, 409,136 projections, 39,546 physical cells and 590 endpoints](audit.txt). The [price review](split.py) independently integrates the mixed prices [with both restrictions](split.txt). Use [the same external files and evaluators](../batchDistinctV/README.md#verification).

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B split.py "$NOTE25" "$UPDATE" --signed | diff -u split.txt -
~~~
