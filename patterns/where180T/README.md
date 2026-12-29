# Locating 180 on the seven T tuples

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with **88 absent or even**. Use orientation `1010Y`. On the transformed large parity write $x=2q$ with 28 at even $q$. Regions 0 and 1 are the progressions of 30 and 42 modulo 6 respectively.

* **180 has a private point on the large parity in all seven T tuples.**
* **In `330T`, `331T`, `335T`, `551T` and `553T` it lies in region 0.**
* In `333T` and `555T` this comparison leaves region 0 and the odd half of region 1.

There is no assumption on the addresses of 240, 400, 420, 432 or 576.

## Physical comparisons

Start with [the T domains and orientation restrictions](../allT/README.md). In particular 112 is in the half of 28. Use [the same positioning of 180](../pure576/whole180.md#comparisons) as in the two D tuples. On the seven T tuples [330](../pair330/README.md), [336](../all336/README.md), [378](../marks378/README.md) and [396](../all396/README.md) all lie in region 1, with 336 at even $q$. Apply all four restrictions together to the maxima of their weighted charges. Keep the octant of 336 free within the even half. Use the [support bound for unlisted labels](../tail355/README.md).

The [position codes](../third180/README.md#the-nine-positions) `100` and `101` put 180 in region 1 at even $q$, and `110` and `111` put it there at odd $q$. The last digit distinguishes the third of 126 from either other third. At 5 use the corresponding physical length of 180, and at 7 use the [physical length of 378](../pure576/companions.md#the-second-comparison) over all nine possible ninths, with 112 at $q=0\bmod8$. Keep the restriction on the mass outside the common digit $G$ of 70 and 210 from that comparison. The unmarked thirds are interchangeable since the ninth of 378 ranges freely and the position of any one removed row is unrestricted. In `300` use neither physical length nor placement in the large regions for 180. Give it the maximum charge over the two small regions. Absence is included by using this charge nominally. A redundant 180 could be deleted without changing the tuple, orientation or frame, so excluding `300` proves necessity and a private point.

Use [the three alternatives at 5](../pure576/odd180.md#a-split-at-5) wherever the table indicates a split. The digit of 100 [differs from $G$](../mark100/README.md). Branch `G270` shortens 70 on the ninth of 270. When 270 differs from $G$, take the H1 credit. Combine it with the H0 credit in `H0` or with the shorter event for 70 using one child at 150 in `G150`. Plain comparisons take none of these refinements.

## One row removed

The full widths with 81 rows apply in both large regions except for the following adjustments.

* In `331T` and `551T`, region 1 has 80 rows. For each binary band the [verifier](verify.py) expands the nine values over ternary ninths into 81 row values and drops one minimum. This maximizes every ordered value among the remaining 80, regardless of which row was removed. Use the maximum for nonaveraged terms, the mean of all 80 for averaged pure charges and the mean of the 53 smallest for the outer strip of high charges. For the mixed discount use the [80-row physical calculation](../third180/README.md#the-nine-positions).
* In `330T`, region 0 has 80 rows. Use [the shortened price](../fine70/short.md) with weight $8/53$ on the deeper kernel in `G270`, since at most 72 rows of 70 remain. On either overlap cell at least eight of the original nine rows of 270 remain. With cap $i/1000$ at 5, use the additional demand per unit of tested area $40\cdot8/(80(1000-i))$ times the covered fraction of the tested binary columns. This fraction is one in the even half for H0, and one half in the odd half or one in quarter 1 for H1. The `G150` mixture still has weight $1/4$ at caps $i\le448$.

## Verification

A means unrestricted parity and L and S stand for the large and small parities. The first letter fixes 112 in the half of 28. The last two refer to 352 and 448. The code pair `110` and `111` uses one vector per parity string and tuple, except for three extra vectors in `331T` for `G150` on ELS, ESL and ESS.

| Tuples | Codes | Parities | Method | Comparisons |
|---|---|---|---|---:|
| All seven | 100, 101 | EAA | Plain | 14 |
| 330T, 331T, 333T, 335T | 300 | EAA | Plain | 4 |
| 551T, 553T | 300 | ELA, ESA | Split | 12 |
| 555T | 300 | ELL, ELS, ESL, ESS | Split | 12 |
| 330T, 331T, 335T, 551T, 553T | 110, 111 | ELL, ELS, ESL, ESS | Split | 120 |

The [42 vectors](weights/) give [162 positive comparisons](replay.txt) with 15,092 regional tests including 5,673 double events. The minimum normalized lower bound, multiplied by $10^{15}$ and rounded down, is **534,347,100** in `331T-110-ESL-G270`.

Use [the external inputs](../choice389/README.md#replay) and run from this directory. The optional flags `--fast --paired` select the integer accelerators. Add `--cross` to recompute the virtual prices in Python.

~~~sh
python3 -Bu verify.py "$NOTE25" "$UPDATE"
~~~
