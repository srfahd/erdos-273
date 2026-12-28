# Quantitative projections in the 35 geometries

**Fahd AfwAllah** · 28 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

Under the [hypotheses and notation of the partial omission](README.md#conditional-theorem) fix a common period divisible by all moduli in the finite cover and all powers used by the tests. Write $\xi=(x_2,x_3,x_5)$ for its complete coordinates at those primes and $x_7=y+7t$ with $0\le y<7$. Use normalized counting measure $\mu$ on the product.

For 70 use the intersection of its class with $R_0$ in the half modulo 4 of 28. For 420 use its actual class, wherever it lies. In either case the specified class is a single progression modulo 420. On forgetting the 7-coordinate its support $S$ is a class modulo 60.

**The table gives lower bounds in parts per million on the fraction of pairs $(\xi,t)$ with $\xi\in S$ that occur in a private point of the indicated label.** The first digit $y$ is fixed separately for each witness. Where 420 lies in a large region and has the common digit $G$ of 70 and 210 modulo 5, its bound holds for simultaneous witnesses of 420 and 70, and of 210 as well in $R_1$. This means a common pair $(\xi,t)$ with possibly different first digits $y$ and different remaining prime coordinates. This is a projection statement.

| Label | Region | Half relative to 28 | Lower bound in ppm |
|---|---|---|---:|
| 70 | $R_0$ | Same | 5,345 |
| 420 | $R_0$ | Same | 5,345 |
| 420 | $R_0$ | Other | 5,384 |
| 420 | $R_1$ | Same | 5,350 |
| 420 | $R_1$ | Other | 5,348 |
| 420 | Either small region | Either | 5,260 |

## Exceptional sets

Use the [same certificate](README.md#comparison) for the original placements, after expanding any references to test orders. Write $m$ for the final recorded lower bound in units of $10^{-15}$. Divide the test weights by their sum and call them $w_i$. In the [comparison with exceptions](../third420/README.md#a-comparison-with-exceptions), allow an exceptional cylinder $X$ on $(\xi,x_7)$. The uniform mass of its part in test $i$ multiplied by $\gamma_{5,i}\gamma_{7,i}$ bounds the extra charge. This uses the density cap on 5, the conditional marginal cap on rows at 7 and preservation of these marginals in later stages. Binary and ternary coordinates start with restricted uniform measure. Deleting any rows or columns of the grid can only remove exceptional points from the domain of a test.

For 70, delete it only in the tests of region 0 contained in the half of 28. All other tests still see the original family. The projection of its private points in this half and region contains every exception. Only the tests with this deletion contribute to the exceptional term.

For 420, move it onto the specified intersection of 70. This makes 70 dispensable on the tests omitting it. In those tests omit 70. Every other test pays for 70 as before. The projection of the original private points of 420 contains all exceptions in every test. Its new position is permitted since the charge of 420 is maximized over all positions. The defining placements, shared digit, high estimates and orders are unchanged. Neither construction applies a necessary condition for covers to a family with exceptions.

In either case take $X$ supported over $S$. Write $z$ for its region and $h$ for its binary half in the transformed coordinates. Put

```math
B=\max_{q\in\{h,h+2\}} \sum_{i:\, z_i=z,\ q\equiv u_i\bmod 2^{l_i-1}}
 w_i\gamma_{5,i}\gamma_{7,i},
\qquad m\,10^{-15}\le B\mu(X).
```

For 70 restrict the sum to the tests omitting it. The congruence in the sum is necessary for the point to belong to a test. In the small regions all tests have $l_i=1$ so neither half is favored. When $B=0$ the placement is impossible. Otherwise the fraction of pairs for the individual witness is $420\mu(X)$ for the stated projection, since $\mu(S)=1/60$ and the witness has a prescribed first digit at 7.

## Simultaneous witnesses

Suppose 420 has digit $G$ in a large region. On $S$ take the earlier labels to be 70 in region 0 and both 70 and 210 in region 1. Their number is $k$. Their first digits at 7 are distinct from each other and from that of 420. Agreement with the latter would contradict the private point of 420 by containment. Thus the original private points on $S$ are exactly the gaps there upon removing these $k+1$ labels.

Use the [row redistribution](../third420/README.md#redistributing-forbidden-rows) separately at each full $\xi\in S$. Write $\Gamma_\xi$ for the projection of those gaps onto rows at 7. Restore $k$ targets on disjoint row sets of length $1/7$ each, covering as much of $\Gamma_\xi$ as possible. Take $X$ to consist of the remaining rows over $S$.

* If $S$ is outside the specified half of 70 in $R_0$, the $k$ targets are the earlier labels themselves. The moved 420 is on the specified half over 70, disjoint from $S$ in the first three coordinates.
* If $S$ is the support of that specified half, $k=1$. Use the **moved 420** as the one restored target on $S$. On the tests omitting 70 no contribution from 70 is needed. On whole-region tests one may leave the original 70 in place. It is fully paid there, and any additional coverage it provides only reduces the exceptional set needed.

The row sets need not be residue classes. The [pair flow](../rederive339/README.md#pair-loss) uses only their individual deleted lengths once $\xi$ is fixed. Their dependence on all digits of $\xi$ does not change any activation set before conditioning on 5. All other labels keep their original cylinders except the stated move of 420. The common event on 5 in region 1 still has two individual targets of length $1/7$, and the pure, high and unlisted estimates retain exactly the same density caps.

For each of the $k+1$ original labels let $A_{j,\xi}$ be its set of higher digits $t$ occurring in a private point over $\xi$. By disjointness of the first digits and the union bound on the complements,

```math
\mu_t\left(\bigcap_j A_{j,\xi}\right)
\ge\left(\sum_j\mu_t(A_{j,\xi})-k\right)_+
=7\left(\mu_7(\Gamma_\xi)-k/7\right)_+.
```

The last expression is seven times the conditional length of $X$ on this fibre. Averaging over $S$ gives a fraction at least $420\mu(X)$, proving the simultaneous version.

The [calculation](density.py) minimizes $420m\cdot 10^{-15}/B$ over all 490 files with positive $B$, including the two [first grids](../half70/README.md). After the four replays run the following in this directory to reproduce the [rounded lower bounds](density.txt).

~~~sh
python3 -B density.py
~~~
