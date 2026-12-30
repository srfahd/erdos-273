# Locating 420 when the first witness set misses only the quarter of 40

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and placements of the full-set theorem](../oneFull/README.md#conditional-theorem) with word `0100100`, geometry `555T`, orientation `101` or `111`, 150 in the progression $R_0$ of 30 and 210 in the progression $R_1$ of 42. Suppose the sets of witnessing quarters are $A=\lbrace 0,2,3\rbrace$ and $B=\lbrace 0,1,2,3\rbrace$.

**The class at 420 occurs and lies in one of $R_0,R_1$.**

## Proof

Use [126 with 42](../force126T/README.md) and [the common digit of 70 and 210 at 5](../allLeft/README.md), since $A$ misses quarter 1. Suppose 420 is absent or even. Give a missing class a nominal even address. This is odd parity in transformed coordinates. If an odd class at 420 were contained in the progression of 6, it could first be deleted without changing either witness set.

Prescribe the quarter $r$ of 88 by the transformed residue $2r$ modulo 8. The simultaneous interchange of quarters 0 and 2, transporting the finer addresses with them, preserves $A,B$ and all the other prescribed positions. Hence $r=0,1,3$ suffice. The suffix `q0`, `q1` or `q3` identifies this quarter in the `even420` comparisons.

Omit 150 on quarter 1 by the [local choices of the first grid test](../liftR1/README.md#two-tests-on-the-same-grid). Use the [three-quarter support calculation](../sixQuarters/README.md#three-quarters-in-a-mixed-test) for its mixed costs. The full-region price uses the average of depths one and two. The half of 28 is filled and the opposite half retains only quarter 3. In a quarter or eighth test, clip a filled label to the tested width and move a missing label to the end of the price order with charge zero.

Keep the whole second region. Normalize 126 to third zero there. With $h$ the middle orientation bit, region $z$, binary eighth $q$ and ternary ninth $j$, the physical lengths before marking are

```math
\begin{aligned}
1000a &=200+200[z=0]+40[q\text{ odd}]+200[q\bmod4=1]\\[1pt]
&\qquad+200[z=0][q\bmod2=h]+40[z=0][q\bmod4\ne1],\\[1pt]
7b&=[q\text{ even}]+z(1+[3\mid j]),\qquad 11c=1+z+[q\bmod4=r].
\end{aligned}
```

Mark 70 at 7 throughout and 210 in region 1. In that region use the [grouped comparison](../fourTwo/README.md#retaining-the-common-digit-in-the-full-region) when $2\gamma_7/7\le1$ and ordinary prices otherwise. No mark at 11 is used. Apply [binary and ternary compression](../octQ0/README.md#tests-at-depth-four) after counting the contributions on the same physical fibres. All six margins are positive without mixed credit. This excludes every tested placement, proving the assertion.

## Diagnostic comparisons

Eight further lists of integer weights give negative margins. In each orientation, omit the physical column of 88 and impose only its known parity in the prices. Test 250, 270 and 420 separately for absence or even parity. In `out330` test 330 for absence or location outside region 1. None of these comparisons assumes any of the other placements under test. Negative margins are inconclusive. For example, the two `even420` lists without a quarter suffix fail even though splitting on 88 gives the theorem above.

## Verification

The [verifier](check.py) uses [integer weights](weights.gz) from linear programming searches. The six successful comparisons use 633 regional tests, 232 grouped. Their minimum floor in units of $10^{-15}$ occurs at `111-even420q0` and is 1239465059 in both [fast](fast.txt) and [signed](signed.txt) arithmetic. The eight diagnostic lists use 1,259 tests, 422 grouped.

The [audit](audit.txt) checks 440,608 projected residues, 127 physical profiles and 579 rank profiles. It checks all 252 distinct grouped requests by splitting the ranks, with direct prefix integration at each observed depth. It recomputes 43 distinct averaged requests with the intermediate threshold, checking the one-unit rounding allowance.

Use [the same inputs and compiled evaluators](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
~~~
