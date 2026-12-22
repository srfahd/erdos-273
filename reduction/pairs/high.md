# A scalar upper bound for at most two other primes above 7

We work with the conditional caps of [the scalar comparison](../../PROOF.md) and the multiplier schedule in [the reduction](../README.md). Write $c_p=1$ through 7, then $1.48,1.49,1.52,1.47,1.61,1.59,1.57,1.60$ at the eight primes from 11 to 37 and $20/13$ thereafter. A prime $q>97$ is charged only moduli $m$ such that

* $q$ is the largest prime divisor of $m$,
* $m+1$ is prime,
* at most two distinct primes in $(7,q)$ divide $m$.

All exponents are unrestricted. Distinct moduli are required. The bounds apply to every placement. At the stages being estimated we use neither the surviving mass nor any information about addresses. Earlier stages need only satisfy the conditional caps.

## Bound

The following are upper bounds for the sum of the scalar costs at all primes $q>Q$ with the moduli restricted as above, including the infinite remainder. In particular the cost above 997 is at most $3567112313045/10^{16}<0.000357$.

| $Q$ | Upper bound |
|---:|---:|
| 97 | 0.0079698070628088 |
| 113 | 0.0054374090704356 |
| 127 | 0.0051123825596515 |
| 149 | 0.0039643491887353 |
| 173 | 0.0030199527717246 |
| 199 | 0.0022455525714169 |
| 223 | 0.0020818465183782 |
| 250 | 0.0017072608927884 |
| 251 | 0.0016461963176743 |
| 397 | 0.0008424815081939 |
| 500 | 0.0006248761354206 |
| 700 | 0.0004516464700780 |
| 701 | 0.0004479762721685 |
| 997 | 0.0003567112313045 |
| 1500 | 0.0002493495746345 |
| 2000 | 0.0002047923497258 |
| 3000 | 0.0001393526106505 |
| 4000 | 0.0001030932637713 |
| 5000 | 0.0000543500533893 |
| 10000 | 0.0000062546042436 |
| 100000 | 0.0000001761888741 |
| 1000000 | 0.0000001577114338 |
| 4194304 | 0.0000001464729526 |

## An average over divisors

At stage $q$ let $T_p$ for primes $p<q$ be independent with
$\Pr(T_p\ge i)=c_p/p^i$ for integers $i\ge1$. Write
$$
X=\prod_{p\le7}p^{T_p},\qquad Y=\prod_{7<p<q}p^{T_p},
\qquad R=\Omega(Y)=\sum_{7<p<q}T_p.
$$
Write $\mathcal V$ for the integers supported on at most two primes in $(7,q)$, including 1, and
$$
B_w(x)=\#\{b\mid x:2\mid b,\ 1+bw\text{ is prime}\}.
$$
The scalar comparison bounds the cost by $\mathbb E\,g(Z)$ for
$$
g(z)=(20z-7)_+/13,\qquad
Z=\sum_{e\ge1} q^{-e}\sum_{\substack{v\in\mathcal V\\v\mid Y}}B_{vq^e}(X).
$$
Indeed $b$ must be even. Complements of any previously removed classes can be dropped, and the bound still applies if we had multiplied by weights between zero and one.

For $r\ge0$ put
$$
D_r=1+r+\binom{r}{2},\qquad
h_q(r,j)=\frac{g(D_rj/(q-1))}{D_r}
=\frac{20}{13(q-1)}
\left(j-\frac{7(q-1)}{20D_r}\right)_+.
$$
There are $R$ available single prime powers and at most $\binom{R}{2}$ products of powers of distinct primes. Pad the list with zeros to length $D_R$. Apply Jensen to a uniform index in this list and an independent exponent $e$ with probabilities $\theta_e=(q-1)q^{-e}$. Since $g(0)=0$,
$$
g(Z)\le \sum_{e\ge1}\theta_e
\sum_{\substack{v\in\mathcal V\\v\mid Y}} h_q(R,B_{vq^e}(X)).
$$

For fixed $v$ let $k=\Omega(v)$ and $a_v=\Pr(v\mid Y)=\prod_{p^i\parallel v}c_p/p^i$. Given $v\mid Y$, the residual valuation $T_p-i$ at each $p^i\parallel v$ has tail $p^{-j}$ at $j\ge1$. The other valuations retain their laws and all are still independent. Since $c_p\ge1$, the conditional law of $R$ is stochastically dominated by $k+R'$ for an independent copy $R'$ of $R$. Crucially, $h_q(r,j)$ is nondecreasing in $r$. We therefore have
$$
\mathbb E\,g(Z)\le
\sum_{e\ge1}\theta_e\sum_{v\in\mathcal V}a_v
\sum_{r\ge0}\Pr(R=r)\sum_{x\ {\rm even}}\Pr(X=x)\,
h_q(r+k,B_{vq^e}(x)). \tag{1}
$$
This avoids enumerating sets of arbitrarily many prime powers simultaneously. Every sum is nonnegative.

