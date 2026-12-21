# Sixty-seven moduli with at least five distinct prime factors in a shifted-prime cover

**Fahd Afwallah** · 21 December 2026 · Partial result on [Erdős–Graham #273](https://www.erdosproblems.com/273) · [Code and AI disclosure](README.md)

A shifted-prime cover here is a **finite** family of congruences covering all integers, with pairwise distinct moduli $m=p-1$, where $p\ge5$ is prime. It is still unknown whether one exists.

**Theorem.** In any such cover, let $J$ consist of the moduli with at least five distinct prime factors, of which at least three exceed 7. Then

1. $|J|\ge67$.
2. Some prime $q\ge17$ satisfies
$$
\sum_{\substack{m\in J\\P^+(m)=q}} q^{1-v_q(m)}>\max(1,q/40).
$$

Here $P^+$ denotes the largest prime factor. In particular, two or more members of $J$ share their largest prime factor. The counts concern prime **factors of the moduli**, with no bound assumed on their sizes or exponents.

This note builds on [the previous two restrictions, §§1–5](PROOF.md), including the references there to the distortion method, scalar comparison and parity coupling. Its main additional step is to average over pairs of available prime powers. This controls interactions of **two** earlier large primes in the same congruence, including in systems with arbitrarily many distinct primes overall.

## 1. Two tests

Use [§§1–3 of the previous note](PROOF.md#1-two-families-to-exclude) with the same core of period $Q=5040$, its union $U$, discount $B(U)$ and compressed survival fractions $u_b$. The multipliers $c_p$ are 1 through 7, 2 from 11 through 503, and 3 thereafter. Fill in the missing admissible 7-smooth classes through 10000 and normalize the entire family before estimating it. Neither operation changes $J$.

For clarity, the comparison uses independent $T_p$ with $\Pr(T_p\ge i)=c_p/p^i$ for positive $i$. At prime $q>7$, set $T=\prod_{p<q}p^{T_p}$. For a list of moduli ending at $q$ write

$$
Z_q=\sum_{d\mid T}\sum_{e\ge1:\ dq^e\text{ on list}}q^{-e},\qquad
g_c(z)=(cz-c+1)_+.
$$

The probability paid at this stage outside $U$ is at most $\mathbb E[u_{\gcd(T,Q)}g_{c_q}(Z_q)]$. The comparison applies to any fixed finite list before enlargements. We use two different lists.

* **Count.** Assume $|J|\le66$. Build the probability measure using only classes outside $J$, on a period containing the entire system. Charge the members of $J$ separately in §5.
* **Load.** Assume the second assertion fails for all $q$. Use **all** the classes in the measure and the comparison. After compression the members of $J$ contribute at most $r_q=\max(1/q,1/40)$ to $Z_q$. Their contribution vanishes unless $T$ has two distinct prime factors above 7. We use $r_q=0$ in the count test.

For the other terms enlarge the list to every admissible modulus outside the defining condition for $J$. Denote their sum by $Z$. Write $n=2^a3^b5^d7^f$ for the 7-smooth part of $T$, and $S=\sum_{11\le p<q}T_p$ over primes. Call each power $p^i$ with $11\le p<q$ and $1\le i\le T_p$ a tag. We may assume $a>0$, since all moduli are even.

## 2. Sampling a pair

For $v=1$ or a single tag let $w_v$ be the sum of $q^{-e}$ over even $h\mid n$ and $e\ge1$ for which $hvq^e+1$ is prime. For two distinct tags $i,j$ of **different** primes let $w_{ij}$ be the analogous sum with $v=ij$ and $h$ restricted to $h=2^t$ for $1\le t\le a$. For two tags of the same prime set $w_{ij}=0$. Then

$$
Z=w_1+\sum_i w_i+\sum_{i<j} w_{ij}.
$$

Indeed two earlier large primes together with $q$ and 2 already give four distinct factors. A further prime factor would put the modulus in $J$. Three earlier large primes always do so.

For now retain only $n\le10^9$ and tags at most $H=10^6$. Write $s$ for the retained count and $Z'$ for the retained sum. In the load test the shift is needed only for $s\ge2$ because the first power of every earlier prime is retained when $q\le503$. For $s=0,1$ evaluate directly. For $s\ge2$, sample an unordered pair $i,j$ uniformly among those present. Then

$$
Z'=\mathbb E_{i,j}\left[w_1+\frac s2(w_i+w_j)+\binom{s}{2}w_{ij}\right].
$$

Apply Jensen's inequality to $g_2$ with the shift $r_q$ added inside. This gives an upper bound requiring only the joint probabilities that the count is $s$ and that specified tags are present. For $151<q\le503$ we instead bound each $w_{ij}$ by $\lceil a/2\rceil/(q-1)$. For every fixed $e$ and two different primes, one parity of the exponent of 2 gives a multiple of 3 after adding 1. Such a number exceeds 3. Use Jensen with a single uniform tag, replacing the pair expression by

$$
w_1+s w_i+\binom{s}{2}\frac{\lceil a/2\rceil}{q-1}.
$$

### Integer calculation

[The C++ code](triples/pairs.cpp) enumerates 7-smooth even $n\le10^9$ with probability $8/(35n)$. It sums the weights in units of $1/R$, where $R=(q-1)q^{\lfloor\log_q H\rfloor}$. For each potential small divisor start with $1/(q-1)$ and subtract $q^{-e}$ only when $q^e\le H$ and the candidate prime is certified composite. The tests are a sieve through 50000001, divisibility by selected small primes beyond the sieve, and failure of Fermat's base-two test through $10^{12}$. Undecided candidates stay in the sum. In particular, when the modulus is at least $4\cdot10^{18}$ the code skips the test and keeps the term. Cumulative sums along the four prime-power directions give all even divisors, or just along powers of 2 for a pair.

For $11\le p<q$, put $l_p=\lfloor\log_p H\rfloor$. Convolve the laws of $\min(T_p,l_p)$ up to count 24. For specified tags discard values too small to contain them, without renormalizing. For two powers of the same prime take the larger required exponent. The masses at $0$, $0<i<l_p$ and $l_p$ are respectively
$$
1-2/p,\qquad 2(p-1)/p^{i+1},\qquad 2/p^{l_p}.
$$
Each convolution summand is rounded up to a multiple of $10^{-15}$. For $s\ge2$ divide the joint probability by $\binom{s}{2}$ or $s$ as appropriate, rounding up again. For each fixed tag choice the positive part is $[A+Bs+Cs(s-1)]_+/R$ with $B,C\ge0$. For $s\ge2$ the optional increment $2Rr_q$ in $A$ is rounded up to an integer. The code sums on the positive suffix using three integer moments of **the same rounded weights**. Thus a possibly negative $A$ does not reverse a rounding inequality.

Multiply by $8/(35n)$ and round each resulting $(q,n)$ payment upward to a multiple of $10^{-15}$. Group by $\gcd(n,Q)$, obtaining 48 upper bounds $W_b$ on the unweighted contributions. Their use in the final expression is safe since each multiplies $u_b\ge0$. No subtraction of these rounded weights from a different evaluation of the same payments is used.

## 3. Truncation costs through 503

Write $K=a(1+b)(1+d)(1+f)$, the number of even divisors of $n$. Then $\mathbb E K=35/16$, $\mathbb E a=1$. Put $h(t)=1+t+\binom{t}{2}$. We have $(q-1)Z\le Kh(S)$. The function $g_2$ is 2-Lipschitz and $g_2(z+r_q)\le2z$ for $z\ge0$. This last inequality also covers any shift when discarding a whole state.

[The verifier](triples/check.py) adds the following three errors at each prime, with no survival discount.

1. For $n>10^9$ add $2\mathbb E[K\,1_{n>10^9}]\mathbb E h(S)/(q-1)$. Compute the first expectation by subtraction from $35/16$.
2. Let $L=\sum_{11\le p<q}2/(p^{l_p}(p-1))$, the mean number of discarded tags. Add $2L(35/16+\mathbb E S)/(q-1)$. Each discarded tag costs at most $K/(q-1)$ by itself. Each discarded pair of different primes can be charged to a discarded tag and a partner of another prime. The two counts are independent and each pair costs at most $a/(q-1)$. The shift uses the retained first powers, so it needs no further correction.
3. If $s>24$ then $S\ge25$. Add $2(35/16)\mathbb E[3^S]\,326/(3^{25}(q-1))$, since $h(t)/3^t$ decreases for $t\ge25$.

For updating $S$ by $T_p$ the mean increases by $c_p/(p-1)$, the second binomial moment increases by $c_p/(p-1)^2+\mathbb E[S]c_p/(p-1)$ using the old mean, and $\mathbb E[z^S]$ multiplies by $1+c_p(z-1)/(p-z)$ for $1<z<p$. These follow from the tails of $T_p$. The three errors summed over the primes are below $0.000337752$, $0.000067663$ and $0.000000019$, respectively.

## 4. All primes above 503

[The tail calculation](triples/mod105.py) uses a common sieve for the small cofactors. For $n\le10^{14}$ let

$$
k(n)=\max_{r\in(\mathbb Z/105\mathbb Z)^\times}
\#\{h\mid n: 2\mid h,\ \gcd(1+rh,105)=1\},\qquad j(n)=k(2^a).
$$

For larger $n$ use $j(n)=\lceil a/2\rceil$ and $k(n)=(ab+j(n))(1+d)(1+f)$. These larger-range bounds hold everywhere by the parity test modulo 3 when $3\nmid h$, allowing all exponents of 2 otherwise. The factor multiplying $h$ in the modulus is a unit modulo 105 and the candidate prime exceeds 7. Hence
$$
(q-1)Z\le Y=k(n)(1+S)+j(n)\binom S2.
$$

For $503<q<10^5$, set $r=0$ in the count test and $r=1/40$ in the load test. Use
$$
\mathbb E[g_3(Y/(q-1)+r)]=
\frac{3\mathbb E Y}{q-1}
-\mathbb E\min\left(\frac{3Y}{q-1},2-3r\right).
$$

The rough formulas valid everywhere give means $245/144$ and $2/3$ for $k$ and $j$, respectively, before exact finite corrections. Indeed $\mathbb E\lceil a/2\rceil=2/3$ and $\mathbb E[ab]=1/2$. This gives the full corrected first moment by independence and the updates of §3. Only in the subtracted expectation restrict to $n\le10^{14}$, $S<60$. For each $s$ the program tabulates prefix sums of mass and first moment in increasing order of $Y$. It updates probabilities of $S$ by multiplying the generating function by
$$
\frac{p-c_p+(c_p-1)z}{p-z}.
$$
Equating coefficients after clearing $p-z$ gives a nonnegative recurrence. Round the probabilities down, the moments up and each resulting payment up in units of $10^{-24}$.

For $q\ge10^5$ let $v=1-3r/2$. By maximizing the ratio to $z^4$,

$$
g_3(z+r)=v g_3(z/v)\le 2z^4/v^3.
$$

We have $Y\le K(1+S)+a\binom S2$. The fourth moments of $K$ and $a$ are $415625/4$ and $75$, respectively, by summing the geometric laws. In detail the factor in $\mathbb E K^4$ for $p=2$ is 75 and for $p=3,5,7$ it is $p(p^3+11p^2+11p+1)/(p-1)^4$. Use $(x+y)^4\le8(x^4+y^4)$ for $x,y\ge0$, $(s+1)^4\le50\cdot2^s$ and $\binom s2^4\le5000\cdot2^s$. The latter two follow by checking through 12 and taking ratios afterwards.

Let $G$ bound $\mathbb E[2^S]$ after the primes below $10^5$. Over each block $[N,2N)$ with $N=10^5\cdot 2^i$, this moment increases by a factor at most
$$
\prod_{\substack{N\le t<2N\\t\text{ odd}}}\left(\frac{t}{t-2}\right)^2
=\left(\frac{2N-1}{N-1}\right)^2<5.
$$
Indeed $1+3/(p-2)\le(p/(p-2))^2$. With at most $N/2$ odd candidates and $q-1\ge N$, the geometric series has ratio $5/8$. The remaining cost is bounded by

$$
\frac{5}{1-5/8}\cdot
\frac{8(50\cdot415625/4+5000\cdot75)G}{v^3(10^5)^3}.
$$

## 5. Charging up to 66 exceptional moduli

This section applies only to the count test. Put $w(m)=m^{-1}\prod_{p\mid m}c_p$. For $g\mid Q$, write $F_g(U)$ for the maximum fraction outside $U$ in any residue class modulo $g$ on the period $Q$. Use the actual union before compression here.

The part outside $U$ of any class modulo $m$ has probability at most

$$
w(m) F_{\gcd(m,Q)}(U).
$$

Indeed the 7-smooth coordinates are uniform. Conditional on the specified small residue, the projection to period $Q$ is uniform in the indicated residue class by the Chinese remainder theorem. The subsequent prime-power constraints have conditional probabilities bounded by $c_p/p^{v_p(m)}$ for every preceding history. This argument uses the measure built from the other classes.

Take $\lambda=1/25000$. For any eligible $m>10^6$ in $J$, $w(m)\le\lambda$.

* For three large primes use $27/m$. For four with at most one above 503 use $24/m$. With four and at least two above 503 use $81/(2\cdot11\cdot13\cdot509\cdot521)$.
* For five or more, the five largest possible ratios $c_p/p$ for primes $p>7$ occur at $11,13,17,19,23$. Their product times $1/2$ is below $\lambda$. Further factors can only decrease the bound.

Thus a bound on the total extra payment is
$$
P(U)=66\lambda+
\sum_m\big(w(m)F_{\gcd(m,Q)}(U)-\lambda\big)_+,
$$
where the sum uses every eligible $m\le10^6$ meeting the defining conditions for $J$. Distinctness is essential. The program groups by $\gcd(m,Q)$ and rounds each group cost upwards. Since $P$ decreases under enlarging $U$, subtracting the prefix penalty from the lower bound in [the core search](core.py) is safe at every node.

## 6. Certificate and conclusion

Compute the discount
$$
B(U)+\sum_{b\mid Q} W_b(1-u_b)-P(U)
$$
by the minimization of [§5 of the previous note](PROOF.md#5-the-finite-minimization), taking $P=0$ in the load test. Equivalently, the finite payments in the final bound are $\sum_b W_b u_b$. The raw cost uses $1.066208$ for the primes through 7, recomputed by the verifier, plus $\sum W_b$, the three corrections and the tail. All final comparisons use integers and fractions.

| Test | Sum of 48 weights | Tail below | Raw cost below | Discount at least | Covered probability below |
|---|---:|---:|---:|---:|---:|
| Count | 0.087022195309708 | 0.001026 | 1.154661382 | 0.154662 | 0.999999382 |
| Load | 0.090055572379152 | 0.001150 | 1.157818165 | 0.159000 | 0.998818165 |

Both tests give a strict upper bound below one on the probability of a cover. This proves both assertions by contradiction. The argument leaves unrestricted systems with enough members of $J$ and sufficient load at a common prime unresolved.

Run both commands from the repository root with Python 3.10+ and a C++17 compiler supporting signed 128-bit integers and checked overflow. The calculations require no external data.

```sh
python3 -B -m triples.check
python3 -B -m triples.replay
```

The [main run](checks/triples.txt) regenerates both tables, including the tail. The [second check](triples/replay.py) shares the C++ tables but enumerates at fixed period 5040, factors the candidate moduli by a separate sieve and sorts the exceptional costs directly, padding with 66 copies of $\lambda$. It [verifies the two discount thresholds](checks/triples-replay.txt). It does not check the tail separately.
