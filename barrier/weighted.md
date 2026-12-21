## A limitation of the weighted estimate

Keep the first four prime coordinates uniform and write $g_c(z)=(1+c(z-1))_+$.
For $11\le q\le89$ define the weighted loss
$$
L_q=\mathbb E\,[u(\gcd(D_q,5040))\,g_{c_q}\Big(\sum_{a\mid D_q}\sum_{e\ge1,\ aq^e+1\ \mathrm{prime},\ aq^e\ge4} q^{-e}\Big)],
\qquad D_q=\prod_{p<q}p^{T_p},
\quad\Pr(T_p\ge j)=c_p p^{-j}\quad(j\ge1).
$$
All indices $p,q$ here are prime and the variables are independent. In core order take the residues
$$
(0,1,0,9,2,5,5,27,6,2,2,23,28,3,106,29).
$$
They respect the residue normalizations of the core search. For this placement let $u(b)$ be the fraction of surviving points in the shell $\gcd(x,5040)=b$ after digit compression, in the same fixed order as in `core.py`. The stage sum up to 7, less the core and extra overlap estimate for this placement, is strictly greater than 0.911 even counting only 7-smooth eligible moduli up to a million. Indeed, start with the actual covered fraction of the core, add each remaining eligible reciprocal, and subtract its minimum overlap with the core for the extra moduli up to 10000. File `shell.py` checks this inequality and prints the survival factors rounded down to multiples of $10^{-6}$.

For **every** choice $1\le c_p\le p$ with $c_p=1$ up to 7, the indicated sum of weighted losses exceeds 0.089. This is a lower bound on the estimator for this core placement. It does not bound the actual uncovered density.

The integer certificate in [weighted.cpp](weighted.cpp) works as follows.

1. Partition the box for the eight multipliers at 11 through 37. In the estimate for $L_q$ replace each earlier multiplier by the lower endpoint of its box, or 1 for primes after 37. This gives a lower bound by stochastic monotonicity of the independent valuations. Use this monotonicity **before** truncating. The survival factor is independent of every valuation whose multiplier is changed here. Retain even $d=D_q\le3\cdot10^{10}$, exponents $e=1,2$, and terms with $aq^e\le10^8$. Dropping terms gives a lower bound. Let $Z_d$ be $q^2$ times the resulting argument of $g$. The program computes $Z_d$ by a divisor sum with one prefix pass per prime.
2. With $l_p$ the substituted multipliers, $\Pr(D_q=d)$ equals
$$
\frac{1}{d}\prod_{p<q}(1-1/p)
\prod_{11\le p<q,\ p\le37}
\begin{cases}
l_p & p\mid d,\\
(p-l_p)/(p-1)& p\nmid d .
\end{cases}
$$
Group the values of $d$ by the bit mask of prime divisors from the last product. Round $1/d$ down to multiples of $10^{-12}$, multiply by the rounded shell factor and round down again at the same precision, then round the running product of the mask factors down to multiples of $10^{-7}$ at each step. These factors multiply nonnegative losses.
3. For each stage, minimize its rounded sum over the current interval for $c_q$, enlarged outwards to adjacent grid points $q^2/k$, $q\le k\le q^2$. The function is convex piecewise linear with breakpoints on this grid. At grid index $k$ only terms with $Z_d>q^2-k$ contribute. Their contributions, up to scale and the mask factors, have the form $A+B/k$ with $A=\sum_dw_d$, $B=\sum_dw_d(Z_d-q^2)$ over this active set, where $w_d$ is the rounded shell factor divided by $d$ as in step 2, in units of $10^{-12}$. The left derivative at index $k$ has the sign of the weighted sum of the $B$'s at index $k+1$, which includes the terms at equality. Binary search therefore finds a minimizing grid index. Divide out the mask scale and multiply by the remaining prime factors $(p-1)/p$, rounding down throughout.
4. Sum these stage minima. Discard a box when the sum exceeds 0.089. Otherwise split one coordinate into two closed intervals with a common endpoint. The coordinate choice affects speed only. The program fails explicitly if it cannot continue. The run visits 807635 nodes and returns a lower bound of $89000000461/10^{12}$. All operations use integer arithmetic. Compile with signed overflow traps and assertions enabled.

```sh
cd barrier
python3 shell.py > shell.h
clang++ -O3 -std=c++17 -ftrapv weighted.cpp -o weighted
./weighted
```

The combined expression thus exceeds one even before including primes above 89. Varying the distortion parameters alone cannot settle the unrestricted problem with this particular core, charging rule and compression order. A sharper inequality or different decomposition could evade the obstruction.
