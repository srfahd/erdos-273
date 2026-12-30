# Excluding 270 in the progression of 42 using the position of 352

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and hypotheses of the regional theorem](../frontier64V/README.md#conditional-theorem). Thus we are in `0100100`, geometry `555T`, orientation `111`, with 150 in the progression $R_0$ of 30 and 210 in the progression $R_1$ of 42 modulo 6. The first witness set $A$ is proper.

**The class at 270 lies in $R_0$.** This excludes all [twelve representatives with 270 in the other region](../frontier64V/README.md#counting-and-symmetry).

## Proof

Suppose 270 is in $R_1$. By [the location of 88](../quarter88V/README.md), only `012-3` and `013-3` remain. Apply [the restrictions on 396 and 420](../meet180V/README.md), [the placement of 240](../late240V/README.md) and [the placement of 336](../high336V/README.md). In particular 180 and 420 are on the half of 28 in $R_0$. Use transformed residue 0 modulo 6 at 240 and 4 modulo 12 at 336. Neither 240 nor 336 contributes an extra physical term.

Use [the previous comparisons with 270 in region 1](../meet180V/README.md#the-comparisons) with suffix `eE00p`. The letter `E` retains all 48 representatives of the ninths of 270 and 378 and the distinct thirds of 198 and 396, with 396 on the half of 60. Use $e=0,2$ for the binary eighth of 112 and $p=0,2$ for the quarter of 280 when specified. The placeholders 8 and 9 respectively keep only the half restriction and omit the extra physical contribution of that label.

### The two possibilities for 352

Append a final character to the suffix in each of the [six comparisons](cases.txt).

* `X` means 352 is absent or lies outside quarter 3 of the large parity. In the mixed prices allow all transformed residues other than 6 modulo 8, using a nominal address on the small parity in case of absence. Use no physical contribution from 352.
* `3` means 352 is present in that quarter. Its four sixteenths are interchangeable by tree permutations. Exchange the two eighths inside the quarter if necessary, then exchange the two sixteenths inside the chosen eighth if necessary. Transport every finer position simultaneously. This puts 352 in sixteenth 3. It fixes both halves, all quarters and the prescribed eighth of 112, since 112 lies on the other half. All odd prime coordinates are unchanged. In the mixed prices require transformed residue 6 modulo 16. The finer placement at 6 modulo 32 is used in the physical count.

In both domains apply `8E009X` for the first possibility. For the second, interchange the two eighths in the quarter of 112 to put its eighth at 0 or 2. In `012-3`, [exchange quarters 0 and 2 simultaneously](../frontier64V/README.md#counting-and-symmetry) if necessary to put it at 0. Use `0E0093` in both domains for eighth 0. In `013-3` with eighth 2, use `2E0003` and `2E0023` for the two possible quarters of 280. The [half restriction](../proper111/README.md#conditional-theorem) makes these exhaustive.

### Physical calculation

Use [the same physical counts](../meet180V/README.md#physical-counts), with one addition. Since $352=32\cdot11$, for final character `3` add one compulsory singleton at 11 in **both** large regions on sixteenth $t=3$. In the preceding formulas the eighth index is $t\bmod8$. In region 1 the count at 11 before marking 330 is at most five, using the distinct thirds of 198 and 396. All conditions for [the adjustment for 462](../charge462V/README.md) continue to hold. The number of columns at 7 and all lengths at 5 are unchanged.

Use [the sixteen-position ranks](../six/README.md#compression-and-verification), as in [the earlier comparison with 352](../closePilotV/README.md#physical-calculation). For the inner binary ranks at least four, use the larger of the two remaining terms for the high and pure bounds. The two sixteenths inside each eighth have the same discount at 5. Integrate the mixed credit before any sorting.

All six margins are positive. Hence 270 cannot lie in $R_1$. By [the two possible regions of 270](../proper270T/README.md#conditional-theorem) it therefore lies in $R_0$.

## Verification

The [verifier](check.py) reads [integer weights](weights.gz) for 645 regional tests, including 131 grouped tests. The smallest lower bounds in units of $10^{-15}$ are 647,395,868 in [fast](fast.txt) and 647,395,869 in [signed](signed.txt) arithmetic, both in `013-3-2E0003`. The [audit](audit.py) checks transport, the physical counts and projected addresses, the correction for 462, the weighted test, the rank profiles and the mixed prefixes. See [the transcript](audit.txt). A [separate check](reviewCloseRanks.py) verifies the transport of 3,168 binary placements and recomputes 1,872 bounds at the deepest ranks using the maxima directly. See [the results](reviewCloseRanks.txt).

Follow [the input and build instructions](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
python3 -B reviewCloseRanks.py "$NOTE25" "$UPDATE" --signed | diff -u reviewCloseRanks.txt -
~~~
