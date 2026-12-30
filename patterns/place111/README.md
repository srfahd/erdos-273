# Six placements for orientation 111 on the half of 28

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, word and placements](../oneFull/README.md#conditional-theorem) for geometry `555T`, orientation `111`, with 150 in the progression $R_0$ of 30 and 210 in the progression $R_1$ of 42. Suppose the sets of witnessing quarters $A,B$ are respectively `02` and `0123`.

**The classes at 250 and 270 occur and are odd. The classes at 378, 330, 198 and 396 occur in $R_1$.** In particular 270 lies in either $R_0$ or $R_1$. Its region is determined by [the two ninth comparisons](../first270/README.md).

## Proof

Use [the placement of 126](../force126T/README.md) and [the agreement of 70 and 210 at 5](../allLeft/README.md) implied by $A$ missing a quarter. Apply [the two grid tests](../liftR1/README.md#two-tests-on-the-same-grid) as in [the comparison in orientation 101](../place02/README.md#proof). Keep the entirety of region 1 unchanged. In region 0 remove 150 on quarters 1 and 3 by local replacement. Count the other compulsory lengths with multiplicity on all fibres, even when a low digit is reassigned.

For each tested absence assign a nominal small address. Each step uses just the indicated previous conclusions.

1. For 250 and 270 separately test absence or even parity in the original coordinates, requiring odd transformed parity. Leave the other five labels unrestricted. If 270 were on the progression covered by 6, deleting it would preserve both witness sets and lead to the same contradiction.
2. Keep 250 on the large parity and 270 in either large region, at 0 or 4 modulo 6 in transformed coordinates. Test 378 and 330 separately for absence or location outside region 1, forbidding that label the address 4 modulo 6.
3. In addition keep 330 in region 1. Leave 378 free. Test 198 and 396 separately for absence or location outside region 1.

Normalize the third of 126 in region 1 to zero. Write $q$ for a binary eighth, $j$ for a ternary ninth, $z$ for the region and $s$ for the step number. Before the marks, the physical lengths are

```math
\begin{aligned}
1000a &=200+8[s\ge2]+200[z=0]+40[q\text{ odd}]+200[q\bmod4=1]\\[1pt]
&\qquad+200[z=0][q\text{ odd}]+40[z=0][q\text{ even}],\\[1pt]
7b&=[q\text{ even}]+z(1+[3\mid j]),\qquad 11c=1+z .
\end{aligned}
```

In orientation `111` the last two terms at 5 count 60 on the odd eighths and the shortened 150 on the even ones. Mark 70 at 7 throughout and 210 in region 1. Group them there whenever $2\gamma_7/7\le1$. In step three only, mark 330 at 11 in region 1. Apply the [same event estimates and compression](../place02/README.md#proof). No directional assumption on 280, 420 or 600 enters. All six positive margins contradict the proposed absences or placements.

## Verification

The [verifier](check.py) reads one gzip file per comparison. Of 797 regional tests, 242 use grouped prices. The minimum floor, in units of $10^{-15}$, is 3760594789 in [fast](fast.txt) and 3760594790 in [signed](signed.txt) arithmetic for `omit-330`. All mixed credit floors are zero.

The [audit](audit.txt) tests 188,832 projected residues, 244 rank profiles and 129 physical profiles. Direct prefix integration checks 1,551 grouped prices, one request at each observed binary depth. Use [the same inputs and evaluators](../place02/README.md#verification) and run in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
~~~
