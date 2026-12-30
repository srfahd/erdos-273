# A common digit on three of the four quarters

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the three-quarter hypotheses](../all378/README.md#conditional-theorem). In particular the geometry is `555T`, orientation `101` or `111`, 150 is in the progression $R_0$ of 30 and 210 in the progression $R_1$ of 42. The sets $A,B$ of witnessing quarters have size three. Exclude the pair with both sets `012`, [already ruled out](../right420/README.md).

**If 420 lies in $R_0$ on the half of 28 and 88 lies in quarter 3, then 198 is in the same third of $R_1$ as 126.** A third specifies a residue modulo 18. No quarter is prescribed for 280.

## Addresses and witnesses

Apply [the placements of 250, 270, 280 and 420](../allPair/README.md), [those of 198, 330 and 396](../allThree/README.md), [the four further odd classes](../allOdd/README.md) and [the location of 270](../thirds270/README.md). Use also [378](../all378/README.md) and [126](../force126T/README.md) in $R_1$. Both [336 and 462 are in $R_1$](../allMore/README.md). In transformed coordinates use the following projected restrictions, in addition to the basic word, geometry and orientation.

| Labels | Restriction |
|---|---|
| 88 | 6 modulo 8 |
| 112, 250, 280 | even |
| 150, 270 | 0 modulo 6 |
| 240 | 0 or 4 modulo 6 |
| 420 | 0 modulo 12 |
| 42, 66, 126, 198, 210, 330, 336, 378, 396, 462 | 4 modulo 6 |

By [the four-quarter theorem for distinct digits](../allLeft/README.md), 70 and 210 must agree modulo 5. Their original digits occur together in region 1 where 210 is retained. Use [the shortened supports](../sixQuarters/README.md#five-retained-quarters) of 150 and 210 on $A$ and $B$, respectively. The local choices on the omitted quarter of region 1 may change the digit of 70. There is no condition on that digit there.

## A group with a changing support

Consider a test in region 1 intersecting the retained support $B$. Group 70 and 210 wherever the latter occurs if $2\gamma_7/7\le1$. Use ordinary prices elsewhere. The label 70 is compulsory throughout the test. Its digit can be suppressed first whether it carries one or two conditions at 7.

Here is why [the grouped mixed comparison](../group420/README.md#grouping-the-targets) permits the changing support. For the compression of the two small coordinates, regard 210 as one more optional condition with the prescribed size. Use $g=1$ without it and $g=2$ with it. For each fixed $g$ use the same increasing differences in the other labels as in that proof. At rank one of 5 let $C$ be the count of other ordinary targets, $`a_*`$ the individual singleton length in the current prefix, $`t=(\delta_5-a_*)_+/(4/25)`$ and $f$ the pair loss as a function of the interpolated number of targets. The increment from adding 210, divided by the rank width, is

```math
F(2,C,t)-F(1,C,t)
=(1-t)_+\big(f(C+2)-f(C+1)\big).
```

Indeed for $t\ge1$ suppression of the first digit removes the group from rank one in either case. For $0\le t\le1$ it removes the same fraction $t$ of the group interval. The increment is nonnegative and increases with $`a_*`$, $C$ and the other pair inputs by the [increasing differences of the pair loss](../rederive339/README.md#pair-loss). At positive ranks above one the increment divided by width is simply $f(C+2)-f(C+1)$ for the corresponding rank inputs. At rank zero it vanishes. This proves the required increasing differences with respect to the one extra condition. Thus the usual initial interval compression also applies when the test straddles the boundary of $B$.

After compression put 70 and 210 first, charging the cost of the available members to 70 and zero to 210. This is possible because the whole trace of 70 and the precise intersection length for 210 are prescribed. The other labels retain their relative order. All grouped tests in this calculation have binary depth at least two. A partial intersection occurs at depth two with 210 in exactly one of the two quarters. Use [binary depth three for 210](../sixQuarters/README.md#three-quarters-in-a-mixed-test) on this intersection and depth two on a full test. The term multiplied by the variable discount involves only labels prime to 5. There is no change in region 0.

## Physical bounds

Suppose the thirds of 198 and 126 in $R_1$ differ. Normalize 126 to third zero and 198 to third one in region 1. Put 378 in ninth $k$ of region 1, with representatives $0,1,2$ since within each third the ninths are interchangeable. Independently put 270 in ninth zero of region 0. For binary eighth $q$, ternary ninth $j$, middle orientation bit $h$ and region $z$ use

```math
\begin{aligned}
1000a &=208+200[z=0]+40[q\text{ odd}]+200[q\bmod4=1]\\[1pt]
&\quad+200[z=0][q\bmod2=h]+40[z=0][q\bmod4\in A]+200[z=0][j=0],\\[1pt]
7b&=[q\text{ even}]+z(1+[3\mid j]+[j=k]),\\[1pt]
11c&=1+z+[q\bmod4=3]+z[j\bmod3=1].
\end{aligned}
```

In `111` for $(A,B)$ equal to $(023,012)$ or $(023,013)$, using strings to denote sets, also fix the half $u$ and third $v$ of 396 in region 1. Take both halves and all three thirds, including the third of 198. Require this half in the mixed prices, leaving the maximum over thirds, and add $z[q\bmod2=u][j\bmod3=v]$ to $11c$ above. The three representatives for the ninth of 378 still suffice because the additional conditions do not distinguish ninths within any third.

Use as marks at 7 the label 70, the shortened 210 on its retained support in region 1, and 420 on even $q$ in region 0. Mark 330 at 11 in region 1. All lengths are counted with multiplicity. There are at most four individual columns and two marks at 7. On a physical fibre with the common pair grouped, apply [the enlarged event calculation](../six/events.md) with $g=2$ and no extra mark at 7. In particular with its notation one has

```math
J=w_1(B_2-B_0),\qquad D=w_1(B_2-B_0)
```

in the high and pure bounds and the mixed saving, respectively. All other fibres use [the ordinary joint bound](../joint378/README.md#joint-bound) with one or two marks at 7. This includes the case where the cap does not permit grouping. Take the mixed credit before compression, on the full physical list only. Include any [singleton excess](../powerMore/README.md#proof) there. Apply the same binary and ternary compression and take separate extrema over $k$ as in the joint bound.

Interchanging quarters 0 and 2 preserves the quarter of 88 and all other fixed supports. The fifteen pairs reduce to nine representatives in each orientation. In the last part of each tag the first three digits `310` give the quarter of 88, third of 198 and half of 420. The last two digits give $u,v$ for 396, or `88` when only the region is specified. The two splits each replace one comparison by six. All 28 margins are positive, contradicting coverage under the proposed placements.

## Verification

The [verifier](check.py) reads [integer weights](weights.gz) with the [shared order convention](../allThree/README.md#verification). It uses 3,223 regional tests. The smallest final floors in units of $10^{-15}$ are 419807451 in [fast](fast.txt) and 419807452 in [signed](signed.txt) arithmetic for `101-013-012-31088`. In both runs the [grouped calculation](price.py) separates the histogram by membership of the compressed 210 support, using the [paired kernel](../pairedFast/README.md) inside and the [ordinary kernel](../loss0100/FAST.md) outside. It adds the two integer numerators before rounding. The selected ordinary evaluator is used on ungrouped tests.

The [rank audit](audit.txt) checks 881,216 projected residues, 864 rank profiles and the extrema taken over all nine possible positions of 378. The [physical audit](physical.txt) checks 326 physical profiles. The [price audit](prefix.txt) covers all 469 grouped tests, 164 of which have a partial intersection. An independent split by intersection length checks 67,210 prices from 130 distinct requests. For one request of each of the four observed combinations of binary test depth and retained length, direct prefix integration using Python integers also checks all 2,068 prices.

Use the [inputs and ordinary evaluators](../sixQuarters/README.md#verification) and build the [paired kernel](../pairedFast/README.md#reproduction). In this directory run each command with assertions enabled in its own Python process.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B physical.py | diff -u physical.txt -
python3 -B prefix.py | diff -u prefix.txt -
~~~
