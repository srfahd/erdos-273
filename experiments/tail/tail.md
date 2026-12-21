# Experimental tail estimates for unrestricted moduli

These are working notes, separate from the theorem in [TRIPLES.md](../../TRIPLES.md). The calculations have not undergone the adversarial review of the main result. Run from this directory.

## Unrestricted scalar tail beyond 4300

Assume the first four multipliers are 1 and every later multiplier is 20/13. The upper estimate below ignores survivors. Write $D_q=T_2\prod_{3\le p<q}(1+T_p)$ for the number of even divisors, and $g(z)=(20z-7)_+/13$.

For $q>4300$, write an even divisor as $d=bv$, where $b$ is supported on $2,3,5,7$ and $v$ is coprime to 210. For every $v$ and every exponent $e$ the residue $vq^e$ is a unit modulo 105. Only choices of $b$ satisfying $\gcd(1+bvq^e,105)=1$ are admissible. Let $B$ be the maximum, over the 48 units modulo 105, of the number of these choices of $b$ dividing the valuation profile. For every profile
$$
Z_q\le B\prod_{11\le p<q}(1+T_p)/(q-1)\le D_q/(q-1).
$$

For the first $J=500000$ primes the code uses the first bound. Keep $T_2,T_3,T_5,T_7$ up to $53,34,23,19$ respectively, and each higher valuation up to 20. The initial weights come from the joint probabilities $\prod_{p\le7}(1-1/p)p^{-T_p}$. A multidimensional prefix sum computes $B$ in each state. Round $\log_2 B$ and every subsequent $\log_2(1+T_p)$ up to a multiple of $1/32$, omitting zero products. Clip the running logarithm at 31. This gives an upper estimate whenever $D_q\le 2^{31}$. Bin probabilities round up in units of $2^{-72}$. At a prime $p>7$ multiply by the probabilities $1-20/(13p)$ or $20(p-1)/(13p^{t+1})$ for $t\ge1$, rounded up in units of $2^{-50}$. When the next individual weight is at most $2^{-50}$, the sum of all remaining weights is at most $2\cdot2^{-50}$ by geometric summation. Assign that mass the largest allowed shift. The program evaluates the rounded product by five upward square roots at scale $2^{20}$.

For the errors let $E_i$ bound $\mathbb E D_q^i$ through prime index $J$. Their initial upper bounds after 7 are 3 and 975 for $i=1,3$. The updating factors for $p>7$ are $1+20/(13(p-1))$ and $1+20(7p^2-2p+1)/(13(p-1)^3)$, rounded up at scale $2^{-38}$ for the running values. At $p\ge1000$ the latter factor is bounded by $1+11/p$. Since $g(z)\le(20/13)z$, discarded states contribute in total at most
$$20(E_3/2^{62}+10^{-11} E_1).$$
Indeed, the sum of $20/(13(q-1))$ over the relevant primes is less than 20 by comparison to the harmonic sum over $4300\le n\le8\cdot10^6$. Also $D_q1_{D_q>2^{31}}\le D_q^3/2^{62}$. For a valuation cap $k$ at prime $p$, its excess contribution relative to the first moment is at most $(k+2+1/(p-1))c_p/p^{k+1}$. This follows by summing the geometric distribution, using that the mean divisor factor is at least 1. Adding the first four terms and $J$ copies of the bound for $p=11,k=20$ gives less than $10^{-11}$.

For $j>J$ use $p_j-1\ge j\log j$ (Rosser and Schoenfeld, Theorem 3, at these indices). The third moment at $p_j$ is at most $E_3(\log(j-1)/\log(J-1))^{11}$ by integrating $11/(x\log x)$ starting at $J-1$. As $g(z)\le 2z^3$, sum the decreasing function $(\log x)^8/x^3$ from $J$ onwards. Substituting $x=(J-1)e^t$ and using $1+t/\log(J-1)\le e^{t/\log(J-1)}$ bounds the residual sum by
$$\frac{2 E_3}{(J-1)^2\cdot 13^2\cdot18}$$
using $\log(J-1)>13$.

Run in one directory with integer overflow trapping enabled.

```sh
uv run --python 3.13 --with numpy python base.py
clang++ -O3 -std=c++17 -ftrapv actual.cpp -o actual
./actual
```

The total is less than 0.034. The finite estimate is about 0.033232642, the correction about 0.000001125 and the analytic tail about 0.000675537.

## A limitation of pointwise wheel bounds

For odd primes $r\le10000$ let $R$ be their product, and replace the admissibility condition at $dq^e+1$ by $\gcd(1+a d q^e,R)=1$ with an arbitrary worst-case unit $a$ maximizing $Z_q$. A common phase for the whole sum is enough. An average over $a$ gives
$$
Z_{q,\max}\ge
\frac{\rho T_2}{q-1}
\prod_{3\le p\le97}\left(1+\frac{p-1}{p-2}T_p\right)
\prod_{97<p<q}(1+1_{T_p\ge1}),
\qquad \rho=\prod_{3\le r\le10000}\frac{r-2}{r-1}.
$$
At every $r$ the omitted probability is $1/(r-1)$ if $r\nmid d q$ and zero otherwise. The right side keeps only the enhancement from factors through 97. The same bound with the corresponding $\rho$ applies to wheels through 97, 997 and 4297.

Run `python3 barrier.py`. It keeps $4300<q\le65536$, rounds all logarithms of factors down in units $1/128$, drops states of cumulative logarithm at least 23, drops $T_2>64$ and valuations exceeding 40 at odd primes through 97. All mass updates, conversions to linear units, wheel products and payments round down. The loss of this relaxed estimate is greater than 0.001052 already for the wheel through 10000. It follows that discarding the phase information in this way cannot deliver a tail of 0.001. This lower bound does not apply to a sieve respecting the actual phase, to a survival-weighted estimate or to the true loss.
