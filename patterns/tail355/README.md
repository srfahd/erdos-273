# A support bound for the unlisted moduli

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with 88 absent or even. Use [the six destinations](../extend355/pairs.md) and [the orientation and parity codes](../trials355/README.md). **In `551D-1010Y-ESS`, 270 cannot have the common digit of 70 and 210 modulo 5.**

Indeed suppose it does. The [four comparisons](../fine70/cross/replay.txt) for this tuple already exclude the choices `01` and `11` of the two bits indicating whether 180 and 240, in that order, are in the region of 42. For `00` and `10` use the [same two weight vectors](../trials355/cross/) as before. The following change in the charge of the unlisted tail suffices.

## Support before the low primes

Start with the [ordinary price](../rederive339/README.md#the-unlisted-tail) on even 11-smooth moduli $m>10^6$ with $m+1$ prime. For $10^6<m\le10^{11}$ retain the same superset of candidates passing the base-two test. Group them by

```math
 a=\min(8,v_2(m)),\qquad b=\min(5,v_3(m)),\qquad g=\gcd(385,m).
```

The [calculation](prices.py) sums $1/m$ separately in each of 303 nonempty groups. Subtract these sums from the corresponding old reciprocal totals indexed by whether 3 divides $m$ and by $g$. Use the unchanged bound for the nonnegative remainder, including the entire infinite tail beyond $10^{11}$.

For a test with nonincreasing retained widths $w_i$ on the $256\times243$ grid, append zero widths if necessary. Write $x=256/2^a$ and $y=243/3^b$. A residue at $m$ has at most $y$ compatible rows, and in row $i$ there are at most $\min(w_i,x)$ compatible columns. Each compatible grid point contributes mass $1/\operatorname{lcm}(m,256\cdot243)=1/(mxy)$ by the Chinese remainder theorem. Thus the original mass inside the test is at most $F/m$ with

```math
 F=\frac{1}{xy}\sum_{i=1}^{y}\min(w_i,x).
```

This count applies to the actual retained rows, including any column or row trimming, in the coordinates used to assign the class. The later stages preserve marginals on the earlier coordinates. For the primes 5, 7 and 11 keep the same density factors as in the [quarter comparison](../quarter66/README.md), including the existing upper bound on the total singleton mass for $5\nmid m$.

Let $R_{p,g}$ be the sum of these density factors times the test multipliers at a position $p$ consisting of a region, depth and arm. For the group $(a,b,g)$ set $t=2^{\min(a,3)}3^{[b>0]}$. Enumerate one address $r$ modulo $t$, and **sum over every compatible position** the terms $F_pR_{p,g}$ before maximizing over $r$. In particular a class of binary depth one can contribute to both half tests and all four quarter tests. Their support factors reflect those shorter widths. Different moduli in a group may use different addresses since the same maximum is an upper bound for each of them.

This bound never exceeds the old one. To see this, complete the binary address uniformly to depth three, retaining the ternary digit when present. A compatible arm at depth $l$ is then selected with probability $2^{-\max(0,l-a)}$. Its support factor is at most this probability, since the width is at most $256/2^l$. The expected old charge dominates the new sum, so its maximum does too.

## Exact checks

The [replay](replay.txt) repeats all fourteen [signed comparisons](../trials355/G270/) with the digit of 270 fixed, then the four remaining comparisons with two bits. The columns are the old and new normalized margins multiplied by $10^{15}$ and rounded down. The two positive values for `551D` are 3,258,059,607 and 6,798,793,606. Together with the two earlier exclusions they prove the conditional assertion. Negative values refer solely to these particular tests and weights.

From this directory use the [two external inputs](../choice389/README.md#replay). The script also accepts `--fast --paired` for the integer accelerators.

~~~sh
python3 -Bu replay.py "$NOTE25" "$UPDATE"
~~~

The [second check](audit.py) reconstructs the list of 4,474 candidate moduli by successive prime powers, tests all 56 reduced addresses by the generalized Chinese remainder theorem and counts the upper bound by columns. It sums the changes for the individual candidates and compares the resulting rational numbers with the 303-group calculation on all [eighteen weight vectors](audit.txt).

~~~sh
python3 -Bu audit.py
~~~
