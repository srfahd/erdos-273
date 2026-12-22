# At least 651 moduli above four million in any shifted-prime cover

**Fahd Afwallah** · 22 December 2026 · Partial result on [Erdős–Graham #273](https://erdosproblemaday.com/problem/273) · [Code and AI disclosure](README.md)

**Theorem.** Suppose finitely many residue classes cover the integers, with pairwise distinct moduli $m=p-1$ where $p\ge5$ is prime. At least **651** of the moduli exceed **4,000,000**.

In particular, ruling out all covers below a fixed size can be strengthened to a lower bound on the number of exceptions. The existence question remains open. This note uses the distortion and compression arguments in [the first note, §§1–5](PROOF.md) and extends [the pair calculation](TRIPLES.md) to terms of degree three. References to the earlier distortion, scalar comparison and parity methods are in the first note. Related finite searches include [the SAT certificates](https://github.com/Sanexxxx777/erdos-computational-bounds/tree/main/sat273) and [the work on the 59,999 cutoff](https://github.com/jounih/erdos-273-p59999). No priority claim is needed for the proof.

## 1. Why triples suffice

Suppose at most 650 moduli exceed $M=4000000$. As in the first note, add any missing 7-smooth classes with admissible modulus up to 10000 and normalize the whole system. Use its entire period. Build the measure of §2 of that note **only from moduli up to $M$**. For a prime $p$ take the following multiplier, including for primes absent from the construction.

| $p$ | $c_p$ |
|---|---:|
| through 7 | 1 |
| 11 | 5/3 |
| 13 | 19/10 |
| 17 | 7/4 |
| 19 | 16/9 |
| 23, 29, 31 | 21/10 |
| 37, 41 | 12/5 |
| 43, 47, 53 | 11/4 |
| at least 59 | 3 |

Write $U$ for the union of the 16 core classes of period $Q=5040$, $B(U)$ for the overlap lower bound and $u_b$ for the survival fractions after digit sorting, exactly as defined in the first note. By its §3, for each $q>7$ we can bound the charge outside $U$ by
$$
\mathbb E\left[u_{\gcd(T,Q)}(c_qZ-c_q+1)_+\right],
\qquad
Z=\sum_{d\mid T}\sum_{\substack{e\ge1,\ dq^e\le M\\ dq^e+1\ {\rm prime}}}q^{-e},
$$
where $T=\prod_{p<q}p^{T_p}$ and the independent nonnegative integer variables satisfy $\Pr(T_p\ge i)=c_p/p^i$ for $i\ge1$. We have enlarged the list by monotonicity. Only even $T$ matter.

The sieve in [rank.cpp](degree/rank.cpp) records the largest prime divisor at every integer through $50000001$. It checks the following two facts by looping over all even $4\le m\le M$ with $m+1$ prime.

* Each has at most four distinct prime factors above 7.
* For every $q>601$, the number with largest prime factor $q$ is at most $2q/3$. Thus $Z\le2/3$ and the charge is zero.

In the 106 remaining stages, truncate each $T_p$ at the largest exponent $i$ with $p^i\le M/q$ for $p=2$, and $p^i\le M/(2q)$ for odd $p$. These caps preserve every divisibility test and all digits used by $Q$. Let $n$ be the resulting 7-smooth part. Call every present power $p^i$, $11\le p<q$, $1\le i\le T_p$ after truncation, a tag. Their set is $A$, of size $s$.

For a set $J$ of at most three tags let $v_J$ be their product, including $v_\varnothing=1$. Put
$$
w_J=\sum_{\substack{h\mid n,\ 2\mid h,\ e\ge1\\ hv_Jq^e\le M,\ hv_Jq^e+1\ {\rm prime}}}q^{-e}.
$$
Set $w_J=0$ if two tags use the same prime. Then $Z=\sum_{J\subseteq A,\ |J|\le3}w_J$. Each divisor uses at most one power of a given prime and $q$ already accounts for one of the four possible large primes. This is the degree reduction.

## 2. A random subset evaluated without sampling

Up to $q=79$ use $k=3$. For $q>79$ use $k=2$ after adding the weight of each possible triple to its pair of tags with the two largest underlying primes. In that case the third tag need not be present for that weight to count. The resulting polynomial $\widehat Z$ dominates $Z$. Keep the notation $w_J$ for its coefficients. When $s<k$ evaluate it directly.

For $s\ge k$ let $R$ be a uniform $k$-element subset of $A$. Each $j$-element subset of $A$ occurs inside $R$ with probability $\binom{k}{j}/\binom{s}{j}$. Hence

$$
\widehat Z=\mathbb E_R\sum_{j=0}^k
\frac{\binom{s}{j}}{\binom{k}{j}}\sum_{\substack{J\subseteq R\\ |J|=j}} w_J.
$$

Jensen's inequality places the positive part **inside** this expectation for an upper bound. Only the joint probabilities $\Pr(|A|=s,R_0\subseteq A)$ for specified sets $R_0$ of size $k$ are needed, each divided by $\binom{s}{k}$. Lists of size less than $k$ use the same joint probabilities with $s=|R_0|$ and divisor 1. The computation sums over every such set, including sets with multiple powers of the same prime. It uses no random numbers.

For $s\ge23$ use instead the uniform upper bound
$$
c_q\sum_{e:\,q^e\le M}\left\lfloor \frac{M}{2q^e}\right\rfloor q^{-e}
$$
on the original charge before the survival factor, multiplied by the probability of this event.

### Reproducing the arithmetic

In the code, the small parts are indexed by their tuple of exponents. For $p\le7$ capped at $l$, the mass at $i<l$ is $(p-1)/p^{i+1}$ and the mass at $l$ is $1/p^l$. The case $T_2=0$ is omitted. For the other primes with positive cap $l$, use the masses $1-c_p/p$ at zero, $c_p(p-1)/p^{i+1}$ at $0<i<l$ and $c_p/p^l$ at $l$. A required tag sets a minimum exponent on its prime. Take the largest such requirement per prime and discard smaller values without renormalizing. Convolve the masses with count capped at 23. All probability products used in these steps round upwards in units of $10^{-17}$.

Write $c_q=x/y$ and $L$ for the largest power of $q$ up to $M$. Prefix sums in each of the four exponent directions give the integers $xLw_J$. The constant in the numerator of the positive part is $xLw_\varnothing-(x-y)L$ and the denominator is $yL$. For $k\le s<23$ round the joint probability divided by $\binom{s}{k}$ **up** once in the same units. The integer 6 clears every $\binom{k}{j}$. For a fixed subset the positive numerator occurs on a suffix of the counts since every nonconstant coefficient is nonnegative. The program uses suffix sums of the **same rounded weights** times $6\binom{s}{j}/\binom{k}{j}$ for each degree. This preserves the rounding direction even with a negative constant.

Round the conditional payment up, multiply by the rounded mass of $n$, and round up again, all at the same scale. The resulting weights $W_b$ are grouped by $b=\gcd(n,Q)$. Their final coefficients are $u_b\ge0$. Signed 128-bit intermediates, checked narrowing of the ceiling function and overflow trapping are used in the indicated builds.


## 3. Paying for the exceptions

For $m>M$ put
$$
w(m)=\frac{\prod_{p\mid m}c_p}{m},\quad
g=\gcd(m,Q),\qquad
F_g(U)=\frac{\max_j|\{x\bmod Q:x\notin U,\ x\equiv j\bmod g\}|}{Q/g}.
$$
Use the actual union $U$ here, **before compression**. Any class modulo $m$ has probability at most $w(m)F_g(U)$ outside the core. Indeed, the uniform coordinates through 7 give the factor $F_g$ times the reciprocal of the 7-smooth part by CRT. At each subsequent prime power $p^i$ required by $m$, the conditional probability of hitting the specified residue is at most $c_p/p^i$ for every past. Coordinates with no classes to distort can be left uniform. Thus the bound holds even when $m$ has primes or exponents absent from the construction of the measure.

For $m>50000000$, the function **outer** in [check.py](degree/check.py) gives $w(m)\le27/16666667<1/500000$. For at most five distinct primes above 7, enumerate their counts in the rows of the multiplier table. For each count vector use its exact numerator and the larger of 50000001 and twice the product of the smallest available primes in each row as a lower bound for $m$. For six or more, half the product of the six largest ratios $c_p/p$ above 7 suffices since the remaining ratios are below 1. Only the first six primes of the final row can affect either enumeration.

The sieve leaves 50734 admissible $M<m\le50000000$ with $w(m)>1/500000$. Round each such weight **up** to a multiple $\bar w(m)$ of $10^{-14}$. Within each group $g$ keep only the largest 650 or all if fewer. With $\lambda=1/400000$, charge
$$
P(U)=650\lambda+\sum_{m\ {\rm kept}}\big(\bar w(m)F_{\gcd(m,Q)}(U)-\lambda\big)_+ .
$$
For any choice of at most 650 exceptional moduli, the base amount covers their first $\lambda$ each. The omitted small weights cannot exceed $\lambda$. Within every group the same $F_g$ applies to all candidates, so the largest 650 suffice to dominate the excess for any choice. This also proves that the upper bound is nonincreasing under enlargement of $U$.

## 4. Final comparison

As in [the first note](PROOF.md), the sum of all 7-smooth admissible reciprocal moduli is at most 1.066208. The verifier recomputes this bound. A 7-smooth exception above $M$ can also be charged in the penalty, which only increases the upper estimate. An upper bound for the covered mass is therefore
$$
1.066208+\sum_b W_b
-\left(B(U)+\sum_b W_b(1-u_b)-P(U)\right).
$$

The [core search](core.py) gives a lower bound on the parenthesis. At a prefix of the 16 placements, use its current union extended to period $Q$ to evaluate the penalty. This gives an upper bound on the final penalty. The remaining terms use the prefix lower bounds and digit symmetries of §5 of the first note. For fixed $g$ and possible uncovered count, the penalty is computed by a suffix sum of the sorted weights above the threshold, rounding the group total upwards at the common scale of the search. An [alternative search](degree/replay.py) works at period 5040 throughout, using the same stage tables and summing the positive excesses directly.

The first two terms total $23157999450776261/20000000000000000=1.15789997253881305$. Both searches certify at least $157901/1000000$ for the parenthesis. Hence the mass of the proposed cover is at most **0.99999897253881305**, strictly below 1. This proves the theorem.

Run from the root with Python 3.10+ and a C++17 compiler supporting signed 128-bit arithmetic and overflow trapping.

```sh
python3 -B -m degree.check
python3 -B -m degree.replay
```

[Main output](checks/degree.txt) · [Second search](checks/degree-replay.txt)
