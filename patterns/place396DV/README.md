# Locating 396 by three simultaneous deductions at 11

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and estimates used for the four placements](../fourOddDV/README.md#conditional-theorem). In word `0100100`, geometry `555T` and orientation `111`, put 150 in the progression $R_0$ of 30 modulo 6 and 210 in the progression $R_1$ of 42. Let 70 and 210 agree with 60 modulo 5. Suppose 112, 240, 250 and 270 have odd residues, 270 has a private point, and 198, 330 and 378 lie in $R_1$.

**The class at 396 lies in $R_1$ and has a private point.**

## The 116 comparisons

Suppose 396 is absent or outside $R_1$. Then [462 lies in the progression of 42](../need462DV/README.md). Use the same price domains as in that proof except that 462 now has transformed residue 4 modulo 6. In particular 280 is restricted only to even transformed parity, and 336, 352 and 400 have no added restrictions. Keep the credits and clipping in $R_0$.

Use the [sixteen normalized prefixes](../fourOddDV/README.md#proof) `qdLi` with quarter $q$ of 88 and eighth $i$ of 112. In $R_1$ write $x=2t$ and $x\equiv1+3j\bmod27$ in transformed coordinates with 126 on third 0. Append `yu` for the third $y$ of 198 and ninth $u$ of 378.

| Case | Ninth of 270 in $R_1$ | Choices of $y$ | Choices of $u$ | Count per pair $(q,i)$ |
|---|---|---|---|---:|
| B | 0 | 0, 1 | 0, 1, 2, 3 | 7 |
| C | 1 | 0, 1, 2 | 0, 1, 2, 4 | 12 |
| D | Outside | 0, 1 | 0, 1, 2 | 5 |
| F | Outside | 0, 1 | 0, 1, 2 | 5 |

In B, D and F omit `02`. Indeed one can exchange thirds 1 and 2, carrying all descendants, to put $y$ in $\lbrace 0,1\rbrace$. If $y=0$ one may still exchange these thirds to put $u$ outside third 2. In every case use sibling permutations within the third of 378, fixing the ninth of 270 whenever present. The displaced ninth in that same third gives the extra value 3 in B or 4 in C. The four pairs $(q,i)$ thus require $4(7+12+5+5)=116$ comparisons.

Use the physical counts in $R_1$

```math
\begin{aligned}
b&=1+[t\equiv0\bmod2]+[t\equiv i\bmod8]+[j\equiv0\bmod3]+[j=u],\\[2pt]
c&=2+[t\equiv q\bmod4]+[j\equiv y\bmod3].
\end{aligned}
```

Thus $b\le5$ and $c\le4$. The compulsory length at 5 is at most 648 thousandths. Apply [the five-condition rule](../thirdX/README.md#counting-the-fifth-individual-condition-at-7) with the mark of 330 and the rectangle of 462. Keep the two grouped targets 70 and 210 in the mixed comparison. Only for the high and pure bounds reduce their multiplicity to $\min(2,6-b)$.

If $u$ is outside third 0 use [the union of 126 and 378](../end0BCDV/README.md#where-the-excess-discount-goes) on all mixed tests in $R_1$. This gives one requirement at 7 on four ninths with price assigned to 126, and zero price at 378. Use weights 5 and 1 on the two depth choices in the cited rule. In D and F the excess discount is zero. No other supports are merged.

## Three charges on nested binary partitions

In $R_1$ the existing mixed deduction counts 330 on the full comparison interval at 5 of length $v=\gamma_5/5$, where $\gamma_p=(1-\delta_p)^{-1}$ for cap $\delta_p$. Use the [additional increment lemma](../gain112DV/README.md#increments-for-arbitrary-powers) on the same physical cell. Put

```math
B=\gamma_7(b/7-\delta_7)_+,\qquad
C(j)=\gamma_{11}\big((c+j)/11-\delta_{11}\big)_+.
```

The three labels 660, 880 and 1320 all have low part $5\cdot11$. Their comparison intervals have the full length $v$, since the suppression acts only on type $5\cdot7$. Each active label therefore gives an extra deduction

```math
vB\big(C(2)-C(1)\big).
```

Indeed the first increment from $C(0)$ to $C(1)$ is already counted for 330. Convexity makes every further increment at least the displayed one after multiplication by $vB$. This is a calculation with comparison intervals, with no hypothesis about coinciding actual digits at 5. It precedes the compression used to calculate the original mixed prices.

Use the [address correction](../extraDKX/README.md#correcting-each-price-at-its-actual-address) at each of these labels $n$. An address $r$ modulo $\gcd(144,n)$ receives zero deduction if $r\not\equiv4\bmod\gcd(6,n)$. Otherwise the active cells within $R_1$ satisfy

```math
t\equiv r/2\bmod \big(\gcd(n,16)/2\big).
```

This gives a half at 660, an eighth at 880 and a quarter at 1320. Sum the displayed deductions over sixteenths and ninths in each test on the indicated support, at the test weight divided by 864 per cell. Subtract the accumulated deduction from the cumulative price for that address before maximizing. Include zero in each maximum to allow absence.

The resulting margins exclude all 116 cases. Removing a redundant class at 396 would preserve the hypotheses, including privacy of 270. This proves the private point assertion.

## Verification

The [verifier](check.py) uses [eight integer lists](weights.gz). Index by the four-character prefix with C replaced by B and F by D. Recompute the prices and physical counts for every tag. Normalize the base, credit and three price improvements separately by total regional weight, round each down in units of $10^{-15}$ and sum.

The smallest final floor over the 116 comparisons comprising 12,057 regional tests is 2332388509 at `1CL010` in both [fast](fast.txt) and [signed](signed.txt) arithmetic. The [audit](audit.py) checks [3,650,752 addresses and 203,562 physical cells](audit.txt) with multiplicity. The [direct integration](review.py) checks [89,958 prices for 174 distinct combined tests and 9,823 for 19 distinct clipped tests](review.txt).

Use [the external inputs and evaluators](../even420V/README.md#verification) from this directory with assertions enabled.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
