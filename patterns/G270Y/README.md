# Two possible digits of 270 in 1110Y

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with **88 absent or even**. In the original coordinates suppose that 40 and 100 differ from 28 modulo 4. Then **270 has the digit of 40 or 100 modulo 5**.

By [the regional result](../loc1110Y/README.md), 270 has a private point and lies in the progression of 30 modulo 6, called region 0. Thus its digit differs from 10 and 30 by containment. The [five distinct digits](../digit1110Y/README.md#conditional-theorem) leave those of 40, 100 and $G$, the common digit of 60, 70 and 210. Suppose that 270 uses $G$.

Use [the comparison F](../digit1110Y/README.md) with its domains, parity strings, physical lengths, grouped event in region 1 and tail bound. Write $x=2q$ on the transformed large parity and $Y$ for the ninth of 270 in region 0. Let $n$ be the number of retained rows of this region, 80 in `330T` and 81 otherwise. There are at least $n-72$ rows on $Y$.

## Two savings on the same ninth

On $Y$ and odd $q$, 60 and 270 repeat a whole digit. In units of $1/1000$ on the 5-axis the compulsory sums at 5 in quarters 1 and 3 of $q$ are respectively 1088 and 888. In each quarter the overlap is at least 200. Take **total credits of 200 and 88**, leaving at least 800 in each cell. Thus [the truncated overlap argument](../t355/joint.md#recovering-the-overlap-at-5) applies with the old high and pure bounds and the old mixed discounts. In particular the surviving measure at a credited point avoids the compulsory classes and has mass at most $\gamma_5/5$, where $\gamma_5=(1-\delta_5)^{-1}$.

Start with the ordinary excess of 88 on $Y$ in quarter 1, omitting the stronger whole-region and half correction. For a test in region 0 with weight $v$, cap $i/1000$ at 5 and binary support $B$, add the following credit to the margin before normalization.

$$
\frac{v(n-72)\big(112[1\in B]+88[3\in B]\big)}
{24\cdot81\cdot(1000-i)}.
$$

Here $[s\in B]$ means that the entire quarter $s\bmod4$ is tested. A full quarter in region 0 has absolute mass $1/24$ before division into 81 rows.

## The support of 70

On odd $q$ in region 0, 60 covers the whole digit $G$. On even $q$ and $Y$, 270 does so. Therefore 70 is unnecessary on this union. It retains only the product of the even half and at most 72 rows. The overlap credit above does not restore mass on $G$.

On tests contained in the odd half omit 70. For all other region 0 tests use binary depth two at 70 in a whole test and depth one within the even half. Use the [two-support calculation](../g333/README.md#the-digit-of-180-in-000) with the [one-row convention](../fine70/short.md#the-even-half-of-60). After compression the 72 rows consist of 27 inner rows and 45 of the $n-27$ outer rows. On the outer strip every other compressed membership indicator is constant at each binary position, and the rank-zero correction omits 70. Thus use kernels of ternary depths zero and two at 70, with the same order and the indicated binary depth, and respective weights

$$
\frac{45}{n-27},\qquad \frac{n-72}{n-27}.
$$

The verifier rounds the weighted prices up. Neither region 1 nor its grouped price is changed.

## The octants of 336

By [the placement of 336](../why336Y/README.md) restrict its charge to a single residue $r\bmod24$ with $r\equiv4\bmod6$ and $r\equiv0\bmod4$. In `333T` with string ESL distinguish all four even octants $j$ in region 1. Then also require $r\equiv2j\bmod8$ and include the [additional length of 336](../why336Y/README.md#physical-lengths) there. No other comparison needs this length. As before 180, 240 and 420 are unrestricted.

## Reproduction

The [verifier](verify.py) reuses 30 weight files from [the digit calculation](../digit1110Y/README.md) and uses six new files. It recomputes every price and width. The [transcript](replay.txt) contains 39 comparisons with 3,803 regional tests, including 1,456 double events. Every margin is positive, contradicting the nonpositive bound required of a cover. This excludes the digit $G$.

Each line gives the tuple, string, octant at 336 ($-1$ when only the half is fixed), tests, double events and normalized margin multiplied by $10^{15}$ and rounded down. The minimum is **5,033,022,484**.

Run here with [the two external inputs](../choice389/README.md#replay). Optional flags `--fast --paired` enable the accelerators. Use `--cross` with these flags to check the altered mixed prices in Python.

~~~sh
python3 -Bu verify.py "$NOTE25" "$UPDATE"
~~~

The [direct check](direct.py) inserts 70 on precisely the 72 compressed rows of the even half. It checks all 517 prices on each of 265 distinct region 0 requests, covering 807 tests before reuse of the octant vector. The [transcript](direct.txt) verifies that the two-kernel bound exceeds the directly rounded price by zero or one unit of the integer price scale. Run here with the same external inputs.

~~~sh
python3 -Bu direct.py "$NOTE25" "$UPDATE"
~~~
