# Two separate targets at 7 in region 1

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../finish1100/README.md#conditional-theorem) and word `0100100`. Use the [35 geometries](../loss0100/README.md#geometry) and let $R_0,R_1$ be the original progressions modulo 6 containing the classes at 30 and 42 respectively.

* **In `LSX`, `331B`, `333B`, `335B`, `551B`, `553B` and `555B`, the class at 70 has a private point in each of $R_0,R_1$.** As in [the two earlier geometries](../both70/README.md), it follows that its digit at 5 differs from those of 10 and 30 and its digit at 7 differs from that of 42.
* In `333T` and `335T`, **if 70 lacks a private point in $R_0$, the digits of 70 and 210 coincide at 5 and differ at 7**.

The seven geometries in the first assertion correspond to 656 of the 2,048 nominal location choices. The two in the second assertion correspond to two choices. The results constrain covers within these geometries.

## Assumptions of the contradiction

By [the private point theorem](../near0100/README.md) there is always a private point of 70 in $R_1$. Suppose throughout the comparisons that there is none in $R_0$. Under this supposition [210 lies in the progression of 42 and is disjoint from 70](../near0100/README.md#consequences-at-210), [126 lies in the progression of 42](../trace126/README.md) and [150 lies in the progression of 30](../traceOneFull/README.md). Also [100 is odd](../even100C/README.md). In $R_0$ omit 70 because its trace has other coverage. The remaining mixed prices from the full order apply to this [sublist](../rederive339/README.md#compression-and-one-hand-calculation).

Use exactly [the ten cases and physical lengths](../other0100/README.md#cases). In orientations 000 to 110 leave 250 and 270 free. For 111 use C for a small 250, R for a large 250 with 270 in $R_0$ and X for a large 250 with 270 outside $R_0$. Only R takes [the overlap correction](../more198Z/README.md#the-overlap-correction), with fine length 88. In these nine geometries all 81 rows of region 0 remain. The only possible large-region deletion is a row of region 1 in 331B and 551B.

Use the [simultaneous deletions](../columns1100/README.md#simultaneous-rows-and-columns) in each geometry. In LSX, 108 can use either large region and 162 either small region. Keep both in the price list. In a B geometry, 108, 162 and 486 remove rows, while 96 is priced on either large region or the small region of 108. For T use the specified row and column deletions. Apply [compression through binary depth four](../octQ0/README.md#tests-at-depth-four) and [the deletion bounds](../lostRest/README.md#local-inequalities) for every geometry, including the actual test demands, profiles and prices. In region 1 the length at 5 in all these cases is independent of the ternary position.

## Two ordinary targets

For the seven geometries in the first assertion, use the [enlarged event proof](../six/events.md) in region 1 with $g=1$, $p=1$, $r=0$. The first target is 70. The second is 210, playing the role of the extra target at 7 in that proof. Both are active throughout region 1, each imposing a single digit condition at 7 on its own digit at 5. Their digits at 5 may be equal or different. Use ordinary mixed prices throughout.

Specifically, with $a,b,c$ the compulsory individual lengths, suppress 70 first and 210 second among targets of this type. Enlarge their events separately. The lower bounds $w_1,w_2$ on the two comparison lengths are those in the [event argument](../six/events.md#suppression-order-and-events). Write $U=1-H_5(a)$, $V=1-H_7(b)$, $W=1-H_{11}(c)$ and $d=H_7(b+1/7)-H_7(b)$. As $b\le3/7$, the cap does not truncate even after adding two conditions. By convexity the discount on their intersection is at least $1-V+2d$. Thus $J=(w_1+w_2)d$. The pure coefficient is $(UV-J)W$. For joint rank zero at 5 and 7 take

```math
\max(0,(U-v_5)(V-v_7)-J)
```

before the factor for 11, using the [signed bound for short parts](../six/events.md#high-and-pure-bounds). Keep the separate factors for a positive indicator at either prime or a vanishing reference width. The verifier records the optional mixed intersection credit in region 1. Its value is zero in every stored comparison, so the contradiction already uses the base margin alone.

## A distinct-digit comparison

For 333T and 335T suppose additionally that the two digits at 5 differ. Apply [the enlarged union comparison](../other0100/README.md#enlarged-union-in-region-1) in region 1 with $T=\min(U,2v_5)$ and $J=Td$. This uses the union prices and the single extra condition on the union of the two digits. The estimates are recomputed for the two different small diagrams, using the same ten weight files. The contradiction gives agreement at 5. As the two classes are odd and disjoint, their digits at 7 must differ.

## Verification

The [manifest](weights.txt) assigns 80 files to 90 comparisons with 6,858 regional tests counting each comparison. The [fast](fast.txt) and [signed](signed.txt) minimum normalized floors are 697559525 and 697559526 respectively in units of $10^{-15}$, both in case 555B-X. Hence all comparisons contradict the nonpositive bound required of a cover. The [audit](audit.txt) enumerates 2,841,040 projected residues, checks 8,544 pure prices and reconstructs 1,722 profiles, including the region 1 union strips and row deletions.

Use the [external inputs](../choice389/README.md#replay) and [ordinary price evaluators](../more198Z/README.md#replay). In this directory run with assertions enabled.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
~~~
