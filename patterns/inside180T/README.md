# The third of 180 cannot contain the ninth of 270 on the T grids

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with **88 absent or even**. In orientation **`1010Y`** on any of the [seven T grids](../allT/README.md#reduction-and-comparisons), **if 180 lies in the progression of 30 modulo 6 then 180 and 270 differ modulo 9**.

Write $T$ for the third selected by 180 in region 0, the progression of 30, and $Y$ for the ninth selected by 270 there. Agreement modulo 9 would give $Y\subset T$. In [the position codes](../third180/README.md#the-nine-positions) this means `000` for 180 in the half of 28 and `010` for the other half. Use $x=2q$ on the large parity with even $q$ in the half of 28. Take 112 at $q=0\bmod8$ and 40 at $q=1\bmod4$.

## Physical comparisons

Start with the [ordinary computation for these two codes](../pure576/inside180.md#computation-on-both-tuples) on the [T grids](../allT/README.md#reduction-and-comparisons). Take 330, 336, 378 and 396 in region 1 with [336 in the half of 28](../all336/README.md). Mark each of its four octants separately. Allow all addresses for 240, 400, 420 and 750. Keep the full prices of 432 and 576. In region 0 include the physical length $1/5$ of 180 on its half of $T$.

Region 0 has 81 rows except in `330T`, which keeps 80. For $n$ retained rows use the ordinary mixed and excess bounds over the $n$ smallest rows, and the high and pure bounds over the $n$ largest. With 80 rows the ninth $Y$ retains at least eight rows. In region 1 use [the widths with 378 and 100](../pure576/companions.md#the-second-comparison) and the extra length of 336. For `331T` and `551T` the [width calculation](../outside180T/verify.py) keeps 80 rows there. Given the nine sorted bands after binary sorting, each repeated nine times, remove one copy of the least band. Average the first 53 remaining entries for the outer high term and all 80 for the outer pure term. Test both positions of the ninth of 378 relative to the third of 126, since rows in each group are interchangeable.

Use units of $1/1000$ of the 5-axis for the next comparisons. The ordinary excess on $Y$ is 48 in the even half in `000` and 88 in quarter 1 in `010`. In the table, plain uses just this excess. The other methods apply only with **81 rows in region 0**.

| Grid | `000` | `010` |
|---|---|---|
| `330T`, `553T` | plain | plain |
| `331T`, `335T`, `551T` | plain | D1 |
| `333T` | T0, GTY1, GYY1 | D1 |
| `555T` | T0, Y1 | D1 |

Apply the [truncated overlap estimate](../t355/joint.md#recovering-the-overlap-at-5). For compulsory singleton sum $a$ and overlap $o$ (sum minus union), count up to $\min(o,(a-800)_+)$ units at each physical cell, including the ordinary excess. A saving of $u$ units contributes $u/(1000-i)$ per unit of cell area at cap $i/1000$. This deduction precedes compression. The mixed discount and the high and pure bounds keep the original nominal sums.

## Code 000

On $Y$ in the even half, 10, 30, 60, 180 and 270 occupy whole digits modulo 5. The finer labels 150 and 250 have total length 48. Method T0 uses the ordinary 48 and a further 80 per even octant summed across the nine ninths.

* If any whole digits repeat, the saving on $Y$ alone is at least 200 since $1048-800\ge200$. This suffices for T0.
* Otherwise, if 150 meets any of the digits of 10, 30, 60 or 180, each of the two ninths of $T$ outside $Y$ saves at least 40 in the even half. Its nominal sum is 848. Again T0 applies.
* In the remaining case 150 agrees with 270 modulo 5. On $Y$ in quarter 1 the two overlap by 40 and the nominal sum is 888. Method Y1 adds this 40 to the ordinary comparison.

For the last case in `333T` refine Y1 further. The [common digit](../more70/README.md#conditional-theorem) $G$ of 70 and 210 differs from the digits of 10, 30 and 60, by the private point of 70 in this region and half. Since the five whole digits are distinct, exactly one of 180 and 270 uses $G$.

* In GTY1, 180 has digit $G$. On tests confined to the even half, omit 70 throughout $T$.
* In GYY1, 270 has digit $G$. On every region 0 test, omit 70 throughout $Y$.

In each omission a whole singleton digit already covers 70. The Y1 saving remains valid even when it uses this same digit. The mass in the truncated overlap estimate can be supported on the complement of the forbidden union, where 70 then contributes zero. The [compression for a shortened 70](../fine70/README.md#when-270-has-digit-g) uses the original kernel and the kernel with 70 at ternary depth two. The latter gets weight $27/54$ for the first omission and $9/54$ for the second. The other tests use the full price.

## Code 010

Method D1 doubles the ordinary excess in the whole region and in the test on the odd half. On tests of individual quarters it keeps the ordinary excess.

Indeed, take quarter 1 on $Y$. The five whole digits now come from 10, 30, 40, 180 and 270. The finer labels 100, 150 and 250 have total length 88. If any whole digits repeat, the saving on this cell is at least 200, enough for twice 88. Otherwise the five digits fill the axis and the ordinary 88 is available there.

Now compare quarter 3 on $Y$ and quarter 1 on one fixed ninth of $T$ outside $Y$. Both cells still contain all three finer labels. Each has four whole digits, missing respectively the digit of 40 and the digit of 270. These two missing digits are different. Each finer label therefore meets a whole digit on at least one of the two cells, with its entire length counted as overlap. Even if the finer labels coincide, the sum of singleton lengths counts them separately. Both cells allow all 88 units under the truncation rule since each has nominal sum 888. This gives another 88 across cells of equal area, as required.

## Verification

The [independent partition check](partition.py) uses bit masks on the 125 residues modulo 125. Normalize the digits of 10, 30 and $G$ to 0, 1 and 2. In `000` it checks the T0 bound or the remaining digit conditions for 312,500 assignments of 60, 180, 270, 150 and 250. In `010` it checks 3,906,250 assignments of 40, 180, 270, 100, 150 and 250. The [minimum D1 saving](partition.txt) across the three cells is 22 units of $1/125$, or 176 in the units above.

The [verifier](verify.py) uses 68 weight vectors, one for each method and grid in the table with each of ELL, ELS, ESL and ESS at 112, 352 and 448. It recalculates each vector at all four possible octants of 336. The [272 comparisons](replay.txt) use 25,968 regional tests including 9,580 double events. The minimum normalized lower bound, multiplied by $10^{15}$ and rounded down, is **3,133,928,522**. All comparisons contradict the necessary nonpositive margin for a cover.

Use [the external inputs](../choice389/README.md#replay) and run from this directory. The optional flags `--fast --paired` enable the integer accelerators. Append `--cross` to these flags to check the virtual prices against the Python calculation.

~~~sh
python3 -B partition.py
python3 -Bu verify.py "$NOTE25" "$UPDATE"
~~~
