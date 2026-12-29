# The digit of 180 on the progression of 30

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with **88 absent or even**. In the original coordinates suppose that 40 and 100 differ from 28 modulo 4. **If 180 belongs to the progression of 30 modulo 6, it agrees with 28 modulo 4 and its digit modulo 5 is that of 40 or 100.**

The [orientation](../loc1110Y/README.md) is `1110Y`. The [half restriction](../odd180Y/README.md) gives the agreement with 28. The [private point of 180](../private60/more/README.md) rules out the digits of 10 and 30 by containment. The [five digits](../digit1110Y/README.md) leave those of 40 and 100 and the common digit $G$ of 60, 70 and 210. Suppose 180 uses $G$.

## The third and the ninth

Use region 0 for the progression of 30 and region 1 for that of 42. On the transformed large parity $x=2q$ the half of 28 uses even $q$ and the quarter of 40 uses $q\equiv1\pmod4$. Use the [comparison F](../digit1110Y/README.md) with its domains, parity strings, grouped event in region 1 and tail bound. Apply the [location of 336](../why336Y/README.md) to its charge, taking the larger total at transformed addresses 4 and 16 modulo 24. Use no physical length from 336. Leave 240 and 420 unrestricted.

Let $T$ be the third of 180 and $Y$ the ninth of 270 in region 0. Put $Y$ at zero among the nine ninths indexed by $y$. The address of 180 modulo 12 is zero. Its third is $y\equiv t\pmod3$. Take $t=0,1$, since interchanging 1 and 2 preserves $Y$ and the multisets of rows. The [physical calculation](../pairs550/mark.py) with `mark=-1` starts with just the ordinary excess. Its sum at 5 in thousandths in region 0 is

$$
448 + 240[q\text{ odd}]+200[q\equiv1\pmod4]+200[y=0]+200[q\text{ even},\ y\equiv t\pmod3].
$$

Include the last term both in high and pure bounds and in the sorted mixed discounts. It contributes no ordinary excess on even $q$ since the sum there is at most 848. As usual, of 81 rows keep $n=80$ in `330T` and 81 otherwise, discarding the largest entry for lower bounds on savings and the smallest for upper bounds on costs when necessary. In particular at least $n-72$ rows lie in $Y$.

## Overlap

By [the comparison at 270](../G270Y/README.md) it uses either the digit of 40 or that of 100. Use the ordinary credit of 88 on $Y$ in quarter 1 and compute **two totals** of additional credit. For a test in region 0 with weight $v$, cap $i/1000$ at 5 and binary support $B$, set

$$
w=\frac{(n-72)v}{24\cdot81\cdot(1000-i)}.
$$

* If 270 has the digit of 40, add $112w$ when $B$ contains quarter 1. On $Y$ this quarter has a repeated whole digit and nominal sum 1088, giving a total credit of 200.
* If 270 has the digit of 100, add $80w$ when $B$ contains quarter 3. On $Y$ this quarter has sum 888 and the whole digit at 270 covers the two disjoint children of 100 and 150. When $n=81$ and the test contains the entire odd half, replace this increment by $88w$ using the [whole-half overlap estimate](../t355/joint.md#recovering-the-overlap-at-5). This is a joint bound for the two quarters.

All credited cells retain at least 800 thousandths after subtraction as in the [truncated argument](../odd180Y/README.md#compatibility-with-the-price-bounds). Use the lesser of the two totals over the tests, since 270 makes a single digit choice. Subtract it once from the weighted charge.

## Restricting 70

On odd $q$ in region 0 the singleton measure avoids $G$ by 60. On even $q$ in $T$ it does so by 180. Omit 70 there in the mixed bounds, leaving at most 54 rows of the even half. Use the [two-support calculation](../G270Y/README.md#the-support-of-70) with 54 in place of 72. At each active compressed binary position, 70 now uses all 27 inner rows and 27 of the $n-27$ outer rows. The ordinary and depth-two ternary kernels therefore have weights $27/(n-27)$ and $(n-54)/(n-27)$ respectively. The rank-zero correction involves only labels prime to 5. This changes neither the true address of 70 nor any test in region 1.

## Reproduction

The [verifier](verify.py) uses six new files and 30 earlier vectors from the comparisons [at 270](../G270Y/) and [at 60](../digit1110Y/). It gives [72 positive bounds](replay.txt) with 6,760 regional tests, including 2,584 double events. Each line gives the tuple, string, third $t$, tests, double events and normalized margin multiplied by $10^{15}$ and rounded down. The minimum is **9,883,123,702**. This contradicts the nonpositive bound required of a cover.

Run here with [the two external inputs](../choice389/README.md#replay). Optional flags `--fast --paired` enable the accelerators. Use `--cross` with these flags to check the altered mixed prices in Python.

~~~sh
python3 -Bu verify.py "$NOTE25" "$UPDATE"
~~~

The [direct check](direct.py) inserts 70 in its compressed positions, including 27 of the outer rows at each active binary rank, without using the mixture for this calculation. It [compares 1,508 tests](direct.txt), comprising 383 distinct region 0 requests with 517 labels each. Rounding each endpoint up and then rounding the mixture up gives a price equal to the direct price or greater by one unit on the integer scale.

~~~sh
python3 -Bu direct.py "$NOTE25" "$UPDATE"
~~~
