# Locating 180 on five T tuples in 1111

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with **88 absent or even**. Suppose 40, 60 and 100 differ from 28 modulo 4 and 270 lies in the progression of 42 modulo 6. In any of `330T`, `331T`, `335T`, `551T` and `553T`, **180 lies in the progression of 30 modulo 6 and agrees with 28 modulo 4**. This leaves position `000` in the [partition relative to 270](../double1111/README.md#partition).

## Hypotheses and positions

The key is `1111`. In transformed coordinates use $x=2q$ on the large parity. By [the location of 112](../allT/README.md#conditional-theorem) its quarter and octant may be normalized to zero, with 28 in the even half of $q$ and 40 at $q=1\bmod4$. Both 60 and 100 are on odd $q$. By the [comparison at 198](../zero1111/README.md) and [the regional comparisons](../loc1111/README.md) use region 1 at 198, 330, 378 and 396. Keep [the same domains, double event and tail bound](../allT/README.md#reduction-and-comparisons), the full price of 70 in region 0 and the unrestricted addresses at 240 and 420.

The [private point result](../private60/more/README.md) requires 180. If it is on the small parity use code `300`. On the large parity `010` denotes region 0 on odd $q$. In region 1 use `1ht`, where $h$ is the parity of $q$ at 180 and $t$ is zero when the third of 180 contains the ninth of 270 and one otherwise. These six cases exhaust the alternatives to `000`. Use the [ordinary mixed discounts and excess calculation](../double1111/README.md#widths-for-the-two-ternary-marks). In particular `010` has sum $1088/1000$ in quarter 1 on the marked third. In `330T` use the ordinary lower bound after removing one row in region 0.

## Further physical lengths in region 1

Use the high and pure bounds of the same comparison unchanged in region 0. In region 1 let $y=0,\ldots,8$ index ninths with 126 on $y=0\bmod3$. Take **all** placements of the ninths $X,W$ of 270 and 378, and the third $t_{198}$ of 198. For `1ht` let $T$ range over the thirds with $[T\ne X\bmod3]=t$. The physical sums at 5, 7 and 11 are

```math
\begin{aligned}
1000a &=208+40[q\text{ odd}]+200[q\equiv1\bmod4]+200[y=X]\\
&\qquad+200[\text{180 in region 1},\ q\equiv h\bmod2,\ y\equiv T\bmod3],\\
7b&=1+[q\text{ even}]+[q\equiv0\bmod8]+[y\equiv0\bmod3]+[y=W],\\
11c&=2+[y\equiv t_{198}\bmod3].
\end{aligned}
```

Indeed $378=2\cdot27\cdot7$ and $198=2\cdot9\cdot11$. Their individual singleton lengths apply throughout the indicated rows regardless of repeated digits. These lengths enter only the [physical upper bounds](../digit210/README.md#the-physical-lengths). Use the [ordinary bound off the common digit](../full331/README.md#an-additional-discount-off-the-common-digit), excluding 10 throughout region 1 and 40 in quarter 1. No physical length from 396 is needed here.

Compute each high and pure coefficient before sorting. Sort the binary values within a ninth, take the indicated rank band and then sort the resulting values of the nine ninths. Each value occurs nine times. In `331T` and `551T`, with 80 rows remaining, drop one copy of the least value. The [outer band](../strong250/README.md#sorting-on-retained-rows) for high labels uses the smallest $n-27$ remaining values, and the pure average uses all $n$. Thus the corresponding sums use nine times the sum over the smallest six or all nine ninths, less the omitted value if $n=80$. The maximum survives. Maximize each coefficient separately over the placements. The verifier removes duplicate rows and matrices by storing their sorted index lists with multiplicity.

## The split at 336

Distinguish both parities at 352 and 448, using one letter L or S for a fixed large or small parity. Missing suffix letters allow either parity, including a nominal choice in case of absence. Only in `331T` with string ESL and code `110` or `111`, split 336 as follows.

* In `-2` take 336 outside the even half of region 1, including absence. Its weighted charge is maximized over $r\bmod24$ with $r\not\equiv4\bmod6$ or $r\not\equiv0\bmod4$.
* Otherwise take its octant $s=0,2,4,6$ separately. For its charge require $r\equiv4\bmod6$ and $r\equiv2s\bmod8$. As $336=16\cdot3\cdot7$, add $[q\equiv s\bmod8]$ to $7b$ throughout region 1, before the capped width calculation. This is the [octant argument](../pure576/first.md#the-octant-of-336) with the actual physical sums above.

These choices cover every address of 336. Other comparisons leave 336 unrestricted. The [verifier](verify.py) checks strict positivity in every branch, which contradicts the nonpositive bound required of a cover.

## Reproduction

The [transcript](replay.txt) covers 120 parity cells with 24 files, 46 comparisons and 4,570 regional tests including 1,491 double events. It checks 937 sets of ordinary widths and computes 755 adjusted sets. The least margin normalized by test weight, multiplied by $10^{15}$ and rounded down, is 333,651,036. A vector named `100` or `110` is reused for `101` or `111` respectively, recalculating prices and widths in each case.

Run here with [the external inputs](../choice389/README.md#replay). The optional flags `--fast --paired` enable the integer accelerators.

~~~sh
python3 -Bu verify.py "$NOTE25" "$UPDATE"
~~~
