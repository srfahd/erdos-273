# A private point at 180 in all eight orientations of 555T

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../finish1100/README.md#conditional-theorem) including the external estimates of Sergio Pérez. In word `0100100` and [geometry `555T`](../loss0100/README.md#geometry), **180 occurs and has a private point**. This holds for every orientation and for all possible placements of 150 and 210. There is no condition on the sets of witnessing quarters.

In particular this removes [the possible redundancy in the half of 28](../half180V/README.md#insertion-and-private-points). When the class at 180 lies in the progression of 30, it differs from 10 and 30 modulo the respective moduli. If it lies on the half of 60 in that progression, it also differs from 60 modulo 60. Each contrary agreement would give containment.

## Proof

Suppose 180 is absent. In the [comparison with one marked label](../even210/README.md#physical-lengths), use [150](../odd150all/README.md#conditional-theorem) and [210](../even210/README.md#conditional-theorem) each in the union of the two large regions, 0 and 1, corresponding to the progressions of 30 and 42 modulo 6 respectively. Use [126 in region 1](../force126T/README.md#conditional-theorem). In transformed addresses these are residues 0 or 4 modulo 6 for 150 and 210 and residue 4 modulo 6 for 126. Use only parity for 88. No new restriction is placed on 112, 198, 240, 250, 270, 280, 330, 336, 378, 396, 420, 462 or 600.

The tags give the orientation bits $s,h,p$ of 40, 60 and 100 relative to 28. For each binary eighth $t$, ternary ninth $j$ and large region $z$ use
```math
\begin{aligned}
1000a &=200+200[z=0]+40[t\bmod2=p]+200[t\bmod4=s]\\[1pt]
&\qquad+200[z=0][t\bmod2=h],\\[1pt]
7b &=[t\text{ even}]+z(1+[3\mid j]),\qquad 11c=1+z .
\end{aligned}
```
These compulsory lengths count 10, 30, 100, 40 and 60 at 5, then 28, 42 and 126 at 7 and 22 and 66 at 11. Only 126 has a prescribed third in the physical counts, normalized to third zero. Mark 70 alone in both large regions as in [the single event calculation](../even210/README.md#a-single-marked-event). The mixed list retains 150 and 210 with their full original prices whenever active. No assumption on their digits is needed. Use [the binary and ternary sorts](../octQ0/README.md#tests-at-depth-four) on the same physical fibres. The rounded intersection credit is zero in all eight comparisons.

In **every** test including the small regions, move 180 to the end of the order and set its price to zero. This removes one mixed label of type $(2,2,1,0,0)$. It is neither a pure binary and ternary fee nor part of the high budgets. By [the sublist bound](../rederive339/README.md#compression-and-one-hand-calculation), a price is the increment between successive prefixes of the compressed list. The first 516 prefixes are exactly the prefixes of the list without 180. The same holds for the discount, since it is computed on labels coprime to 5. Thus the remaining prices already bound any active sublist in a cover without 180. Its zero price contributes zero at every projected address.

With the [integer multipliers](weights.gz), the verifier subtracts the high budget, the tail and the sum of maximal charges from the weighted demand. This difference must be nonpositive for a cover. All eight normalized lower bounds are positive. This contradiction proves necessity. Deleting a redundant 180 would preserve the hypotheses, including all six geometric labels, so 180 has a private point.

## Verification

The [verifier](check.py) uses 680 regional tests. The smallest lower bounds in units of $10^{-15}$ occur in `010` and are 19,440,556,384 [fast](fast.txt) and 19,440,556,385 [signed](signed.txt). The [audit](audit.py) checks 251,776 projected residues, 127 physical profiles, 292 sorted rank profiles and the position of 180 at the end of every mixed order. See [the audit transcript](audit.txt).

The [sublist check](direct.py) removes 180 from the actual order and uses the pure Python evaluator on 516 labels. It compares all 350,880 resulting increments with the signed evaluator on the 517-label orders after setting the final price to zero. See [the transcript](direct.txt).

Follow [the input and build instructions](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -Bu direct.py --signed 2 | diff -u direct.txt -
~~~
