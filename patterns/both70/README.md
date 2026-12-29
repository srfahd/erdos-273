# Two private points at 70 and an exchange with 280

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and external estimates](../finish1100/README.md#conditional-theorem). The sole remaining word is `0100100`. Write $R_0,R_1$ for the original progressions modulo 6 of 30 and 42, respectively. A private point of a class is an integer in that class and in no other class of the cover.

**In [geometries](../loss0100/README.md#geometry) `555T` and `553T` the class at 70 has a private point in each of $R_0$ and $R_1$.** In particular its residue differs from those of 10 and 30 modulo 5 and from that of 42 modulo 7. These are restrictions on a cover. Neither geometry has been excluded in this word.

## Proof

The [point in the progression of 42](../near0100/README.md) is already known for all 35 geometries. Suppose there is none in $R_0$. Under this supposition [210 lies in the progression of 42](../near0100/README.md#consequences-at-210), as does [126](../trace126/README.md), while [150 follows 30](../traceOneFull/README.md). Also [100 has odd residue](../even100C/README.md). Use the [three orientation bits](../traceOneFull/README.md#proof) of 40, 60 and 100. The following implications use the supposition throughout.

| Step | 555T | 553T |
|---|---|---|
| 70 and 210 agree modulo 5 and differ modulo 7 | [10 comparisons](../other0100/README.md) | [10 comparisons](../other553T/README.md) |
| 270 lies in one of the two progressions | [9 comparisons](../demand270/README.md) | [9 comparisons](../demand553/README.md) |
| Exclude 111 with 250 odd | [21 comparisons](../close270/README.md) | [21 comparisons](../close553/README.md) |
| Exclude all remaining orientations except 101 | [17 comparisons](../prefix270/README.md) and [26 more](../residual270/README.md) | [3 comparisons](../prefix270/README.md) and [40 more](../residual553/README.md) |
| Place 270 in the progression of 30 in 101 | [14 comparisons](../side101/README.md) | [14 comparisons](../side101/README.md) |
| Force 352 onto sixteenth 3 after normalization | [15 comparisons](../right101/README.md) | [15 comparisons](../right101/README.md) |
| Exclude the last sixteenth | [10 comparisons](../finish101/README.md) | [10 comparisons](../finish553/README.md) |

This contradicts the supposition. The stated digit restrictions follow because a matching class at 10 or 30 would contain the trace in $R_0$, and one at 42 would contain the trace in $R_1$.

The [index](index.py) checks exactly one terminating comparison for each nominal assignment with multiplicity. Per geometry it counts eight orientations, 19 choices for 270 after fixing 126, two parities of 250, two choices of agreement at 5, 16 binary addresses of 112, four quarters of 88, 32 binary addresses of 352 and 56 final choices for 330, 198 and 396. The product 69,730,304 counts choices even when an earlier comparison ignores later choices. It is not a count of realizable covers. The [tables](index.txt) give 244 comparisons and 30,057 regional tests per arithmetic mode across both geometries. Run the separate verifiers linked above to establish the individual margins.

## Exchange for multiples of 70

Here the conclusion in $R_1$ applies to **all 35 geometries**. Include $R_0$ too for `555T` and `553T`. Write $A$ for the class at 70. Suppose $m>70$ is a multiple of 70 with $m+1$ prime and all private points of $A$ lie in a single lift $E$ modulo $m$. Let $F$ be the old class at $m$, or the empty set if absent, and $H$ the union of all classes other than $A$ and $F$.

**The class $F$ must occur.** If absent, replacing $A$ by $E$ at modulus $m$ would eliminate 70, contradicting [the necessity of an odd 70](../near0100/README.md#proof). Also $E$ and $F$ are distinct, since $A$ has a private point. The complement of $H$ lies in $E\cup F$. Project $F$ to a class $B$ at 70 and place $m$ on $E$. This preserves the cover. The frame and geometry do not involve $m$ or 70. The new 70 must be odd, so the word and the two progressions are unchanged.

The old private points of 70 are exactly $E\setminus H$ and the new ones are exactly $F\setminus H$. Each set must meet $R_1$, and in the two specified geometries each must meet both progressions. In particular $3\nmid m$ in those two geometries. If $A\setminus E\subseteq H$, then $F\setminus H$ is disjoint from $A$ since $E$ and $F$ are disjoint. Thus $F$ has private points in the required progressions in the **original** cover and is disjoint from $A$ by divisibility. This last hypothesis matters when the original class at $m$ could be redundant inside $A$.

## Application to 280

Suppose 28 agrees with 70 modulo 7, 40 agrees with 70 modulo 5 and the residues of 28 and 40 differ modulo 4. All three are odd. On $A$ the class at 28 occupies two of the four lifts modulo 280, since their least common multiple is 140. The class at 40 occupies one of the other two lifts, since the least common multiple of 40 and 70 is 280 and the two classes use opposite halves. The unique remaining lift $E$ therefore satisfies $A\setminus E\subseteq H$ for $m=280$. The prime 281 makes this modulus admissible.

**Then 280 is present, odd, disjoint from 70 and has a private point in $R_1$. In `555T` and `553T` it also has one in $R_0$.** Given a cover in any of the 35 geometries, one can choose a cover in the same geometry avoiding this simultaneous agreement of 70 with 28 and 40 on opposite halves. Indeed the exchange gives a new 70 distinct from the original one. An odd class at 70 with the two specified digits would be the original one by the Chinese remainder theorem. The exchange may change 280.

The [finite check](plus280.py) verifies the special exchange on the common modulus 840 for all 140 compatible triples at 70, 28 and 40, with [39,340 choices including absence](plus280.txt) at 280. It uses a lower bound for coverage by unchanged classes. Additional coverage removes the same points from the private sets of the old 280 and the new 70.

## Consequence at 420

In `555T` and `553T`, if 60 agrees with 70 modulo 5, it covers one half of the trace of 70 in $R_0$ modulo 420. A missing or redundant class at 420 could cover the other half, contradicting the theorem. Thus 420 must have a private point. If 28 also agrees with 70 modulo 7, then 28 and 60 must agree modulo 4, since opposite halves would cover the entire trace. This removes the hypothesis about 100 in [the earlier implication](../trace100/README.md#consequences-at-420) for these two geometries.

## Limit of the comparison

The contradiction used the freedom to omit 70 locally in $R_0$. As a diagnostic, [restore its ordinary price](restore.py) in the final twenty comparisons and use [one target at 7](../six/events.md) in this region, including its physical discounts. Keep the final conditional addresses and weights fixed, including the assumed agreement of 70 and 210 modulo 5. The largest floor in the [fast](fast.txt) and [signed](signed.txt) tables is respectively −492147929840 and −492147929839 in units of $10^{-15}$, both in case 12 of `555T`. Thus none of these fixed comparisons gives a contradiction after restoration. These numbers do not bound an optimized comparison. In particular one cannot infer the assumed positions of 126, 150, 210 or 270 after withdrawing the supposition.

## Replay

The first two checks need only the project and Python. For the diagnostic use [the external inputs](../choice389/README.md#replay), [ordinary evaluators](../more198Z/README.md#replay) and [optional grouped evaluator](../pairedFast/README.md). Omit `--paired` to use Python integers for the grouped prices.

~~~sh
python3 -B index.py | diff -u index.txt -
python3 -B plus280.py | diff -u plus280.txt -
for mode in fast signed
do
    python3 -Bu restore.py "$NOTE25" "$UPDATE" "--$mode" --paired | diff -u "$mode.txt" -
done
~~~
