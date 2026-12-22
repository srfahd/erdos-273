# Six rows for every placement of the core

**Fahd Afwallah** · [Reproduction and AI disclosure](../README.md)

**Theorem.** A finite covering of the integers by distinct moduli $m=p-1$, with $p\ge5$ prime, contains a modulus with a prime divisor at least 71. Moreover there are a prime $q\ge71$ and an exponent $h\ge1$ for which at least $q$ moduli have largest prime factor $q$ and exact valuation $h$ there. One can choose $q$ of them such that their congruences reduced modulo $m/q$ have a common solution.

The second assertion follows from the private-point argument in [§5 of the previous note](../SMOOTH.md). We prove the first by excluding 67-smooth covers. The proof applies to every placement of the sixteen core classes. Larger prime factors remain open.

## 1. Distortion and the two comparisons

Suppose a 67-smooth cover exists. Add arbitrary classes for each missing admissible 7-smooth modulus up to 10000. Use the normalization, core of period $Q=5040$ and comparison of [the first note](../PROOF.md). Write $U$ for the union of the sixteen core classes. As in [the split calculation](../SMOOTH.md), use uniform measure through 7 and reveal the first digit of $q$ separately for each prime $11\le q\le67$. Use the following multipliers for the first digit and the rest.

| $q$ | 11 | 13 | 17 | 19 | 23 | 29 | 31 | 37 | 41 | 43 | 47 | 53 | 59 | 61 | 67 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| $100a_q$ |157|162|170|174|191|193|194|212|214|234|244|268|251|260|268|
| $100b_q$ |158|164|157|152|166|193|194|228|246|257|260|265|200|203|240|

For the scalar comparison, put $T=\prod_{p<q}p^{T_p}$ with independent exponents having tails $a_p/p$ at 1 and $a_pb_p/p^j$ at $j\ge2$, where $a_p=b_p=1$ through 7. Let $g_c(x)=(1-c+cx)_+$. Use the enlarged list of [§2 of the split calculation](../SMOOTH.md). All even cofactors $f$ supported on earlier primes are allowed for $fq^e$ unless $f\le N=4\cdot10^{11}$, $q^e\le10^8$, $fq^e\le10^{16}$ and the compositeness test proves $fq^e+1$ composite. Define
$$
 X(t)=\sum_{f\mid t,\,fq\ \mathrm{allowed}}1/q,\qquad
 Y(t)=\sum_{e\ge2,\,f\mid t,\,fq^e\ \mathrm{allowed}}q^{1-e}.
$$
The scalar upper bound for the stage is the expectation of
$$
 u_{\gcd(T,Q)}\big(g_{a_q}(X(T))+(a_q/q)g_{b_q}(Y(T))\big),
$$
where $u_j$ is the compressed surviving fraction of shell $\gcd(x,Q)=j$ outside $U$.

We keep the same measure throughout. Our second comparison changes only how the first term for $11\le q\le29$ is bounded. It holds aside the residue $r$ modulo 6 as in [the row method](../reduction/rows/README.md). Within each row, compress the surviving indicator in the order
$$
 (2,2),(2,4),(2,8),(3,3),(5,1),(7,1)
$$
of prime and place value. Now $T$ counts zero runs in the digits outside the row. Its probability law is unchanged. For $g\mid840$ let $v_{g,r}$ be the number of compressed survivors in row $r$ at index
$$
 \gcd(\lfloor x/2\rfloor,8)\gcd(\lfloor x/3\rfloor,3)\gcd(x,35)=g
$$
divided by the total number of residues at this index across all rows. The six row sizes at each index are equal. Hence $0\le v_{g,r}\le1/6$ and these prices incorporate the uniform probability of the row.

## 2. A fixed choice of payments

For state $t$ define $A(t)$ to be the sum of $1/q$ over active allowed cofactors $2i$ with $3\nmid i$ and $i\mid t$, and $B(t)$ the analogous sum for $6i$ with $i\mid t$. Type A selects one parity, type B one row. The same modulus must select the same address for every state. After digit comparison the first-digit loss in a row is bounded by the hinge of the sum of the active terms selecting that row.

Write $L=g_{a_q}(A+B)$ and $L_A=g_{a_q}(A)$. Give the type B terms payments totaling $L-L_A$ and the type A terms payments totaling $L_A$, using capacity $a_q/q$ per term. This is feasible because $0\le L-L_A\le a_q B$ and $0\le L_A\le a_q A$. Take terms of each type in increasing order of $i$ and use as much capacity as possible until the amount is reached. The rule is identical for all placements. Removing terms of total weight $z$ leaves payments of at least $\max(0,L-a_q z)$, which dominate the hinge in any row that excludes those terms.

For $6t\le N$ group each actual label $(q,d,i)$, $d=2,6$, with $i\le50$ over all states. For larger $i$ pool by $(q,d,g)$ at $g=\gcd(t,840)$. For any resulting label $\ell$, let $h_{\ell,g}$ sum the payments times $\Pr(T=t)$ at that index. A bound for these states over all six stages is
$$
 P(U)=\sum_\ell\max_{b\bmod d_\ell}
 \sum_{g\mid840} h_{\ell,g}\sum_{r\equiv b\bmod d_\ell}v_{g,r}.
$$
The pooled terms are safe since at each fixed $g$ their prices by address coincide. The computation maximizes separately for each label and allows maxima at different indices for an untracked cofactor. This is an upper bound even when some eligible moduli are absent.

