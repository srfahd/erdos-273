# Agreement modulo 5 and the private points of 10 and 30

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../finish1100/README.md#conditional-theorem). The sole remaining word is `0100100`. Use the original progressions $R_0,R_1$ of 30 and 42 modulo 6 respectively. **If 70 has no private point in $R_0$, the digits of 70 and 210 agree modulo 5 and differ modulo 7.** This implication holds in all [35 geometries](../loss0100/README.md#geometry).

Under the same supposition the following two restrictions hold.

* The private points of 10 occupy at least three residues modulo 7, or exactly two with both represented in each of $R_0,R_1$.
* Remove the classes at 30, 70 and 210. The uncovered points in $R_0$ occupy at least three residues modulo 7. These include the private points of 30 and can also include points covered only by 30 and 70 in the original cover.

## Proof of agreement

The [point in the progression of 42](../near0100/README.md) is already known. Suppose throughout that 70 has no private point in $R_0$. Then [210 is in the progression of 42 and disjoint from 70](../near0100/README.md#consequences-at-210), [126 lies in the progression of 42](../trace126/README.md), [150 lies in the progression of 30](../traceOneFull/README.md) and [100 is odd](../even100C/README.md).

The supposition has been excluded in [555T and 553T](../both70/README.md) and [LSX and the six B geometries](../twoWeak/README.md). In [333T and 335T](../twoWeak/README.md) the agreement is already proved. This leaves 24 geometries with 1,388 nominal placement choices.

~~~text
00 01 10 11 0S 1S 35X 53X 330 550
331O 333O 335O 551O 553O 555O
331D 333D 335D 551D 553D 555D 331T 551T
~~~

Suppose the two digits at 5 are distinct. Use [the same distinct-digit comparison](../twoWeak/README.md#a-distinct-digit-comparison) in each of the eight orientations $shp$ of 40, 60 and 100 relative to 28. Here **all eight orientations leave 250 and 270 unrestricted**. For binary eighth $q$, ternary ninth $j$ and large region $z$ the compulsory individual lengths before the events for 70 and 210 are

```math
\begin{aligned}
1000a &= 200+240[z=0]+40[q\equiv p\bmod 2]+200[q\equiv s\bmod 4]+200[z=0][q\equiv h\bmod 2],\\[1pt]
7b &=[q\text{ even}]+z(1+[3\mid j]),\qquad 11c=1+z .
\end{aligned}
```

Region 0 is covered by the classes other than 70, so take the actual sublist without 70 there. In region 1 take the [enlarged union of two digits at 5](../other0100/README.md#enlarged-union-in-region-1) with one additional condition at 7. Both targets are present throughout region 1. In particular the comparison lengths $U=1-H_5(a)$ and $T=\min(U,2v_5)$ for the mixed union strips are independent of $j$, even in geometries with deleted rows. The [row deletion bounds](../lostRest/README.md#local-inequalities) apply to the other factors with their actual ternary dependence. Use the [simultaneous deletions](../columns1100/README.md#simultaneous-rows-and-columns) and charge each remaining label at the maximum over its projected addresses after summing the weighted tests. No mixed credit or overlap correction enters.

Each of the 192 comparisons gives a strictly positive floor, contradicting the nonpositive bound required of a cover. This proves agreement at 5. Both classes are odd and disjoint, so their digits at 7 must differ.

## Moving 30 to the progression of 42

Write $G$ for the common digit at 5 and $x,y$ for the digits of 10 and 30 respectively. We have $G\ne x$ by the private point of 70 in $R_1$ and $x\ne y$ by [necessity of 30](../routes389/README.md). The argument allows $G=y$. Since $R_0$ is covered without 70, the two classes at 70 and 210 can be replaced in the coverage calculation by their traces in $R_1$. Both traces are contained in the single class $C$ modulo 30 with digit $G$ in $R_1$. All other odd integers outside the two progressions are already covered by 6.

In each replacement below put 30 on $C$. Keep 42 and all frame labels other than 10 unchanged. The parity of 10 remains odd. A successful replacement would give a covering with 30 and 42 in the same progression, contradicting [the word theorem](../finish1100/README.md#conditional-theorem).

**At 30.** Keep 10 unchanged. After omitting 30, 70 and 210 the only points still needing coverage in $R_0$ are in the old class at 30. If they use at most two residues modulo 7, choose 70 to cover the first on the odd parity with digit $y$ at 5. Choose 210 to cover the second in $R_0$ with that same digit. If fewer residues occur, any unused choice can be made arbitrarily. This proves the required spread.

**At 10.** Put 10 on the digit $y$ on the odd parity. It covers the old class at 30. All points of the old class at 10 other than its private points have coverage by unchanged classes because $x$ differs from $y$ and $G$. Within that class, 70 can cover any one residue modulo 7 in both progressions and 210 any one residue in one chosen progression. Thus all private points cannot lie in one column and one additional cell of the two-row array indexed by progression and residue modulo 7. This excludes every support of size at most two in the residue coordinate except two residues both represented in both progressions. Here and above the Chinese remainder theorem realizes each chosen class.

The replacements allow an extra refinement. In the first argument one may also reuse any finite set of other admissible moduli whose classes are absent or contained in $C$. In the second one may additionally reuse those contained in the new class at 10. Keep the frame, 42 and the four labels under discussion out of this set. Every old class so reused stays covered, and is disjoint from the points being tested. After deleting from the tested set any points covered by one freely chosen new class per reused modulus, the same spread restrictions still hold. Otherwise the very same replacements give the contradiction.

The [finite control](spread.py) works modulo 210 with the original 6 normalized. It checks all possible supports on the seven columns or fourteen cells, using the least coverage required from unchanged classes. It verifies [30,400 and 4,640 replacements](spread.txt) at 10 and 30 respectively. It does not assume that every nominal support is realized.

## Verification

The [verifier](check.py) uses 14,473 regional tests in the 192 comparisons. The [fast](fast.txt) and [signed](signed.txt) minimum normalized floors are 72409214 and 72409217 in units of $10^{-15}$, both in case 35X-111. The [audit](audit.txt) checks 6,057,728 projected residues and 22,592 pure prices. It reconstructs 3,766 profiles and checks the partition together with the earlier results.

Use the [external inputs](../choice389/README.md#replay) and [ordinary price evaluators](../more198Z/README.md#replay). In this directory run with assertions enabled.

~~~sh
python3 -B spread.py | diff -u spread.txt -
python3 -B audit.py | diff -u audit.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
~~~