## Distributions and omitted terms

Keep $x\le H=10^{14}$ and $r+k<L=40$ in (1). For a 7-smooth $x$ the point mass is $8/(35x)$. Write $n(x)$ for the number of even divisors of $x$. Its expectation is $35/16$ by summing $1/b$ over all even 7-smooth $b$. Putting $C=\sum_{7<p<q} c_p/(p-1)$, we have $\sum_v a_v\le1+C+C^2/2$. Consequently the omitted $x$ cost at most
$$
\frac{20}{13(q-1)}
(1+C+C^2/2)
\left(\frac{35}{16}-\sum_{\substack{x\le H\\x\ {\rm even}}}\Pr(X=x)n(x)\right).
$$

Write $E_q=\mathbb E\,3^R=\prod_{7<p<q}(1+2c_p/(p-3))$. By summing over all possible prime powers and allowing unrestricted support,
$$
\sum_{v\in\mathcal V}3^ka_v
\le\prod_{7<p<q}\left(1+\frac{3c_p}{p-3}\right)
\le E_q^{3/2}\le8000.
$$
The middle inequality is Bernoulli's inequality and the program checks $E_q\le400$ throughout the finite range. Thus $1_{r+k\ge40}\le3^{r+k-40}$ and $h_q(r+k,B_w(x))\le20n(x)/(13(q-1))$ give an additional error of at most
$$
\frac{20\cdot35\cdot8000 E_q}{13\cdot16(q-1)3^{40}}.
$$
In particular this error is charged after replacing the conditional law by its upper comparison.

The distribution of $R$ starts at zero with probability 1. On adjoining $p$ with $c_p=a/b$, update its masses $P_j$ for $0\le j<L$ using
$$
H_{-1}=0,\quad H_j=P_j+H_{j-1}/p,\qquad
P'_j=\frac{(bp-a)pP_j+a(p-1)H_{j-1}}{bp^2}.
$$
This is convolution with the actual valuation law. The quantities $H_j$ use the old masses.

## A phase bound and a refinement for particular divisors

Group the $v$ by $k$ and by a mask $d$ recording which of $11,13,17$ divide $v$ with respective bit values $1,2,4$. The mask is at most 6. The array $A_{d,k}$ stores the sum of $a_v$ in this group. Start with $A_{0,0}=1$. Each new prime power $p^i$ adds $c_p/p^i$ at its own mask and index. In addition pair it with the previously accumulated single powers of earlier primes, multiplying weights, adding indices and taking the union of masks. Include the new powers in the single-power totals only after all such pairings.

Put $W=3\cdot5\cdot7\cdot11\cdot13\cdot17$. A permitted phase $u$ modulo $W$ satisfies $\gcd(u,105)=1$ and has mask $d$. For every $v$ in this group and every $e$, $vq^e$ has such a phase. For $w=vq^e$ we have $B_w(x)\le B^*_u(x)$, where $B^*_u$ counts even divisors $b\mid x$ with $\gcd(1+bu,W)=1$. Indeed $1+bw>17$. For a range $I$ of retained $x$ form
$$
F_{d,I}(t)=\max_u\sum_{x\in I}\Pr(X=x)(B^*_u(x)-t)_+.
$$
The phase is common across all $x$. The maximum is taken **after** the sum. The two ranges are all retained $x$, and only $10^9<x\le H$. For each $d,k$ the generic integrated cost for $I$ is bounded above by
$$
G_{d,k,I}=
\frac{20}{13(q-1)}
\sum_{r+k<L}P_r
F_{d,I}\left(\frac{7(q-1)}{20D_{r+k}}\right).
$$
The program enumerates residues modulo $15015$ with $\gcd(u,105)=1$ and handles residues modulo 17 in parallel. Initialize the indicator at each even smooth $b$ and perform prefix sums on the exponents of $2,3,5,7$ in that order. In each pass visit the numbers in increasing order and add the entry at $x/p$ if $2p\mid x$. This evaluates the divisor count exactly, since the list is closed under these predecessors. With all indicators equal to 1, the program checks $n(x)<3000$ for every retained $x$. For each phase it uses suffix sums on the count to obtain $F$ at integer arguments after taking the maximum. Convexity makes linear interpolation an upper bound between integers. Each such function vanishes at 3000 and beyond.

