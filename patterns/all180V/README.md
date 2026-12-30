# Necessity of 180 for the twelve pairs represented by (10,6)

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame for the twelve pairs and the external estimates of Sergio Pérez](../finish1100/README.md#conditional-theorem). In any such cover **180 occurs and has a private point**, with no further hypothesis on the geometry, orientation, or sets of witnessing quarters. Consequently its residue differs from the residues of 4, 6, 10, 12, 18, 30, 36 and 60 modulo the respective moduli.

## Proof

Work in [the necessary word `0100100`](../finish1100/README.md#conditional-theorem). As before, let $R_0,R_1$ be the progressions of 30 and 42 modulo 6 respectively. Assume 180 is absent.

Use [the 35 geometries](../loss0100/README.md#geometry) and the [single marked event comparison](../even210/README.md#physical-lengths). This includes the same compulsory individual lengths, marking only 70 in each large region. Keep [150](../odd150all/README.md#conditional-theorem) and [210](../even210/README.md#conditional-theorem) in the ordinary mixed list, each allowed either $R_0$ or $R_1$. These give transformed residues 0 and 4 modulo 6. The compulsory lengths do not count either of them. There is no restriction on 126, 198, 250, 270, 330, 378, 396 or 420.

In each regional test put 180 last in the mixed order and give it price zero. The [sublist comparison](../rederive339/README.md#compression-and-one-hand-calculation) applies since the first 516 prefixes are exactly the prefixes of the list without 180. The same holds for the discount on labels coprime to 5. The omitted modulus is of mixed type $(2,2,1,0,0)$ and is absent from the physical counts, pure fees and high budgets. The final zero contributes nothing on any projected residue, including in the small regions. No credit for overlaps is taken.

Use [the weights from the exclusion of even 150](../odd150all/check.py) for 259 comparisons and [local integer weights](weights.gz) for 21. In each comparison recalculate all prices with the new supports and orders. Subtract the high budget, tail and sum of maximal charges from the weighted demand as in the earlier comparison. A cover requires this difference to be nonpositive. All 280 normalized lower bounds are strictly positive. This proves necessity.

Deletion of any redundant 180 would preserve the frame and give the excluded case of absence. The listed classes are present by the frame and [the placements of 30 and 60](../routes389/README.md#conditional-theorem). Each listed modulus divides 180, so agreement at any of them would exclude a private point.

## Three lifts

Consider the three admissible moduli 108, 270 and 540. If $k$ of them are absent, **the private points of 180 occupy at least $k+1$ distinct lifts modulo 540**. In particular at least one of the three moduli occurs.

Otherwise assign each occupied lift a different absent modulus and insert its reduction to that modulus. Each of the three moduli $m$ satisfies $\operatorname{lcm}(m,180)=540$, so the inserted class covers the assigned lift. Delete 180. Every point remains covered, the moduli are distinct and the frame is unchanged. The proof of necessity allows all geometries, including any new geometry caused by inserting 108. This is a contradiction.

## Verification

[A direct check](lifts.py) verifies the primalities and [all 5,940 injections](lifts.txt) of occupied lifts into available moduli.

The [verifier](check.py) uses 15,117 regional tests. Both minima occur at `35X` in orientation `010`, with 1,066,025,933 [fast](fast.txt) and 1,066,025,934 [signed](signed.txt) in units of $10^{-15}$. The [audit](audit.py) checks the partition of 2,048 nominal placements, orientations, diagrams, support projections, physical profiles and the final position of 180 in every test. See [the audit transcript](audit.txt).

The [sublist spot check](direct.py) selects one test per geometry, removes 180 from the list and evaluates all 516 remaining prices in pure Python. It compares all 18,060 prices to the signed implementation on the full orders with 180 last. See [the transcript](direct.txt).

Use the [external inputs](../choice389/README.md#replay) and [ordinary price evaluators](../more198Z/README.md#replay) with assertions enabled in this directory.

~~~sh
python3 -B lifts.py | diff -u lifts.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -Bu direct.py --signed 2 | diff -u direct.txt -
~~~