## 3. Reusing the infinite scalar estimate

At every state the same payments, with prices relaxed to $1/6$, cost at most
$$
 (L-L_A)/6+L_A/2=(L+2L_A)/6.
$$
This has precisely the scalar mean before the survivor discount,
$$
 \mathbb E[(L+2L_A)/6]=\mathbb E[g_{a_q}(X(T))].
$$
Indeed $X(6t)=A(t)+B(t)$. The states divisible by 6 have probabilities $\Pr(T=6t)=\Pr(T=t)/6$. If $u$ is coprime to 3 then $X(2u)=A(3^j u)$ for every $j\ge0$, and
$$
 \Pr(T=2u)=\tfrac13\sum_{j\ge0}\Pr(T=3^j u).
$$
Odd states have zero cost. Both identities follow from the independent ordinary geometric valuations at 2 and 3. The list used on both sides is the same, including all undecided cases.

Consequently, from the scalar estimate without survivor discount subtract the credit
$$
 C=\sum_{11\le q\le29}\sum_{6t\le N}\Pr(T=t)(L(t)+2L_A(t))/6
$$
and add $P(U)$. Here and below a sum over $q$ ranges only over primes. For $6t>N$ the unweighted comparison remains in the scalar estimate. This accounts for the entire tail. In this alternative estimate no scalar survivor discount is taken on first digits through 29. All other payments retain that discount.

## 4. Checking the numbers

[The stage program](stages.cpp) implements the integer calculation of [the split note](../SMOOTH.md) with the same cutoffs. The prime list in the small-divisor test suffices to check divisors through 127. Let $M=10^{18}$. For a retained even state $n$, the point probability rounded down in successive steps is $w/M$. There are at most $18+\lfloor\log_2 N\rfloor$ rounding steps, each by a factor at most 1, so $(w+64)/M$ is an upper bound. The first-moment and scalar hinge credits use lower estimates as before. In the first six prime stages the program additionally looks up the active counts at $6t$ and $2t/3^{\nu_3(t)}$ in the prefix table. From the entry at $n=2t$ it uses $2w/M$ for the state probability in $C$ and $2(w+64)/M$ in $h_{\ell,g}$. Each credit rounds down and each payment rounds up in units of $1/M$.

The original arithmetic bounds still apply with $q\le67$. In particular the scaled divisor sums before applying the multipliers are at most $3\cdot10^{12}$ since $\tau(n)<30000$ here. The combined numerator before multiplication by the point mass is at most $(6700+268)\cdot268\cdot3\cdot10^{12}<5.7\cdot10^{18}$. The extra payment calculation uses a denominator $100q$ and at most 30000 divisors in the lookup at $6t$. Products involving the probability numerators use signed 128-bit arithmetic. Integer overflow traps and assertions are enabled.

Write $R$ for the raw sum including the small-prime estimate $1.066208$. The resulting bounds are
$$
 R<1.169537779,\qquad C\ge73942152013844231/10^{18}.
$$
There are 485 payment labels. Write $F(U)$ for the scalar discount from all stages, and $J(U)$ for the scalar discount with the first digits through 29 omitted. The total discount beyond the small-class overlap is at least
$$
 \max\{F(U),\,J(U)+C-P(U)\}.
$$

[The search](search.cpp) enumerates the sixteen core classes in the order and normal form of [§5 of the first note](../PROOF.md), using period 5040 throughout. At a prefix take the actual overlap so far plus the least possible intersection with the prefix for each remaining small class through 10000, including unused core moduli. This is a lower bound for the final small-class overlap. When testing a child one can additionally charge the excess of its actual intersection over the minimum already included. Both scalar discounts can only increase as the prefix grows. The compressed surviving sets in each row only shrink, since sorting preserves coordinatewise order. Hence $P(U)$ can only decrease. All three pruning rules are therefore valid on every continuation. At any remaining leaf add the 22-vertex forest discount of [§3 of the split note](../SMOOTH.md).

The final search uses scale $H=10^6\operatorname{lcm}(Q,\{m:m\in E\})$, with $E$ the additional admissible 7-smooth moduli through 10000. Each scalar shell coefficient per covered point and the credit round down, while each label coefficient per surviving point rounds up. All overlap counts use exact denominators. The run visits 284362 nodes, evaluates 229083 row costs, and uses 4724 forest checks. The combined discount is at least $0.169538$ for every core placement. Thus the covered probability is strictly less than $0.999999779$, contradicting a cover.

## 5. Reproduction

Run from the root of the repository with Python 3.10+ and a C++17 compiler supporting signed 128-bit integers. The check regenerates the stage tables and performs the search.

    python3 -B -m transport.check

An alternative search uses the same stage tables, variable-period core enumeration in Python, a different sorting network for the rows, and exact parallel integer columns for the payments. It uses only the second term of the maximum. Recompute it with

    c++ -O3 -std=c++17 -ftrapv transport/stages.cpp -o /tmp/ep273-transport
    /tmp/ep273-transport | python3 -B -m transport.replay

[compare.py](compare.py) also checks the six credits and all the payment coefficients directly with a common denominator for the probabilities. It uses separate divisor tables for the two types. From the repository root, after compiling the executable above, run

    work=$(mktemp -d)
    /tmp/ep273-transport > "$work/stage.txt"
    script=$PWD/transport/compare.py
    (cd "$work" && python3 -B "$script")

The [output of the main calculation](../checks/transport.txt) gives the final inequality.
