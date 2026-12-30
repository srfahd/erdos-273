# Locating 270 and four classes in the other region with the first witness set on 13

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and placements of the full-set theorem](../oneFull/README.md#conditional-theorem) with word `0100100`, geometry `555T`, orientation `101` or `111`, 150 in the progression $R_0$ of 30 and 210 in the progression $R_1$ of 42. Suppose the sets of witnessing quarters are $A=\lbrace 1,3\rbrace$ and $B=\lbrace 0,1,2,3\rbrace$.

**The class at 250 occurs and is odd. The class at 270 occurs in $R_0$. The classes at 198, 330, 378 and 396 occur in $R_1$.**

## Proof

Use [126 in region 1](../force126T/README.md) and [the agreement of 70 and 210 modulo 5](../allLeft/README.md), since $A$ is missing a quarter. Apply [the grid tests](../liftR1/README.md#two-tests-on-the-same-grid) in region 0 to delete 150 on quarters 0 and 2, permitting the local reassignments in the test. Its remaining support is precisely one half. Keep region 1 intact, with 70 and 210 on their common digit.

Use [the placement comparisons](../place111/README.md#proof) with the modified support of 150 and the half of 60 prescribed by each orientation. Repeat the following steps separately for each orientation.

1. Test 250 and 270 separately for absence or even parity in the original coordinates. Give an absent class a nominal even address. In transformed coordinates impose odd parity at that label. Both comparisons are positive. In particular 270 lies in one of the two regions, as a class contained in the progression of 6 can first be deleted without changing either witness set.
2. Keep 250 odd and 270 in either region. Test 330 and 378 separately for absence or placement outside region 1, forbidding that label the address 4 modulo 6 in transformed coordinates.
3. Keep the restrictions of step two and put 330 in region 1. Test 198 and 396 separately for absence or placement outside region 1.
4. Keep 250 odd and 330 in region 1. Test 270 in region 1. With 126 in third zero, [two comparisons](../first270/README.md#proof) suffice. Put 270 in ninth $i=0$ if in the same third as 126 and in ninth $i=1$ otherwise. This normalization preserves the ternary tree. Only the region is imposed in the mixed prices.

Let $h$ be the middle bit of the orientation, $q$ a binary eighth, $j$ a ternary ninth, $z$ the region and $s$ the step. The lengths before marking are

```math
\begin{aligned}
1000a &=200+8[s\ge2]+200[z=0]+40[q\text{ odd}]+200[q\bmod4=1]\\[1pt]
&\qquad+200[z=0][q\bmod2=h]+40[z=0][q\text{ odd}]\\[1pt]
&\qquad+200[s=4][z=1][j=i],\\[1pt]
7b&=[q\text{ even}]+z(1+[3\mid j]),\qquad 11c=1+z .
\end{aligned}
```

The last three terms at 5 count 60, the shortened 150 and the row of 270, respectively. Mark 70 at 7 throughout. Mark 210 at 7 in region 1, grouping it with 70 when $2\gamma_7/7\le1$. In steps three and four mark 330 at 11 in region 1. Use [the same compression](../left270/README.md#proof) after computing the bounds on the joint grid. In particular the third of 126 and the ninth of 270 enter on the same fibres before sorting. The positive margins contradict all sixteen proposed placements or absences, giving the result.

## Verification

The [verifier](check.py) reads one gzip file per comparison. Of 2,283 regional tests, 683 use grouped prices. All mixed credit floors are zero. The minimum floor in units of $10^{-15}$ occurs at `111-ninth-0` and is 3027467022 in [fast](fast.txt) and 3027467023 in [signed](signed.txt) arithmetic.

The [audit](audit.txt) checks all nine possible positions of 270, 503,552 projected residues, 652 rank profiles and 205 physical profiles. Direct prefix integration checks 1,551 grouped prices, one request at each observed binary depth. Use [the same inputs and evaluators](../place02/README.md#verification) and run in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
~~~
