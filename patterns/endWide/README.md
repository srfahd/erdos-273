# Exclusion of 333D, 335T and 335D for 0101100

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem). **A covering with word `0101100` admits none of the geometries `333D`, `335T` or `335D`.**

## Proof

In each geometry [the orientation and location comparisons](../ahead3/README.md) force R. Hence 250 uses the large parity, 126 and 198 are in region 1, and 270 is in region 0. Use [the seven cases of 112 and 88](../finish555D/README.md#the-last-seven-comparisons) and the [single-eighth tests](../octQ0/README.md#tests-at-depth-four) on the two full large regions. The odd class at [88 is necessary](../finish0103/README.md). In S, 112 can be absent or on the small parity. Cases H1 and H3 put 112 on the indicated eighth and allow 88 in any quarter. In Q0 through Q3, 112 is on eighth 0 and 88 occupies the indicated quarter. These cases are exhaustive by the same prefix permutations as in [the final comparisons for 333T](../end333T/README.md#exhaustion).

Take the compulsory length at 5 from [the physical calculation for Q0](../octQ0/README.md#physical-data). Write $I$ for the indicator of the prescribed eighth of 112, zero in S, and $K$ for the indicator of the prescribed quarter of 88, zero in S, H1 and H3. In the notation of that calculation use

```math
7b=[q\text{ even}]+z(1+[3\mid j])+I,\qquad 11c=1+z+K.
```

Use the enlarged event at the [common digit of 70 and 210](../unionPortfolio/README.md). Since $7b+1+z\le6$, the same joint estimate applies. Even in Q0 and Q2 the position of 352 is free in the mixed comparison. We take no physical credit for 352. Keep the actual [small-region diagrams](../ahead3/README.md#proof) for each geometry. In particular 256 has a price on the large parity in D and removes a column from each small region in T.

The [verifier](check.py) recomputes all 21 cases. The [audit](audit.txt) enumerates 2,048 nominal triples of residues for each geometry and checks the address projections, diagrams and compressed coefficients. The minima of the normalized floors in units of $10^{-15}$ are as follows.

| Geometry | Tests | Grouped | [Fast](fast.txt) | [Signed](signed.txt) | Case |
|---|---:|---:|---:|---:|---|
| 333D | 777 | 209 | 2978867856 | 2978867856 | Q2 |
| 335T | 812 | 226 | 10085167183 | 10085167184 | Q2 |
| 335D | 745 | 201 | 61920547818 | 61920547819 | Q2 |

All floors are positive, contradicting the nonpositive comparison required for a cover in each case.

## Reproduction

Use the [external inputs](../choice389/README.md#replay) and [accelerators](../more198Z/README.md#replay). In this directory run with assertions enabled.

~~~sh
python3 -B audit.py | diff -u audit.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" 2 | diff -u "$mode.txt" -
done
~~~
