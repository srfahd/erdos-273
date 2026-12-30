# An excluded exterior residue for 180

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and placements for a proper first witness set](../proper111/README.md#conditional-theorem). We are in `0100100`, `555T`, orientation `111`, with 150 in the region of 30 and 210 in the region of 42.

**If 180 has an even residue it lies in transformed region 5.** In original coordinates its residue modulo 6 must be 4 when the residue of 72 is 6 or 30, and 0 otherwise.

## Proof

The [relabeling](../routes389/audit.py) takes the three even progressions modulo 6 to regions 3, 4 and 5. For each of the twelve pairs, [direct enumeration](mapping.py) on the grid modulo 144 gives the following identities, also recorded in [the transcript](mapping.txt). Region 4 comes from 2 modulo 6, which is covered by 4 and 12. Region 3 comes from 0 modulo 6 if the residue of 72 is 6 or 30 and from 4 modulo 6 otherwise. Region 5 comes from the remaining even progression. The map respects the projections of 180 and 270 because the two gcds with 144 divide 144 and the test checks constancy on each preimage. Region 4 is impossible by [privacy at 180](../absent180V/README.md#conditional-theorem).

Suppose 180 lies in region 3. Use [the seven domains and mixed restrictions](../half180V/README.md#excluding-one-half) with residue 3 modulo 6 at 180. Retain its full mixed price there. Use `S` for 270 in the region of 30 and `R` for 270 in the region of 42. The mixed prices prescribe only residue 0 or 4 modulo 6 respectively for 270.

Use [the physical counts and the support rule for 70 and 150](../half180V/README.md#physical-counts) in regions 0 and 1, with $I_{180}=I_{112}=0$. Put 126 on third 0 of region 1. In `S` put 270 on ninth 0 of region 0 and let 378 occupy ninth $v=0,1,2$ of region 1. In `R` put 270 on ninth $y=0,1$ of region 1 and take $v=0,1,2,y+3$. The permutations of thirds and of ninths within each third cover all possibilities. Take maxima for the high and pure terms and minima for the credit separately within each test. The sorted discount bands at 5 are unchanged by these choices.

For lengths 848 and 888 in thousandths use the smaller pure coefficient from the same calculation. At 1088 there are five available rows. Locally reassign them to all five digits, keep the capped discount for the mixed term, set the high and pure terms to zero and take credit $88/(1000-d)$ at cap $d/1000$. This uses no additional hypothesis on the digit of 270. All fourteen comparisons have positive lower bounds, excluding region 3.

## Verification

The [verifier](check.py) uses [integer weights](weights.gz) in 1,539 regional tests with multiplicity, including 379 grouped tests. At `013-3-S` the minimum floor is 2,746,848,439 in [fast](fast.txt) and [signed](signed.txt) arithmetic, in units of $10^{-15}$. The [audit](audit.py) checks 440,608 projected residues, 29,232 physical positions, rank profiles and the grouped and averaged prices. See [the audit transcript](audit.txt).

Follow [the input and build instructions](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
python3 -B mapping.py | diff -u mapping.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
~~~
