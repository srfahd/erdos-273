# An odd class at 250 and a restriction on 88 with 270 by 42

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and placements of the comparison modulo 125](../even250FV/README.md#conditional-theorem). Thus the word is `0100100`, the geometry is `555T`, the orientation is `111`, and 150 and 210 lie respectively in the progressions $R_0$ of 30 and $R_1$ of 42 modulo 6. The four classes at 70, 100, 150 and 210 share a digit $F$ modulo 5. Suppose 270 lies in $R_1$.

**The class at 250 occurs with odd residue and has a private point. The quarter of 88 differs from the quarter of 40.** The proof leaves the digit of 270 free and imposes no placement restriction on 112, 198, 240, 280, 330, 336, 352, 378, 396, 420, 462 or 600.

## Ten comparisons

Take [126](../force126T/README.md) on third zero of region 1. Put 270 on ninth zero (suffix B) if its third agrees with 126 and on ninth one (suffix C) otherwise. This normalization follows by permuting thirds and then ninths within each third in region 1. In mixed prices keep only the region of these two classes. Exchange the two even quarters together with all finer positions to allow just $q=0,1,3$ for the quarter of 88, where quarter 1 is that of 40.

Use three alternatives from [the split at 250](../even250FV/README.md#cases).

| Prefix | $q$ | Class at 250 |
|---|---:|---|
| `03`, `13`, `33` | 0, 1, 3 respectively | even or absent |
| `1N` | 1 | odd, digit $F$, lift modulo 25 distinct from the lifts of 100 and 150 |
| `1C` | 1 | all other odd classes |

Use a small transformed address in the first line. In the last line the class at 250 is covered in quarter 1 of $R_0$ by one of 10, 30, 40, 60, 100 and 150, by [the first witness there](../locate270T/quarter.md).

## Lengths and charges

Let $P=8$ in the two odd alternatives and 0 otherwise. Write $z$ for the large region, $t$ for the eighth, $K=[t\text{ odd}]$ and $j$ for the ninth. Put $Y=[z=1][j=y]$ with $y=0$ in B and $y=1$ in C. Use the [lengths, counts and notation](../even250FV/README.md#physical-lengths-and-savings) with the following changes.

```math
\begin{aligned}
s&=8[\text{prefix }1\mathrm C][z=0][t\bmod4=1],\\[2pt]
a&=200+240(1-z)+K(40+200(1-z))+200[t\bmod4=1]+P+200Y-s,\\[2pt]
b&=[t\text{ even}]+z(1+[3\mid j]),\qquad c=1+z+[t\bmod4=q].
\end{aligned}
```

The singleton saving per sixteenth in a ninth, of measure $1/864$, is $`((a+s-d)_+-(a-d)_+)/(1000-d)`$ at cap $d/1000$. This saves only the duplicate contribution of 250 just described. All singletons retain their nominal positions in mixed prices.

Keep the mark of 70 throughout region 0 and the pair 70 and 210 throughout region 1, including $Y$. Apply [the residue count modulo 125](../even250FV/README.md#counting-residues-modulo-125) with $N=1$ only for prefix `1N`. Here $L=P$ except for prefix `1C` on $K$ in $R_0$, where $L=0$. The stated threshold is a lower bound for $a$ throughout the test. The additional length on $Y$ can only increase this lower bound. Keep the high and pure factors of that calculation, including the selected mass bound at 880 and 888.

For mixed prices use [the same interpolation at 5](../even250FV/README.md#mixed-prices) with no shortening at 3. In region 0 use the ordinary prices with 70 at exponent one or two on 5. In region 1 use the grouped and ordinary prices at the two respective endpoints with 70 and 210 first. Round each endpoint upwards, then round the weighted mean upwards. Retain the [weighted test in region 3](../fifth180V/weighted3.md).

The ten positive comparisons exclude both the absence or even parity of 250 and quarter 1 for 88. Removing a redundant class at 250 preserves the hypotheses, giving the private point assertion.

## Verification

The [verifier](check.py) uses five [integer lists](weights.gz) in ten comparisons, recomputing the profiles and prices for each choice of ninth. There are 1,482 tests with multiplicity. The smallest normalized floors occur in `1CB`. They are 11269116608 in [fast mode](fast.txt) and 11269116609 in [signed mode](signed.txt), in units of $10^{-15}$. The [physical audit](audit.py) checks [314,720 projections and 34,920 cells](audit.txt) with multiplicity. The [price check](review.py) performs a [separate integration](review.txt) over the strips on 5.

Use [the external files and evaluators](../grouped40V/README.md#verification) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