For $q\le4000$ refine the term $e=1$ for the following selected $v$. Always select 1. Select the single powers and pairs with $k\le5$ and each prime power at most 20000. For pairs also require that the smaller prime be at most 200 for $q>1000$, at most 71 for $q>2000$ and at most 29 for $q>3000$. For $x\le10^9$ count only $b$ passing the following necessary tests with $w=qv$.

* For each odd prime $p\le997$ with $p<2w+1$, require $1+bw\not\equiv0\bmod p$. For $q>1500$ stop at 499. A bit mask for $w\bmod p$ clears exactly the entries where $b$ is invertible and $w\equiv-b^{-1}\bmod p$.
* When $v\le10000$, with $m=1+bw$, also require $2^{m-1}\equiv1\bmod m$. Fermat's little theorem ensures every admissible entry passes this test. Any surviving composites only raise the estimate.

As above, use prefix sums on the four exponents to obtain the count $j$ for each $x$. A precomputed table at $j$ stores the upper bound $\sum_{r+k<L}P_r h_q(r+k,j)$. Average it with the point masses of $x$. Add $G_{d,k,I}$ for the range $x>10^9$ and multiply by the weight of the selected $v$. For unselected $v$ use $G$ on all retained $x$. Their weight is bounded by the upper $A_{d,k}$ minus a lower bound for the total weight of the selected terms. Combine this refined cost with weight $(q-1)/q$ and the generic cost on all $v$ with weight $1/q$ for $e\ge2$. For $q>4000$ use the generic bound throughout.

## Arithmetic and the infinite range

All masses and costs are bounded above in units of $10^{-16}$ using integer arithmetic, with downward rounding for the subtracted terms. The program uses signed 128-bit intermediates and is compiled with overflow trapping. The unsigned arithmetic in the Fermat check computes Montgomery residues with radix $P=2^{64}$. Six Newton iterations $a\gets a(2-ma)$ starting at 1 give $ma\equiv1\bmod P$ by doubling the number of correct bits each time. The encoded unit is $P\bmod m$. To square $y$ in this encoding use $(y^2+\ell m)/P$ with $\ell=-ay^2\bmod P$. This is an integer less than $2m$ for $0\le y<m<P$, so one subtraction suffices. Doubling by addition handles a 1 bit of the exponent. The program checks $m<2^{62}$, which also bounds the numerator by $2^{127}-1$.

Sieve all primes through $N=2^{22}$. For the remainder use $Z\le n(X)D_R/(q-1)$. Direct maximization gives $g(z)\le2z^3$ for $z\ge0$. Also $D_r^3\le17\cdot3^r$ by checking $r=0,\ldots,5$ and observing $D_{r+1}/D_r\le11/8$ for $r\ge5$. From the geometric laws,
$$
\mathbb E\,n(X)^3=
13\prod_{p=3,5,7}\left(1+\frac{7p^2-2p+1}{(p-1)^3}\right)<1000.
$$
Write $E$ for the final upper bound on the product defining $E_q$ through $N$. For $A=2^jN$, $j\ge0$, there are at most $A/10$ primes in $[A,2A)$, since each divides $\binom{2A}{A}\le4^A$ and $A\ge4^{10}$. Each multiplies the product by at most $1+4/A$, so a block contributes a factor at most $\exp(2/5)<3/2$ by $\log(1+t)>2t/(2+t)$ for $t>0$. Also $q-1\ge A$ at these primes. Summing by independence gives the upper bound
$$
\frac{2\cdot1000\cdot17 E}{10N^2}
\sum_{j\ge0}\frac{(3/2)^{j+1}}{4^j}
<
\frac{1000\cdot17 E}{2N^2}.
$$
This last term is included in every reported bound.

## Reproduction

Run these commands from this directory with a C++17 compiler supporting signed 128-bit integers and overflow trapping.

```sh
c++ -O3 -std=c++17 -ftrapv high.cpp -o /tmp/ep273-high
/tmp/ep273-high
```

Pass `997` as a command-line argument for a shorter check confined to $q>997$. The output gives integer upper numerators with denominator $10^{16}$. The final assertion checks the bound at 997.

For a separate arithmetic check, run `python3 -B high_toy.py`. This evaluates the stage $q=101$ with $H=720$ and the refined smooth cutoff 120. It uses exact integer convolutions, direct enumeration of the prime powers and pairs, and direct divisibility tests in place of exponent prefix sums. It compares with the same C++ code on that reduced instance. The check is supplemental. The full bounds come from the complete computation above.
