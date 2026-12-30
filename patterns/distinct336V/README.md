# Distinct binary eighths for 112 and 336 and the region of 600

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and hypotheses of the regional theorem](../frontier64V/README.md#conditional-theorem). Thus we are in `0100100`, geometry `555T`, orientation `111`, with 150 in the progression $R_0$ of 30 and 210 in the progression $R_1$ of 42 modulo 6. Suppose the first witness set $A$ is proper.

**If 270 lies in $R_1$, then $A$ misses the quarter of 112, the residues of 112 and 336 differ modulo 16, and 600 lies in $R_0$.** Thus the missing quarter is on the half of 28. Only the domain `013-3` remains. Of the [twelve representatives for this region of 270](../frontier64V/README.md#counting-and-symmetry), at most two remain, according to the quarter of 280.

## Proof

Use [the placement of 240](../late240V/README.md), [the placement of 336](../high336V/README.md) and [the restrictions on 88, 396 and 420](../meet180V/README.md). In particular 240 lies in $R_0$, 336 lies in $R_1$ on the half of 28, and 420 lies in $R_0$ on that half. Write $e,i$ for the binary eighths of 112 and 336. Both are even.

Use the [previous comparisons](../meet180V/README.md#the-comparisons) with suffix `eE00p`. The letter `E` keeps all 48 positions with 396 on the half of 60 and the thirds of 198 and 396 distinct in $R_1$. The digit $p$ specifies the quarter of 280, or 9 for only the half restriction and no corresponding physical mark. Append $i$ and, for the last two comparisons only, a final 1 to require 600 in $R_1$. In transformed addresses impose residue 0 modulo 6 at 240 and residues 4 modulo 6 and $2i$ modulo 16 at 336. For 600 use residues 0, 6 or 10 modulo 12, restricted to 10 in the final two comparisons.

Retain the [physical counts](../meet180V/README.md#physical-counts) except that the compulsory count at 7 includes 336 as well as 112. Thus on eighth $t$ and ninth $j$ of region $z$ with ninth $v$ of 378 in region 1, use
```math
7b=\min\big(4,[t\text{ even}]+[t=e]+z(1+[3\mid j]+[j=v]+[t=i])\big).
```
This counts the two columns with multiplicity even on a common eighth. The cap of four leaves room for both marks of 70 and 210 in region 1. Take at most $6-7b$ marks, discarding the additional mark of 280 first. Hence the same coefficients, including the [correction at 462](../charge462V/README.md), apply. No extra physical contribution is required at 240 or 600.

### Exhaustion

The two children of any quarter may be exchanged together with all their descendants. Use this to put $e$ in $\lbrace 0,2\rbrace$. If 336 is in the same quarter, $i$ is $e$ or $e+4$. Otherwise take $i=2-e$. These permutations preserve all other prescribed addresses.

1. For `012-3`, [exchange quarters 0 and 2 simultaneously](../frontier64V/README.md#counting-and-symmetry) if necessary to put $e=0$. All three values $i=0,2,4$ are excluded, with $p=9$.
2. For `013-3`, exclude $i=e$ with $p=9$. For $e=0$, exclude $i=2,4$ with $p=0,2$ separately. This forces $e=2$, the missing quarter, and $i=0,6$.
3. For each of these two remaining eighths of 336, exclude 600 in $R_1$ with $p=9$. By [the simultaneous placements](../proper111/README.md#conditional-theorem), 600 must therefore lie in $R_0$.

All [eleven comparisons](cases.txt) have strictly positive margins.

## Verification

The [verifier](check.py) reads [integer weights](weights.gz) for 1,311 regional tests, including 309 grouped tests. The smallest lower bound in units of $10^{-15}$ is 111,067,000 in `013-3-2E00961` in [fast](fast.txt) and [signed](signed.txt) arithmetic. The [audit](audit.py) checks transport, the physical counts and projected addresses, the correction for 462, the weighted test, the rank profiles and the mixed prefixes. See [the transcript](audit.txt).

Follow [the input and build instructions](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
~~~
