# Four exposed classes modulo 840 and a restriction on 420

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and hypotheses of the comparison at five moduli](../fiveFV/README.md). In particular the word is `0100100`, the geometry is `555T` and the orientation is `111`. The classes at 150 and 210 lie respectively in the progressions $R_0$ of 30 and $R_1$ of 42 modulo 6. The four classes at 70, 100, 150 and 210 have a common digit $F$ modulo 5. There is no assumption on the region of 270.

**Removing 280 and 420 together exposes exactly four residues modulo 840. The class at 280 has a private point in each of $R_0$ and $R_1$. The class at 420 has a private point in each of the two quarters of its half. If 420 lies in $R_0$, it must be in the half of 28.**

A residue is exposed if after these removals some integer in it is uncovered. Write $H$ for the half of 28 and $K$ for the other half, comprising quarters 1 and 3. Thus 40 is on quarter 1, 60 is on $K$ in $R_0$, and 100 is on $K$.

## Pricing three classes after the removals

Take the [six comparisons](../fiveFV/README.md), keeping all the original restrictions apart from the two removed labels. We claim that **even three arbitrary classes modulo 840 in the two large regions cannot restore coverage**. As in [the two-label comparison for the digit of 60](../virtual840V/README.md), these are auxiliary classes for an inequality. They need not be admissible shifted primes. In particular $841=29^2$. No previous structural result is applied to a modified cover.

Choose two of the three auxiliary classes for the mixed calculation and pay for the third by a separate union bound. Make the same choice across all tests of a comparison. The first two take the positions of 280 and 420 in each price order, with the exponent tuple $(3,1,1,1,0)$ at $2,3,5,7,11$ for both. The mixed calculation works for two separately indexed labels even when their exponents agree. Neither original label was used in a compulsory length or mark, and neither of the new labels enters those counts. The estimates for pure, unlisted and high labels are unchanged.

Each auxiliary class has a single region and quarter, since $840=24\cdot5\cdot7$. Thus for assigning prices it suffices to retain its address $x=(z,q)$ with $z=0,1$ and $q=0,1,2,3$. In transformed coordinates these are the eight relevant residues modulo 24. Let $A(x)$ and $B(x)$ be the two prices summed over compatible tests with their weights. A large-region test of binary depth $l$ and index $u$ is compatible with $x$ if its region is $z$ and

```math
q\equiv u\pmod{2^{\min(l,3)-1}}.
```

For the third class let $C(x)$ be the weighted sum on those same tests of

```math
\frac{\gamma_5\gamma_7}{35\cdot3\cdot2^{\max(l,3)}} .
```

Indeed the intersection in the first two coordinates has mass $1/(3\cdot2^{\max(l,3)})$ in the full period. The selected measure of a digit at 5 is at most $\gamma_5/5$. Conditionally on that coordinate, the [pair flow](../rederive339/README.md#pair-loss) gives marginal mass at most $\gamma_7/7$ to the prescribed digit at 7. All later stages preserve these earlier marginals. Thus the third class costs at most the displayed amount when added to the [union bound](../rederive339/README.md#2-a-test-and-its-loss-inequality). This does not require independence of the selected coordinates.

For any triple of addresses $x_1,x_2,x_3$, choose the cheapest of the six assignments to these three roles. Upper-bound the resulting cost by

```math
\max_{x_1,x_2,x_3}\ \min_{\pi\in S_3}
\left(A(x_{\pi(1)})+B(x_{\pi(2)})+C(x_{\pi(3)})\right).
```

The maximum allows repetitions. The [verifier](check.py) uses 120 unordered triples. It starts with the exact gap computed using the two new exponent tuples, removes the two provisional address maxima, adds the original singleton credit, and deducts this upper bound. Only then does it normalize and round the margin down. The six positive margins in column `triple` prove the claim.

## Four traces

Both 280 and 420 are odd by [the placement theorem](../fiveFV/README.md). The class at 280 meets each large region in one residue modulo $840=\operatorname{lcm}(280,6)$. Its third odd progression is covered by 6. The class at 420 lies in one large region and has two lifts modulo 840, one per quarter of its half.

If at most three residues were exposed, the three auxiliary classes would suffice. Thus these four possible traces are pairwise distinct and all exposed. A point exposed in any one of them lies in only one removed class and hence is a private point of that class in the original covering.

## Excluding 420 on the half of 60 in the progression of 30

Suppose 420 is on $K$ in $R_0$. Its private point in quarter 1 excludes the digits of 10, 30, 40 and 60, all active there. By the [first witness](../locate270T/quarter.md) only $F$ remains. The two distinct lifts at 100 and 150 modulo 25 are both active throughout $K$ in $R_0$. The selected mass on digit $F$ is thus at most $3\gamma_5/25$. This reduces the direct charge on each of the two traces of 420 to at most $3/5$ of its former value.

Now give the first mixed position to the $R_0$ trace of 280 and the second to its $R_1$ trace. Both have the same quarter. Charge both traces of 420 directly. The resulting bound is

```math
\max_{0\le q<4}\big(A(0,q)+B(1,q)\big)
+\frac35\big(C(0,1)+C(0,3)\big).
```

The six positive margins in column `half` prove the last assertion of the theorem.

## Further restrictions

The private points of 280 exclude the digits of 10 and 30. On $K$ they additionally exclude 60. In quarter 1 this forces digit $F$. Its column modulo 7 differs from that of 42 and, on $H$, also from that of 28. The same column restrictions apply to 420 in $R_1$. In either region 420 on $H$ avoids the column of 28. On $K$ it avoids the digit of 40 by its quarter-1 private point.

## Verification

The [verifier](check.py) reuses the 908 regional tests in the six comparisons. The smallest normalized floor in column `triple` occurs in `0OD` and is 14282024357 in both arithmetic modes. In column `half` the minimum occurs in `3OD` and is 35232655271 in [fast mode](fast.txt) and 35232655273 in [signed mode](signed.txt). The units are $10^{-15}$. The [projection audit](audit.py) gives the two labels separate names $840,-840$ for the same positive modulus, uses the projected prices directly, and computes the remaining fees by counting residues in a common period. It checks [3,072 ordered triples](audit.txt) across the six comparisons.

With [the external inputs and evaluators](../grouped40V/README.md#verification) and assertions enabled, run in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
~~~
