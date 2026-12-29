# When the third of 180 misses the ninth of 270

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with **88 absent or even**. Use orientation `1010Y` in any of the [seven T tuples](../allT/README.md). Suppose 180 lies in region 0, the progression of 30 modulo 6, and differs from 270 modulo 9. Then

* **180 is in the half opposite 28 and agrees modulo 5 with 270, 70 and 210.**
* The digits of 10, 30, 40 and 70 modulo 5 are distinct. **100 and 150 occupy distinct children modulo 25 in the fifth digit.**

In particular [position `001`](../third180/README.md#the-nine-positions) is excluded. In `011` this comparison leaves only the common-digit branch `011-G`. The proof does not assume a location for 240 or 420.

## Tests at 5

Write $x=2q$ on the large parity with even $q$ at 28 and 60, $q=1\bmod4$ at 40, odd $q$ at 100 and $q=0\bmod8$ at 112. In region 0 write $T$ for the third of 180 and $Y$ for the ninth of 270. They are disjoint by hypothesis. Take $Y$ at ninth zero and $T$ at third one. Interchanging the two thirds missing $Y$ preserves every physical length and permits all positions of a deleted row. In region 1 the third of 126 is zero.

Let $G$ denote the [common digit of 70 and 210](../digit210/README.md). It differs from those of [10, 30, 40 and 60](../full331/README.md#an-additional-discount-off-the-common-digit) and [100](../mark100/README.md). We use the [two overlap cells](../fine70/README.md#two-tests-for-overlap) on $Y$ and the appropriate one on $T$.

| Symbol | Rows | Binary columns | Whole digits modulo 5 | Children modulo 25 |
|---|---|---|---|---|
| T0 | $T$ | even $q$ in `001` | 10, 30, 60, 180 | 150 |
| T1 | $T$ | $q=1\bmod4$ in `011` | 10, 30, 40, 180 | 100, 150 |
| Y0 | $Y$ | even $q$ | 10, 30, 60, 270 | 150 |
| Y1 | $Y$ | $q=1\bmod4$ | 10, 30, 40, 270 | 100, 150 |

The loss to overlap is the sum of lengths minus the length of the union. One occurrence of a symbol in a method requires a loss of at least $1/25$ in the indicated cell. Two occurrences require $2/25$. It suffices to count the listed labels, since adding restrictions can only increase the loss. The symbols GT, GY and GF assert that 180, 270 and 150 respectively have digit $G$.

In `001` use T0 when possible. Otherwise the five labels of that cell have five distinct digits. Thus either 180 or 150 has digit $G$. In the latter case Y1 must have overlap, since without overlap the two children would have the same digit, contrary to 100 differing from $G$. This gives the three methods `T0`, `GT` and `GFY1`.

In `011`, if T1 has no overlap, the four whole digits are distinct and the two children occupy the remaining digit, which differs from $G$. Hence 180 uses $G$ and 150 does not. If 270 differs from $G$, neither Y0 nor Y1 can avoid overlap, since none of its labels uses $G$. This gives the two methods `T1` and `Y1Y0` apart from the common-digit branch. We use them in `330T`, `331T`, `335T`, `551T` and `553T`.

## Refined split in 333T and 555T

To exclude every `011` placement outside the common-digit branch in these two tuples use four comparisons.

1. If 270 uses $G$ and 180 does not, T1 must have overlap. Use `T1GY`.
2. If 270 differs from $G$ and 150 uses $G$, both T1 and Y1 must have overlap by the digit of 100. Use `T1GFY1`.
3. Suppose neither 270 nor 150 uses $G$. Both Y0 and Y1 have overlap. If T1 has overlap as well, use `T1Y0Y1`.
4. Otherwise T1 has no overlap. Then 180 uses $G$, and 100 and 150 occupy two distinct children in the fifth digit. In Y1 the digit of 270 is one of 10, 30, 40 or the fifth digit. In the first three cases the loss is at least $1/5$. In the fourth case 270 covers **both children**, giving a loss of at least $2/25$. Use `GTY1Y1Y0`.

The [partition check](partition.py) verifies the cases independently on [100,000 assignments](partition.txt), normalizing 10, 30 and $G$ to 0, 1 and 2. In the common-digit branch itself a loss of at least $1/25$ in T1 would still be excluded, by `T1` in the five tuples or by `T1GY` in the other two. Thus the assertion about the children holds in all seven tuples.

## Combining the credits

Use the [physical sums and pricing rule](../pure576/first.md#credits-and-prices) before compression. In either even-half cell the nominal length at 5 including 250 is at least $848/1000$. In either quarter cell it is at least $888/1000$. After the required credit it remains at least $808/1000$ in every case, even with the double credit. The [truncated overlap estimate](../t355/joint.md#recovering-the-overlap-at-5) therefore applies. Different cells of a method are disjoint.

For a region 0 test use its set of octants $B$ and its $n$ retained rows. Each credit contributes extra demand per unit area equal to
```math
\frac{40}{1000-i}\,\frac{r}{n}\,\frac{k}{\lvert B\rvert},
```
where $i=1000\delta_5$, $k$ counts the octants of $B$ in the specified half or quarter and $r=n-54$ on $T$ or $n-72$ on $Y$. These are lower bounds on retained row counts. Apply the formula twice for the double credit.

For GF shorten 70 at caps $i\le448$ by the child of 150, using weight $1/4$ at the shorter endpoint. Both possible credit cells here are quarter cells with a single credit. The [truncation argument](../pure576/outside180.md#proof) gives mass at most $19\gamma_5/125$ on either cell. This is less than $4\gamma_5/25$. Elsewhere 150 excludes its child, so the shortened bound holds on the whole test.

For GT omit 70 on $T$ in tests contained in the half of 180. For GY omit it on $Y$ throughout every test. In the chosen methods any credit used with an omission is on the other set of rows. Use [the shortened support argument](../fine70/README.md#when-270-has-digit-g). The weight at ternary depth two for 70 is $(n-54)/(n-27)$ for a third or $(n-72)/(n-27)$ for a ninth. Indeed, the compressed event can use at most 54 or 72 rows, with all other mixed indicators constant on the outer $n-27$ rows at each compressed binary position. The rank-zero correction omits 70. In `330T` region 0 has 80 rows, so the two weights are $26/53$ and $8/53$. Elsewhere $n=81$.

## Physical marks and verification

Use [the T domains](../allT/README.md#reduction-and-comparisons) and the [support bound for unlisted labels](../tail355/README.md). In region 1 keep [330](../pair330/README.md), [336](../all336/README.md), [378](../marks378/README.md) and [396](../all396/README.md), with 336 in the half of 28. Use [the discounted widths with 378 and 100](../pure576/companions.md#the-second-comparison). In `331T` and `551T` region 1 has 80 rows. Repeat each sorted ninth value nine times and remove one minimum. This maximizes the remaining ordered values. Take the average of all 80 for averaged pure charges or the smallest 53 for averaged high charges. The ninth of 378 need only represent its two possible relations to the third of 126, since every other length here is independent of the ternary coordinate. Use [the ordinary physical mixed discount](../oct240/README.md#changes-to-the-comparison) on both grids.

As in [the octant comparison](../pure576/oct400.md#one-octant-across-both-large-regions), the verifier sometimes splits the even octant of 336. For each of its four values it adds the physical length $1/7$ at 7 there and restricts the low address accordingly. This is used for `333T-001-GFY1`, all `011` methods of `333T` and `555T`, and both `011` methods of `331T` when 352 has small parity.

In `333T-011-GTY1Y1Y0` with small parity at 352, also distinguish 750 in region 0 from placement elsewhere or absence. In the former case add $1/125$ in that region and split 400 into its eight possible large octants or the small parity including absence. Add $1/25$ in the chosen large octant throughout both large regions. The nominal sum stays at most $936/1000$. These lengths enter the mixed, high and pure bounds. Use the same address for the summed low charges as for the physical lengths. In all other cases leave both labels unrestricted.

In the [verifier](verify.py) E denotes the fixed placement of 112. The next two letters indicate large, small or unrestricted parity (L, S or A) at 352 and 448. For each method, the script checks that these choices and all locations of the three optional marks are covered exactly once. Each [vector](weights/) is evaluated separately at all assigned positions. The [172 positive comparisons](replay.txt) use 73 vectors and 17,347 regional tests including 5,829 double events. The minimum normalized lower bound, multiplied by $10^{15}$ and rounded down, is **835,712,978** in `335T-011-Y1Y0-ESA`.

Run in this directory with [the two external inputs](../choice389/README.md#replay). The optional flags `--fast --paired` enable the integer accelerators. Add `--cross` with these flags to compare each shortened kernel with the direct calculation in Python.

~~~sh
python3 -B partition.py
python3 -Bu verify.py "$NOTE25" "$UPDATE"
~~~
