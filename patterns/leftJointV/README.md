# Joint positions of 112, 336 and 352 when 270 lies with 30

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and estimates of the regional theorem](../frontier64V/README.md#conditional-theorem). Work in `0100100`, geometry `555T`, orientation `111`, with 150 in the progression $R_0$ of 30 and 210 in the progression $R_1$ of 42 modulo 6. Suppose the first [witness set](../liftR1/README.md#two-tests-on-the-same-grid) $A$ is proper.

**270 cannot lie in $R_0$.** This excludes all [36 representatives in that region](../frontier64V/README.md#counting-and-symmetry).

## Proof

Suppose 270 is in $R_0$. Use the [simultaneous placements](../proper111/README.md), the [location of 180](../position180V/README.md), the [quarter of 88](../quarter2V/README.md), the [half of 240](../half240V/README.md) and the [region of 336](../frontier64V/README.md). In particular $A$ misses exactly one quarter and includes quarter 1 of 40. Only the domains `012-3` and `013-3` are needed. Both have 88 on quarter 3.

### Binary positions

Write $e,i$ for the eighths of 112 and 336. Both are on the half of 28. Transport all classes and their finer addresses simultaneously in the following operations.

* For `012-3` exchange quarters 0 and 2 as necessary to bring 112 to quarter 0. For `013-3` the missing quarter is fixed at 2 by the choice of representative.
* The two eighths inside the quarter of 112 can be interchanged. Take $e=0$ in `012-3` and $e=0,2$ in `013-3`. If we prescribe the eighth of 336 as well, take $i=e,e+4$ in that same quarter or $i=2-e$ in the other one, interchanging its children if necessary.
* Use [the two possibilities for 352](../close270V/README.md#the-two-possibilities-for-352). Case `X` includes absence. Case `3` fixes the sixteenth of 352 at 3. The latter exchanges are inside quarter 3, on the opposite half from $e,i$. They preserve the positions just normalized. None of the other prescribed binary addresses on the large parity is finer than a quarter.

These tree permutations respect congruence at every depth. Leave the odd prime coordinates fixed. No ordering of the omitted finer positions is assumed.

### Ternary positions and case count

Follow the [digit and third convention](../low88V/README.md#positions). Put 270 on ninth zero in $R_0$. Its digit at 5 is one of those of 10, 30, 40 and 60 in `D`, or that of 100 and 150 in `F`. Put 180 on third $h=0,1$ according as its third agrees with that of 270 or differs. Independently, put 126 on third zero in $R_1$. Let $r,s$ be the thirds of 198 and 396, $v$ the ninth of 378 and $w$ the half of 396. Take $v$ in $\lbrace 0,1,2\rbrace$ by permuting ninths inside thirds. Exchange nonzero thirds so that the first nonzero among $v,r,s$ is 1, if one is nonzero. This is a reindexing of ternary rows in the physical counts. No additional third or ninth is fixed in the mixed prices. Equivalently, permute descendants of the two distinct ternary residues only on the large parity. All permitted moduli are even, so this preserves their congruence partitions and fixes the small parity.

The [tags](cases.txt) append seven characters to each domain. They give the digit case, $h,e,w$, the relation below, $i$ (9 if unspecified) and the case for 352, in that order.

| $w$ | Relation | Condition | Eighth of 336 |
|---|---|---|---|
| 0 | `C` | $0,r,s$ pairwise distinct | Unspecified |
| 0 | `H` | At least two of $0,r,s$ equal | Unspecified |
| 1 | `B` | $r=s$ | Unspecified |
| 1 | `C` | $0,r,s$ pairwise distinct | $e, e+4, 2-e$ separately |
| 1 | `D` | $r\ne s$ with one zero | Unspecified |

Thus there are $3\cdot 2\cdot 2\cdot 7\cdot 2=168$ comparisons, from the three domain and eighth pairs, two digit cases, two thirds of 180, seven choices in the table and two alternatives at 352.

### Physical calculation

Use [the physical bounds with 270 on ninth zero](../low88V/README.md#physical-bounds) with [the treatment of the missing quarter](../low600V/README.md#physical-comparison). Keep the same lengths, reductions and credits at 5. In particular with a positive count at 7 use the ordinary coefficients even for shortened lengths 808 and 848 in thousandths. At 240 impose only its transformed residue 0 modulo 12. There is no physical term for 240. Use transformed residue 4 modulo 12 at 336 and, when $i$ is specified, $2i$ modulo 16. At 352 use all transformed addresses outside 6 modulo 8 in `X` and require 6 modulo 16 in `3`. All other mixed restrictions are those of [the quarter comparison](../quarter2V/README.md) with 88 now at 6 modulo 8. In particular 420 still has all three choices 0, 4 and 10 modulo 12.

On sixteenth $t$, ninth $j$ and region $z=0,1$, let $b,c$ be compulsory sums of lengths at 7 and 11 before marks. Write $I$ for the indicator of case `3` at 352. Use
```math
\begin{aligned}
7b&=\min\big(4,[2\mid t]+[t\equiv e\bmod8]+z(1+[3\mid j]+[j=v]+[t\bmod8=i])\big),\\[1pt]
11c&=1+[t\equiv 3\bmod4]+I[t=3]\\[1pt]
&\quad+z(1+[j\equiv r\bmod3]+[t\equiv w\bmod2][j\equiv s\bmod3]).
\end{aligned}
```
Here the equality with $i=9$ is always false. The additions to the old counts are 336 on its specified eighth of region 1 and 352 on its specified sixteenth in **both** regions. Counts use multiplicity. Truncating at four leaves room for both marks of 70 and 210. Even when $r=s$ the count at 11 is at most six before the mark of 330. Thus [the grouped bounds](../halves02/README.md#one-pair-and-additional-marks) and [the correction for 462](../charge462V/README.md) apply. Keep [the weighted alternative in region 3](../fifth180V/weighted3.md).

Use [sixteen positions before sorting](../six/README.md#compression-and-verification). The discount at 5 is constant within each eighth for fixed ternary position. For binary ranks at least four bound the high and pure terms by the larger term in the innermost pair. For each regional test take the upper bounds for the high and pure terms and the lower bound for the integrated credit over all its indicated ternary positions. The discount bands at 5 agree across these positions.

All 168 comparisons give positive margins. This contradicts coverage under the stated assumptions.

## Verification

The [verifier](check.py) reads [43 integer weight lists](weights.gz). Each choice of domain, $e,w$, relation, $i$ and case at 352 has one list shared over both digit cases and both values of $h$, with a separate list for `013-3-D021D93`. Every use recomputes the prices.

Counting multiplicity, the lists give 21,305 regional tests including 3,479 grouped tests. The smallest lower bound in units of $10^{-15}$ occurs in `013-3-D021D93`, with 236,632,148 in [fast](fast.txt) and 236,632,149 in [signed](signed.txt) arithmetic.

The [audit](audit.py) checks transport, 5,287,296 projected addresses, physical profiles including the correction at 462, ranks and mixed prefixes. See [the transcript](audit.txt). A [separate check](reviewLeftAssumptions.py) covers the original binary and ternary choices by counting multiplicities, tests all 816 pairs of comparisons and ternary representatives and reconstructs 141,696 physical cells, including the fields suppressed in the cache. See [the results](reviewLeftAssumptions.txt). A [direct reconstruction](direct.py) of the 96 weighted regional requests agrees on [49,440 prices](direct.txt).

Follow [the input and build instructions](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
python3 -B reviewLeftAssumptions.py | diff -u reviewLeftAssumptions.txt -
python3 -B direct.py "$NOTE25" --signed | diff -u direct.txt -
~~~
