# The common third of 126 and 378

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and placements used to locate 462 and 336](../alsoRightT/README.md#conditional-theorem). In particular we are in `555T` with orientation `111` and witness sets `023` and `0123`. The progression $R_0$ contains 30 and 150, and $R_1$ contains 42, 210 and 270.

**The residues of 126 and 378 agree modulo 9 and differ modulo 7.** There is no assumption on the digit of 270 modulo 5.

## Proof

Use [the placements and original supports](../union198T/README.md#proof) with the quarter $r=0,1,3$ of 88 as the only case label. Prescribe only region 1 for 396. Keep 198 and 396 separate.

Suppose the ninth of 378 lies outside the third of 126. Both labels are compulsory and each imposes one individual requirement at 7. In every test in region 1 their supports are disjoint and both have the full binary width. Apply [the comparison on the union of their supports](../union198T/README.md#combining-disjoint-ternary-supports) with 126 as the combined indicator and 378 moved to the end with charge zero. Their union has width $4/9$. Use $D=6$ in the strip calculation, including the corresponding split of the outer discount at 5.

Keep [the original physical counts](../union198T/README.md#physical-bounds) with 126 on third zero. In region 1 the contribution to $7b$ from the two labels remains $[3\mid j]+[j=p]$, with $p$ outside third zero. These are the physical positions before compression. Among the [seven simultaneous representatives](../half280T/README.md#simultaneous-ninths) of the ninths of 270 and 378, the condition on $p$ leaves
```math
(i,p)\in\{(0,1),(1,1),(1,2),(1,4)\}.
```
Use the same extrema separately for each test. The three positive margins exclude disjoint ternary supports. If the two residues also agreed at 7, the class of 126 would contain the class of 378, contradicting [the private point at 378](../moreRightT/README.md).

## Verification

The [verifier](check.py) uses [integer weights](weights.gz) on 331 regional tests including 70 grouped tests. The minimum floor in units of $10^{-15}$ occurs at quarter 3 of 88 and is 40677150 in [fast](fast.txt) and 40677151 in [signed](signed.txt) arithmetic. The [audit](audit.txt) checks 94,416 projected residues, all 54 admissible simultaneous positions of the ninths and 59 distinct combined pricing requests. Splitting the outer strip directly before rounding gives 28,944 identical increments and 1,559 for which the verifier rounds up by one further unit.

Use the [same external inputs and compiled evaluators](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
~~~
