# Locating 250 when 70 and 210 share the digit of 150

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and estimates used to place 270](../gap150W/README.md#conditional-theorem). Thus the word is `0100100`, the geometry `555T` and the orientation `101`. The class of 150 lies in the progression $R_0$ of 30 modulo 6 and 210 lies in the progression $R_1$ of 42. The three classes of 70, 150 and 210 agree modulo 5. There are no assumptions on the sets of witnessing quarters.

**Both 250 and 270 occur with odd residues and private points.**

## Proof

The [placement of 270](../gap150W/README.md) already gives the assertion for that label. Suppose 250 has even residue or is absent, using a nominal location on the small parity in the latter case. Apply the [six placements](../same150W/README.md) and [two more placements](../same150W/README.md#two-more-placements). Thus 112 and 240 are odd, 240 lies in a large region by privacy, and 198, 330, 336, 378, 396 and 462 occur in $R_1$.

Use [the same normalization](../gap150W/README.md#reduction) and the same tags $qihyej$ for the quarter of 88, eighth of 112, ninth of 378, third of 198, half of 396 and third of 396. Replace `000109` and `020109` by the three choices of $j=0,1,2$ each. These are all the positions of 396 in its prescribed half relative to 126 and 198. There are 30 comparisons. No position of 270 beyond membership in $R_0$ or $R_1$ is used.

Keep the [physical counts and compressed prices](../gap150W/README.md#calculation) with the following changes.

* In the large regions omit the eight thousandths at 5 from 250. Leave 270 unmarked. Thus $a=200+240[z=0]+40[t\text{ odd}]+200[t\bmod4=1]+200[z=0][t\text{ even}]$ in thousandths. When passing this new length to the shared [increment evaluator](../all296DV/check.py), offset its internal addition of eight as before.
* In the price maxima take the transformed residue of 250 odd and that of 270 equal to 0 or 4 modulo 6.

The cap at 5 in each test of $R_0$ still satisfies $d\le a$ on all its physical cells, as verified in the [short-event calculation](../same150W/check.py). Both large regions still have equal ternary discount bands. The unions, the 296 individual increments and the rectangle of 462 therefore apply without changes. All 30 cases have positive margins, excluding the assumption. Removal of a redundant class at 250 would preserve the hypotheses and contradict its necessity, proving privacy.

## Verification

The [verifier](check.py) uses [19 lists](weights.gz) and 3,806 regional tests per arithmetic mode. The least margin at `300111` equals 436,056,845 units of $10^{-15}$ in [fast](fast.txt) and [signed](signed.txt) arithmetic. The [audit](audit.py) checks [5,184 assignments, 944,160 address projections, 75,960 physical cells, 5,320 rates and 515,040 direction increments](audit.txt) with multiplicity. The [price review](review.py) checks [480,293 prices](review.txt) by the same rectangular strip method, finding 3,157 differences of one unit in the direction of a larger upper price. Use the external inputs and compiled evaluators of [the preceding calculation](../gap150W/README.md#verification).

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
