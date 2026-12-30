# An odd residue at 250 when 270 lies with 30

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and placements of the comparison at 280](../even280T/README.md#conditional-theorem). Thus the geometry is `555T`, orientation `111`, 150 is in the progression $R_0$ of 30, 210 is in the progression $R_1$ of 42 and the two witness sets are `023` and `0123` respectively.

**If 270 lies in $R_0$, the class at 250 occurs and has odd residue.**

## Proof

Use [the odd residue at 280](../even280T/README.md) and [the half restriction on 420](../half420T/README.md). Suppose 250 is absent or even, assigning a nominal even address if absent. In transformed coordinates this requires odd parity at 250 and even parity at 280. Require residue zero modulo 6 at 270.

Retain [the physical comparison at 280](../even280T/README.md#proof). Again $r$ specifies the quarter of 88 and $vh$ the region and half of 420. Take $r=0,1,3$ and $vh=00,10,11$. In `3-00` further distinguish the quarter $t$ of 280 and use transformed residue $2t$ modulo 8. The exchange of quarters 0 and 2 preserves 88 in quarter 3, so $t=0,1,3$ suffice. On these three comparisons add a mark at 7 for 280 wherever $q\bmod4=t$ in either region. Thus $7b+n\le6$ still holds, since 420 then lies in region 0.

Put 270 in ninth zero of region 0, renaming the ternary digits within this region. This preserves all specified addresses in region 1, including the third of 126. No other prescribed physical support in region 0 depends on those digits. Add $200[z=0][j=0]$ to $1000a$ before computing the marked bounds and sorting the physical profiles. As before, 150 contributes no length on quarter 1.

### A sufficient correction

On quarter 1 and ninth zero of region 0 the rows of 10, 30, 40, 60 and 270 have total length one at 5. The lift of 100 adds $1/25$. Counting with multiplicity remains valid after local replacement. For cap $\delta_5=D/1000$ the [singleton excess](../rows180/README.md#the-physical-lengths) alone therefore saves at least $40/(1000-D)$ per such fibre. This uses the [same correction as for two retained quarters](../close111/README.md#a-smaller-sufficient-correction), now without a contribution from 250.

For a test in region 0 with binary depth $\ell$ and address $u$, multiply this saving by the number of $0\le i<16$ with $i\equiv u\bmod 2^{\ell-1}$ and $i\equiv1\bmod4$, and divide by $6\cdot16\cdot9=864$. Use zero elsewhere. Average with the integer test weights and round down in units of $10^{-15}$. Adding just this correction to the base gives positive floors in all eleven cases.

## Verification

The [verifier](check.py) reads [integer weights](weights.gz) on 1,421 regional tests including 368 grouped tests. The smallest certified margin in units of $10^{-15}$ occurs at `3-00-0` and is 98829118 in both [fast](fast.txt) and [signed](signed.txt) arithmetic. The [audit](audit.txt) checks 346,192 projected residues, physical and rank profiles, mixed averages and grouped prices, and verifies that the elementary correction alone suffices at every comparison.

Use [the external inputs and compiled evaluators](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
~~~
