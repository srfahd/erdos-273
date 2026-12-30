# Four simultaneous placements with distinct digits at 5

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and estimates for the twelve pairs](../finish1100/README.md#conditional-theorem), word `0100100`, [geometry `555T`](../loss0100/README.md#geometry) and orientation `101` or `111`. Let $R_0,R_1$ be the original progressions modulo 6 of 30 and 42 respectively. Suppose 150 lies in $R_0$, 210 lies in $R_1$, and the residues of 70 and 210 differ modulo 5. These are the [distinct-digit hypotheses](../unionThree/README.md#conditional-theorem). No condition on the sizes of the two witness sets is needed.

**Both 112 and 336 agree with 28 modulo 4. Both 336 and 462 lie in $R_1$. The residue of 240 is odd.** Each of the four classes occurs and has a private point. In addition **600 is odd and has a private point** in all of `111` and in `101` when 270 lies in $R_1$.

Consequently 112 and 336 both differ from 28 modulo 7, and 336 and 462 both differ from 42 modulo 7. If 112 and 336 agree modulo 16, they differ modulo 7. Each equality ruled out here would give containment of the larger class in the smaller.

## Comparisons

Use [the placement of 330, 378 and 396](../unionThree/README.md) with its prerequisites. In [transformed coordinates](../routes389/README.md#proof) impose region 1 on 126, 198, 330, 378 and 396. Impose even parity on 250, 280 and 420. Normalize the third of 126 to zero. Use the same three possibilities for 270 as in [the proof for 198](../union198/README.md#proof).

| Letter | Region and ninth of 270 |
|---|---|
| L | Region 0, ninth zero |
| B | Region 1, ninth zero in the third of 126 |
| C | Region 1, ninth one outside that third |

For each target in turn test the failure of its stated conclusion, assigning a nominal small destination in case of absence. The table specifies the allowed transformed residues $r$ under this failure. All comparisons leave the other targets free except for two uses of 112 described below.

| Target | Failure condition | Scope |
|---|---|---|
| 112 | $r\not\equiv0\pmod4$ | All |
| 240 | $r$ odd | All |
| 336 | $r\not\equiv4\pmod{12}$ | All |
| 462 | $r\not\equiv4\pmod6$ | All |
| 600 | $r$ odd | All except `101L` |

A digit following the letter in [the case list](cases.txt) prescribes the quarter $q$ of 88, so $r_{88}\equiv2q\pmod8$. Use the three possibilities $q=0,1,3$ for the following comparisons and leave 88 free on the large parity in the others.

* In `101L` distinguish quarters for 112, 240 and 336.
* In `111L` distinguish quarters for 336.
* In all three cases of `111` distinguish quarters for 600.

The exchange of siblings 0 and 2 preserves every imposed address other than the quarter of 88. This includes the half of 60 even when that half contains both exchanged quarters. Transport all finer addresses with the exchange.

Prove the assertion on 112 first. In `101L3-336` and `111L3-600` it allows us to choose 112 on eighth 0. Indeed 88 is on quarter 3, 40 on quarter 1 and 112 on an even eighth. Permute the two even quarters and their respective pairs of sibling eighths as needed, fixing the odd eighths. This preserves all specified addresses and sends the chosen eighth to 0. Equivalently, on even eighths take the bitwise exclusive-or with the chosen eighth and retain every finer bit. The corresponding restriction is $r_{112}\equiv0\pmod{16}$ and the class is active in both large regions on that eighth.

## Physical counts and prices

Use the [individual lengths and prices for 198](../union198/README.md#proof) with the following explicit counts. Write $z$ for the region, $t$ for the binary sixteenth, $j$ for the ternary ninth, and $h$ for the middle orientation bit. Let $I$ indicate the prescribed position of 270, $J$ the prescribed quarter of 88 (zero if free), and $X$ the two comparisons with a specified eighth of 112.

```math
\begin{aligned}
1000a &=208+240[z=0]+40[t\text{ odd}]+200[t\equiv1\pmod4]+200[z=0][t\equiv h\pmod2]+200I,\\[1pt]
7b &=[t\text{ even}]+z(1+[3\mid j])+X[8\mid t],\\[1pt]
11c &=1+z+J .
\end{aligned}
```

The additional contribution of 112 raises the compulsory count at 7 to at most four, leaving room for the one marked column in both regions. Mark 70 alone in region 0 and use the [enlarged union across ninths](../union250/README.md#the-union-across-ninths) of 70 and 210 in region 1. Its two strip averages depend only on $a$, so the count of 112 does not alter them. In every comparison starting with `111L` retain the [overlap correction](../more198Z/README.md#the-overlap-correction) with $d=88$ exactly once, including the excess. Take no additional mixed credit.

Use the [weighted test in region 3](../fifth180V/weighted3.md) alongside the ordinary small-region tests. Its hypotheses only concern the geometry and the selection of columns for 96, 192 and 256. There is no placement assumption on 180. All positive comparisons contradict coverage under their respective failure conditions. Removing a redundant target would give the excluded case of absence with the same hypotheses, proving the private point assertions.

## Verification

The [verifier](check.py) uses 31 integer weight lists for 43 comparisons, reusing the B lists in C with recomputed prices. There are 5,033 regional tests. The smallest normalized floor in units of $10^{-15}$ occurs in `101L3-112` and equals 84612345 in [fast mode](fast.txt) and 84612348 in [signed mode](signed.txt). The [audit](audit.txt) checks 684 placements, 1,353,296 projected addresses and 134,226 physical cells with multiplicity. It also checks the two mixed strips, the overlap correction and the weighted profile.

Use [the external inputs](../choice389/README.md#replay) and [the ordinary evaluators](../more198Z/README.md#replay). In this directory with assertions enabled run

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
~~~
