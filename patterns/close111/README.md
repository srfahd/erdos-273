# A witness of 150 on the half of 100

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and placements of the full-set theorem](../oneFull/README.md#conditional-theorem) with word `0100100`, geometry `555T`, orientation `101` or `111`, 150 in $R_0$ and 210 in $R_1$.

**The first witness set $A$ meets the half of 100.** On some fibre of $R_0$ the four classes at 10, 30, 100 and 150 all have private points. In `111` this also holds for 60 on that same fibre. Thus 100 and 150 differ modulo 25 and both avoid the rows of 10 and 30 modulo 5. In `111` both also avoid the row of 60.

This does not require the witness to be in the quarter of 40. Two different lifts modulo 25 can have the same digit modulo 5.

## Proof

The [first exclusion](../close02/README.md) handles `101`. For `111`, if $A$ avoids the half of 100, again the [six-quarter bound](../sixQuarters/README.md) gives $A=\lbrace 0,2\rbrace$ and $B=\lbrace 0,1,2,3\rbrace$. This orientation puts 60 on the half of 100.

Use [the placement of 126](../force126T/README.md) and [the agreement at 5](../allLeft/README.md) of 70 and 210. For this orientation [five parities and the two half restrictions](../mirror02/README.md), [the placement of 462 and 600](../mirror88/README.md), [six more placements](../place111/README.md) and [270 in region 0](../first270/README.md) give the same list of restrictions as for the first exclusion. In particular put 280 in quarter 0, keep 600 free on both large regions and use all three region and half pairs for 420 with all four quarters of 88.

Use the [physical comparisons](../close02/README.md#physical-comparisons) with the half of 60 set to 1. When 420 lies with 30 on the half of 28 and 88 is in quarter 3, distinguish the third of 198 in region 1. With 126 in third zero take $d=0$ if they agree and $d=1$ otherwise, renaming the two other thirds simultaneously in all finer addresses. The mixed calculation still allows all addresses in region 1 for 198. Keep $d=3$ in the other eleven cases. The three choices for the third of 378 still suffice.

### A smaller sufficient correction

All eleven tables together can be checked using just the base floors and one elementary correction in the last table. In region 0 at ninth zero and quarter 1, the five rows from 10, 30, 40, 60 and 270 have total length one at 5. The lifts at 100 and 250 add $1/25+1/125=48/1000$. This count uses multiplicities and remains valid after local replacement. The [singleton excess](../rows180/README.md#the-physical-lengths) alone therefore saves at least $48/(1000-D)$ per such fibre for cap $\delta_5=D/1000$. The individual discount at 5 before truncation already exceeds one by this amount. No intersection correction is needed for this conclusion.

For a regional test of binary depth $\ell$ and address $u$, count the numbers $0\le t<16$ with $t\equiv u\bmod 2^{\ell-1}$ and $t\equiv1\bmod4$. Multiply the saving by that count divided by $6\cdot16\cdot9=864$ in region 0 and use zero elsewhere. Average with the integer test weights and round down in units of $10^{-15}$. Adding just this correction to the base gives positive floors in all thirteen cases. Thus a witness exists on the half of 100. Apply the [simultaneous private point conclusion](../liftR1/README.md#private-columns-in-the-progression-of-30) on that fibre to obtain the asserted distinctions.

## Verification

The [last verifier](check.py) uses 1,471 regional tests. Its [audit](audit.txt) covers all nine ninths of 378, including the split on 198. The full bounds have minimum floor 3835205379 for `z11-3-99-3` in [fast](fast.txt) and [signed](signed.txt) arithmetic. The [case check](cases.py) separately verifies the reduced floors from the transcripts, including the smaller minimum 3036318171 for the last table. It reconstructs the labels after symmetry and counts [67 comparisons and 8,325 regional tests](cases.txt) per arithmetic mode across eleven tables. Earlier tables impose overlapping restrictions. Only the final twelve and thirteen comparisons are used as partitions after the corresponding reductions.

After preparing the [same inputs and libraries](../oneFull/README.md#running-the-22-tables-together), run from this directory.

~~~sh
python3 -B replay.py --parallel 4 --full "$NOTE25" "$UPDATE"
~~~

The [driver](replay.py) compares recalculated tables and audits with the stored files in separate processes. Omitting `--full` and the two paths skips reevaluation of the weighted inequalities. The arithmetic modes share the grouped evaluator. The [prefix check](prefix.py) splits each grouped request using its physical support. It also integrates all prefixes in Python for 53 requests, including all distinct grouped requests of binary depth one within each table. The [counts](prefix.txt) distinguish uses and distinct requests. A full replay checks 35 outputs. The numerical and high-stage estimates remain external hypotheses.
