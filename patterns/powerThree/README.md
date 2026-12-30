# Three further positions when both sets of witnesses are 012

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the hypotheses for four odd classes](../powerPair/README.md#conditional-theorem). In particular the geometry is `555T`, orientation `101` or `111`, 150 is in the progression $R_0$ of 30, 210 is in the progression $R_1$ of 42 and both sets of witnessing quarters are `012`.

**The classes at 198, 330 and 396 all occur in $R_1$.** Each differs from 66 modulo 66 and from 22 modulo 22. The class at 396 differs from 198 modulo 198. No agreement or disagreement of 70 and 210 is assumed.

## Proof

Use the [four odd classes](../powerPair/README.md). In the [transformed regions](../routes389/README.md#proof) impose even parity on 250 and 280 and residue 0 or 4 modulo 6 on each of 270 and 420. For each of 198, 330 and 396 in turn suppose that it is absent or outside $R_1$, using a nominal small address if absent. Forbid residue 4 modulo 6 to that label and leave the other two unrestricted. Keep 378 free.

For `101` and for the comparison at 330 in `111` use only the compulsory parity of 88 and set $r=4$ as a sentinel. In the remaining two comparisons fix the quarter $r$ of 88, using representatives 0, 1 and 3. Exchanging the two binary subtrees at 0 and 2 preserves the quarter of 40, the halves of 28, 60 and 100 and **both** retained masks `012`.

Use the [same two shortened labels and prices](../powerPair/README.md#proof) with the following additions to the physical lengths. Add $1/125$ to $a$ from 250 in both large regions. Add $1/11$ to $c$ on the quarter of 88 when specified. Explicitly for binary eighth $q$, ternary ninth $j$, middle orientation bit $h$ and region $z$ these lengths before the marks are

```math
\begin{aligned}
1000a &=208+200[z=0]+40[q\text{ odd}]+200[q\bmod4=1]\\[1pt]
&\qquad+200[z=0][q\bmod2=h]+40[z=0][q\bmod4\ne3],\\[1pt]
7b&=[q\text{ even}]+z(1+[3\mid j]),\qquad
11c=1+z+[q\bmod4=r].
\end{aligned}
```

Neither additional label participates in the [local changes of digits](../liftR1/README.md#two-tests-on-the-same-grid), since their respective types are 125 and 11. The mixed calculation retains the same projected address of each label when maximizing over the allowed locations. No extra mixed or overlap credit enters.

The margins in the ten comparisons are positive. Thus each forbidden placement is impossible. The congruence claims follow by containment. Agreement with a listed divisor would allow deletion of the larger class while preserving coverage. These deletions preserve both masks since the divisor and the deleted class have types among 11 and 55, outside the four movable types, and the union of the fixed labels would be unchanged on every fibre.

## Verification

The [verifier](check.py) uses 961 regional tests including 71 strip averages. The [audit](audit.txt) checks 314,720 projected addresses, the mask lengths and 388 physical profiles. The minimum normalized floor is 3271360945 in units of $10^{-15}$ in [fast](fast.txt) and [signed](signed.txt) arithmetic, at `101-012-012-396-4`.

Only the integer weights from the linear programming search enter verification. Use the [inputs and price evaluators](../sixQuarters/README.md#verification) and run in this directory.

~~~sh
python3 -B audit.py | diff -u audit.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
~~~
