# Four exclusions in 1110Y by locating 180 and 750

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with **88 absent or even**. In the original coordinates suppose that 40 and 100 differ from 28 modulo 4. Then **256 is even**. Among the [nine tuples](../thirds0103/status.md#counting-the-remaining-assignments) only **`330T`, `331T`, `333T`, `335T` and `555T`** remain. In particular **if 108 is in region 5, then 486 must be in region 5 as well**.

## Reductions

The [orientation theorem](../loc1110Y/README.md) leaves only `1110Y`. Use [comparison F](../digit1110Y/README.md#the-three-alternatives) on the four strings at 112, 352 and 448. On the transformed large parity $x=2q$ the half of 28 uses even $q$, 112 uses octant zero and 40 uses quarter 1. Denote by $C,D,G$ the digits modulo 5 of 40, 100 and 70 respectively. The [digit theorem](../digit1110Y/README.md) puts 60 on $G$, and 100 and 150 in distinct children of $D$. The [two alternatives for 270](../G270Y/README.md) are $C$ and $D$.

Apply the [parity comparisons](../parityY/README.md). Keep 280, 420, 490, 630, 750 and 1050 on the large parity and 432 and 576 on the small parity. Keep the restrictions of 198, 330, 378 and 396 to region 1. By [the location of 336](../why336Y/README.md), take its charge at a single transformed residue 4 or 16 modulo 24. When an even octant $j$ is specified at 336, use only the residue congruent to $2j$ modulo 8. Separate 750 where indicated, taking its transformed charge address modulo 6 to be 0 in region 0 and 4 in region 1. These reductions restrict separate maxima for the corresponding labels after summing prices over the tests. All unmentioned addresses retain their earlier choices.

The class at 180 has a private point and is on the large parity, so it avoids the progression of 6. The [half restriction in region 0](../odd180Y/README.md) and [the one in region 1](../even180Y/README.md) give the following three possibilities.

| Code | Binary and ternary support of 180 |
|---|---|
| `000` | Region 0, even $q$, in the third containing the ninth of 270 |
| `001` | Region 0, even $q$, in either of the other thirds |
| `110` | Region 1, odd $q$, in any third |

In the first two cases [180 uses the digit of 40 or 100](../G180Y/README.md). Its charge address modulo 12 is 0. In the last case the address is 10. Only the half of 60 is omitted from the support of 70 in region 0. No omission is made on the third of 180.

## Physical calculation

Use the [ordinary mixed discounts](../pairs550/README.md#key-1110y) with the length of 180 on its support. Add the length of 750 only when it is fixed in region 0. Write $e=1$ in this case and $e=0$ otherwise. This length is $1/125$ since $750=2\cdot3\cdot125$. In each large region let $I$ be the indicator of the indicated binary half and ternary third of 180, zero if 180 is in the other region. Write $a,b,c$ for the individual length sums at 5, 7 and 11 before overlap. Use $y=0,\ldots,8$ for ternary ninths.

In region 0 normalize the ninth of 270 to zero. Then

$$
\begin{aligned}
1000a&=448+8e+240[q\text{ odd}]+200[q\equiv1\bmod4]+200[y=0]+200I,\\
7b&=[q\text{ even}]+[q\equiv0\bmod8],\qquad 11c=1.
\end{aligned}
$$

The other two thirds in `001` are interchangeable because all remaining entries in this region depend on $y$ only through $[y=0]$. For high and pure bounds use [the count off the common digit](../case000/README.md#a-sharper-upper-bound-off-the-common-digit). In units of one whole digit exclude

$$
2+[q\equiv1\bmod4]+\frac{1+[q\text{ odd}]}5
$$

outside $G$, from 10, 30, 40, 150 and 100 where active. On the support of 180 use 3 instead, counting only 10, 30 and 180.

In region 1 take the third of 126 to be zero. Let $W$ be the ninth of 378 and $t$ the third of 198. Here $J$ indicates the marked octant of 336 and is identically zero if unmarked. Use

$$
\begin{aligned}
1000a&=208+40[q\text{ odd}]+200[q\equiv1\bmod4]+200I,\\
7b&=1+[q\text{ even}]+[q\equiv0\bmod8]+[y\equiv0\bmod3]+[y=W]+J,\\
11c&=2+[y\equiv t\bmod3].
\end{aligned}
$$

Off $G$ count 10, 40 and the child at 100 where active, giving $1+[q\equiv1\bmod4]+[q\text{ odd}]/5$ whole digits. The mixed discount depends on the third of 180 through the sorted list at 5 only. All three placements give the same list. For high and pure terms maximize over **all** $W,t$ and all thirds of 180 in `110`. For each placement use the [binary band averages and ternary order statistics](../why336Y/README.md#physical-lengths) before taking maxima. Both regions have 81 rows except for region 1 of `551T`, where one of 81 rows is missing. In the upper bounds discard one copy of the least value in each band there.

## Saving on the ninth of 270

In quarter 1 of region 0 on this ninth the nominal length in thousandths is $1088+8e$. The [mixed calculation](../pairs550/mark.py) with the quarter mark disabled takes the ordinary excess $88+8e$ there. There is no other ordinary excess. Use the same [truncated overlap argument](../odd180Y/README.md#compatibility-with-the-price-bounds) as for the digit of 180. No claim about the relative leaf of 750 is needed.

* When 270 has digit $C$, it repeats the digit of 40 in quarter 1. Increase the credit to 200 there. The additional credit is $112-8e$.
* When 270 has digit $D$, the two distinct children at 100 and 150 lie inside it in quarter 3. The nominal sum there is $888+8e$, allowing a credit of 80. For a test containing the entire odd half increase this to a **joint** additional credit of 88 per row of the ninth. Indeed, if the digit of 250 differs from $C$, it is also covered by a whole digit in quarter 3 on this ninth, adding 8 to the overlap there. If it equals $C$, use the corresponding 8 in quarter 1 on any other ninth, where 40 is present and the nominal sum is $888+8e$. These cells are disjoint from the ordinary excess in quarter 1. Every credited cell retains at least 800 thousandths after subtraction.

For a region 0 test of weight $v$, binary support $B$ and cap $i/1000$ at 5, multiply each additional credit by

$$
\frac{9v}{24\cdot81\cdot(1000-i)}.
$$

In the first alternative require $B$ to contain quarter 1. In the second require quarter 3 and use the joint improvement only for a half or whole test. Sum for each alternative separately over all tests, then take the lesser total. This uses a single digit of 270 for the entire comparison.

## Exhaustion and obstruction

Every tuple below uses ELL, ELS, ESL and ESS and all three codes. The two regions of 750 are separated only for the indicated codes in ESL. In the last column split further into all four even octants of 336 only for that code in ESL when 750 is in region 0.

| Tuple | Codes splitting 750 | Further split at 336 | Comparisons |
|---|---|---|---:|
| `551T` | `000`, `001` | `000` | 17 |
| `553T` | `000`, `001` | `000` | 17 |
| `333D` | `000`, `001`, `110` | `110` | 18 |
| `555D` | None | None | 12 |

All 64 margins are positive. Each contradicts the required nonpositive margin for a cover in the corresponding case. This excludes both D tuples and two T tuples. The [tuple table](../thirds0103/status.md#counting-the-remaining-assignments) gives the conclusions about 256 and 486.

For comparison, in `333T-ESL` split **each** code by both regions of 750 and all four even octants of 336. All 24 margins with the supplied vectors are negative. The closest to zero is in `110` with 750 in region 1 and octant zero at 336. These tests do not establish feasibility or exclude any other choice of weights. The [calculation on 125 points](transfer.md) strengthens these results using the same six vectors and excludes `000` in this string.

## Verification

The [verifier](verify.py) uses 61 files in 88 comparisons with 9,300 regional tests and 3,238 double events. On the [transcript](replay.txt) scale of $10^{15}$ rounded down, the least positive margin is **1,531,739,418** and the largest negative one is **−11,178,374,689**. The first columns give the tuple, string, code, region of 750 and octant of 336. A value of $-1$ leaves the corresponding split unused.

The [overlap audit](audit.py) normalizes 100 and 150 to two distinct children of digit 4 and enumerates every leaf of 250 and, when marked, 750. It checks the truncated credit by counting the union on 125 points for [31,500 assignments](audit.txt).

The [independent physical calculation](physical.py) reconstructs the mixed discounts and high and pure terms from the cells, including the two disjoint thirds in `001` and every third of 180 in `110`. The [transcript](physical.txt) checks 2,830 sets of parameters, including 412 with 80 rows.

Run here with [the two external inputs](../choice389/README.md#replay). Optional flags `--fast --paired` enable the accelerators. Add `--cross` to recompute the altered mixed prices in Python.

~~~sh
python3 -Bu verify.py "$NOTE25" "$UPDATE"
python3 -Bu audit.py
python3 -Bu physical.py
~~~
