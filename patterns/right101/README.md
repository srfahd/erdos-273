# Locating 352 in orientation 101

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem), word `0100100`, [geometry](../loss0100/README.md#geometry) `555T` or `553T` and [orientation](../traceOneFull/README.md#proof) `101`. Suppose 70 has no private point in the progression of 30 modulo 6. **Then 250, 112 and 352 are present with odd residues. After the binary normalization below, 112 uses eighth 0, 88 uses quarter 3 and 352 uses sixteenth 3.**

## Proof

Use [the placement of 270 in the progression of 30](../side101/README.md), putting it on ninth 0 of region 0. Put 126 on third 0 of region 1. In both large regions 28 uses the even half of the binary eighths, 40 uses quarter 1 and 100 uses the odd half. The class at 60 uses the even half of region 0.

Use [the seven positions S, H1, H3, Q0 through Q3](../close270/README.md#proof) of 112 and 88. In H1, H3 and Q1 keep 250 unrestricted. In S, Q0, Q2 and Q3 split 250 into A for the large parity and C for the small parity or absence. In Q3A the eighth of 112 is 0 and the quarter of 88 is 3. Split further according to the binary sixteenth of 352.

| Suffix | Positions of 352 |
|---|---|
| s | Small parity or absent |
| 0 | 0, 8 |
| 1 | 1, 5, 9, 13 |
| 2 | 2, 6, 10, 14 |
| 3 | 3, 7, 11, 15 |
| 4 | 4, 12 |

These are [the same six orbits](../octQ0/README.md#physical-data) because interchanges within quarters fixing eighth 0 still preserve the specified quarter of 88. In the mixed prices keep the eighth of 352, which is all its binary address retains upon projection modulo 144. The suffix 3 in Q3A is the one case left by this proof.

Take $q=t\bmod8$ for binary sixteenth $t$. Write $j$ for the ternary ninth and $z$ for the large region. Let $I,K,U$ indicate respectively a prescribed eighth of 112, quarter of 88 and sixteenth of 352, using zero whenever the address is unspecified. The lower bounds before marking the two targets on the common digit are

```math
\begin{aligned}
1000a &=200+240[z=0]+8[\text{A}]+40[q\text{ odd}]+200[q\bmod4=1]\\[1pt]
      &\quad +200[z=0][q\text{ even}]+200[z=0][j=0],\\[1pt]
7b &=[q\text{ even}]+z(1+[3\mid j])+I,\qquad 11c=1+z+K+U .
\end{aligned}
```

As in [the location proof](../demand270/README.md#proof), omit the price of 70 in region 0 and use the enlarged common digit and eligible grouped prices in region 1. The maximum $7b$ is four. Use [the tests on single eighths](../octQ0/README.md#tests-at-depth-four) with each geometry's [actual small diagrams](../other553T/README.md#proof). No intersection or overlap credit is taken.

## Verification

The [verifier](check.py) uses 15 comparisons per geometry. In `553T` the direct transfer failed for Q2A and Q3A2, so those two use fresh weights. The [binary enumeration](orbits.py) checks 32 permutations on 4,096 assignments and independently counts [16 assignments](orbits.txt) in Q3A3 before the choice of ninth. The [audit](audit.txt) covers 36,864 assignments per geometry including the ninth, 944,160 projected residues and 101,520 physical entries with multiplicity. There are 4,370 tests, 982 omissions and 1,357 grouped requests. The [fast](fast.txt) and [signed](signed.txt) minimum normalized floors in units of $10^{-15}$ are 2295614712 and 2295614713 in `555T` at Q1, and 3361942801 and 3361942802 in `553T` at H3. All 30 comparisons give contradictions, proving the claim.

Use the [external inputs](../choice389/README.md#replay), [ordinary evaluators](../more198Z/README.md#replay) and [optional grouped evaluator](../pairedFast/README.md). Omit `--paired` to use Python integers for the grouped prices.

~~~sh
python3 -B orbits.py | diff -u orbits.txt -
python3 -B audit.py | diff -u audit.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" --paired | diff -u "$mode.txt" -
done
~~~
