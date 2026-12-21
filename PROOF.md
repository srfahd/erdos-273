# Large prime factors in shifted-prime covering systems

**Fahd Afwallah** · 21 December 2026 · Computational partial result · [Reproduction and AI disclosure](README.md)

[Erdős and Graham's problem 273](https://www.erdosproblems.com/273) asks whether finitely many residue classes of distinct moduli $m=p-1$, with $p$ prime and $p\ge5$, can cover all integers. Call these moduli admissible.

**Theorem.** If such a cover exists, then

1. a prime at least 47 divides its least common multiple,
2. some single modulus is divisible by two distinct primes at least 23.

[Section 7](#7-a-common-largest-prime) strengthens the second assertion to at least three such moduli sharing their largest prime factor.

The two conclusions need not be witnessed by the same modulus. The second has no bound on the number, sizes or exponents of the primes allowed in the least common multiple. The existence question remains open.

The starting points are [Balister, Bollobás, Morris, Sahasrabudhe and Tiba](https://arxiv.org/abs/1811.03547), [Dai, Li, Li and Yi](https://arxiv.org/abs/2611.15110) and the [scalar comparison of Eriksson](https://github.com/lluiseriksson/erdos-273-frontier/blob/main/paper/paper.tex), who obtained 11 in the first assertion. See also [Majchrzak's work on parity coupling](https://doi.org/10.5281/zenodo.25027823). Here we couple the exact overlap cost of a small family with the loss on its surviving residues. We give the arguments required for the computations below.

## 1. Two families to exclude

Call a number $y$-smooth if all its prime factors are at most $y$. Consider each of the following restrictions separately.

* **A** allows all admissible 43-smooth moduli.
* **B** allows all admissible moduli with at most one distinct prime factor above 19.

Suppose there is a finite cover in the family being considered. Add a class, with any residue, for every missing admissible 7-smooth modulus up to 10000. Both restrictions allow this. Work on the finite cyclic group of order the resulting least common multiple. We can enlarge this order to include all prime powers needed in finite comparisons. Its Chinese remainder coordinates are the prime powers.

The 16 **core** moduli, in order, are

$$
4,6,10,12,16,18,30,36,40,60,28,42,70,72,112,126.
$$

Their least common multiple is $Q=5040$. Write $U$ for the union of their classes modulo $Q$. Let $E$ be the set of other admissible 7-smooth moduli $m\le10000$. Define

$$
B(U)=\sum_{m\text{ in core}}\frac1m-\frac{|U|}{Q}
 +\sum_{m\in E}\frac{\min_j |\{x\in U:x\equiv j\pmod{\gcd(Q,m)}\}|}{\operatorname{lcm}(Q,m)}.
$$

This is a lower bound for the excess of the sum of densities of the 7-smooth classes over their union density. Each extra class meets the core at least as often as its term by the Chinese remainder theorem. Adding any class cannot decrease the excess. This argument does not require the separate minima to be simultaneously attainable.

We first put the entire cover in one of the normal forms in Section 5. All subsequent estimates are made on that representative.

## 2. A change of measure

Reveal coordinates in increasing prime order. Keep the four coordinates up to 7 uniform. At a later prime $q$, condition on the earlier coordinates. Let $\alpha$ be the uniform fraction of this fibre covered by classes with largest prime factor $q$. Fix $1\le c_q\le q$. Assign conditional mass $\min(1,c_q(1-\alpha))$ uniformly to the complement, and the remaining mass uniformly to the covered part. Empty parts receive zero. The new density is at most $c_q$ times uniform on either part, and the conditional mass covered equals

$$
g_q(\alpha)=\max(0,1-c_q+c_q\alpha).
$$

Each step preserves earlier marginals. Thus we may pay for the 7-smooth union first, then for each $q$ pay at most the expectation of $1_{U^c}g_q(\alpha)$. For every possible modulus $dq^e$ at this step, $q\nmid d$, the contribution to $\alpha$ is at most $q^{-e}$ times an indicator of a residue class modulo $d$ on the earlier coordinates. We sum these upper bounds. Each modulus appears at most once.

## 3. Compressing the loss on surviving points

Let $P_q$ be the set of primes smaller than $q$ in A. In B retain only primes smaller than $q$ that are at most 19. Indeed, if $q>19$, no modulus at this stage can have another distinct prime above 19. The marginal on primes up to 19 is unchanged by all later steps.

For each $p\in P_q$ take an independent nonnegative integer $T_p$ with

$$
\Pr(T_p\ge j)=c_p p^{-j}\quad(j\ge1),\qquad c_p=1\quad(p\le7).
$$

Write $T=\prod_{p\in P_q}p^{T_p}$. For any chosen list of allowed moduli at this stage define

$$
Z_q(T)=\sum_{d\mid T}\sum_{e\ge1:\ dq^e\text{ on the list}} q^{-e}.
$$

Compress the survival indicator $1_{U^c}$ as follows. In each digit, holding the others fixed, put all ones first starting at zero. Use the following sequence of pairs (prime, place value).

$$
(2,2),(2,4),(2,8),(3,3),(3,1),(5,1),(7,1),(2,1).
$$

Write $U^*$ for the **complement** of the resulting set of ones. For $b\mid Q$ put $H_b=\{x\bmod Q:\gcd(x,Q)=b\}$ and $u_b=1-|U^*\cap H_b|/|H_b|$.

**Claim.** The expected payment at $q>7$ is bounded above by

$$
\mathbb E\left[u_{\gcd(T,Q)}g_q(Z_q(T))\right].
$$

First deal with earlier primes above 7, in decreasing order. Conditional on the still earlier coordinates, each residue condition modulo $p^j$ has probability at most $c_p/p^j$. Replace all such conditions on this coordinate by nested events $T_p\ge j$. This cannot decrease the expectation of the positive part of an affine function with nonnegative coefficients on the indicators. Indeed, write $\mathbb E[Y_+]=\sup_{0\le h\le1}\mathbb E[hY]$. For fixed $t=\mathbb E[h]$, the contribution of any indicator of probability at most $a$ to $\mathbb E[hY]$, before its coefficient, is at most $\min(t,a)$. On a common uniform variable in $[0,1]$ all these bounds are attained together by initial intervals and $h=1_{[0,t]}$. We can fix the independent variables already introduced while doing each comparison. The survival indicator is constant in these steps.

The remaining coordinates are uniform. Each projected congruence fixes individual low digits and leaves all others free. In one digit, fix the other digits and write the argument at value $j$ as $b+w_j$, where $b$ comes from unrestricted terms and $w_j\ge0$ from terms requiring this value. If exactly $k>0$ digit values survive, then

$$
\sum_{j\text{ surviving}}g_q(b+w_j)
\le(k-1)g_q(b)+g_q\left(b+\sum_j w_j\right).
$$

This follows since the increments of a convex increasing function from a fixed base are superadditive on nonnegative arguments. The right side results from sending every digit requirement to zero and the survivors to the first $k$ values. With $k=0$ both payments vanish. Conditions stay products of digit requirements. Apply this also to any higher digits outside $Q$, on which survival is constant.

Now each earlier congruence has become a divisibility condition. The numbers of initial zero digits have the stated valuation laws, using independent uniform extra digits if needed. Conditional on these valuations, the residue modulo $Q$ is uniform on $H_{\gcd(T,Q)}$. This proves the claim. We can enlarge lists by monotonicity and pass from finite lists to infinite sums by monotone convergence.

## 4. Rational upper bounds

The following parameters are exact. Both families use $c_p=1$ through 7.

| Family | Primes in increasing order | Multipliers in the same order |
|---|---|---|
| A | 11, 13, 17, 19, 23, 29, 31, 37, 41, 43 | 1.67, 1.64, 1.77, 1.85, 1.96, 2.15, 2.23, 2.25, 2.30, 2.45 |
| B | 11, 13, 17, 19 | 1.6667, 1.95, 1.77, 1.78 |
| B | 23, 29, 31 | 2.75 for each |
| B | all primes from 37 on | 3 |

For powers of 2, count reciprocal weights of admissible powers from 4 through $2^{23}$ plus $2^{-23}$ for all higher powers. For each odd prime up to 43 in A or below 750 in B, use the following common procedure. For 3, 5 and 7 the procedure just bounds the sum of reciprocal weights before subtracting $B(U)$.

Start with all even $d$ supported on $P_q$ and all $e\ge1$. Delete $dq^e$ only when $d\le N=10^{10}$, $dq^e\le M=10^{11}$, and $dq^e+1$ is certified composite. The certificate uses an Eratosthenes sieve through $10^7+1$. Beyond this, a common factor with the product of primes below 997, or failure of Fermat's base-two test, suffices. Anything undecided stays in the sum.

Use $Z_q$ for this enlarged list. Before deletions its expectation is

$$
\frac{1}{q-1}\prod_{p\in P_q}\left(1_{p\ne2}+\frac{c_p}{p-1}\right).
$$

Indeed $\Pr(d\mid T)=(\prod_{p\mid d}c_p)/d$ where the division by $d$ is made once. Subtract $q^{-e}\Pr(d\mid T)$ for each deletion. The following identity then supplies an upper bound $A_q$ on the unweighted loss by restricting the second expectation to $T\le N$.

$$
\mathbb E[g_q(Z_q)]=c_q\mathbb E[Z_q]-\mathbb E[\min(c_q Z_q,c_q-1)].
$$

Only even $T$ contribute. In [bounds.py](bounds.py), `weights` stores both $\Pr(T=d)$ and $\Pr(d\mid T)$ with a common denominator. For each even $d\le N$, start with $1/(q-1)$ minus its deleted weights. Taking prefix sums in each prime exponent gives $Z_q(d)$, since all its even divisors are included. The scale $(q-1)q^{\lfloor\log_q M\rfloor}$ clears denominators. No approximate primality decision or floating-point comparison is used.

For each $q>7$ evaluated this way, accumulate

$$
W_b=\sum_{q}\sum_{d\le N:\gcd(d,Q)=b}\Pr(T=d)g_q(Z_q(d)).
$$

The distribution of $T$ here depends on $q$. The claim permits subtracting $\sum_b W_b(1-u_b)$ from the sum of the $A_q$. Restricting this subtraction to $d\le N$ only weakens the bound.

### All remaining primes in B

For $q\ge750$ we use $g_q(z)\le z^3$ for $z\ge0$, by $(z-1)^2(z+2)\ge0$. If $L$ counts even divisors of $T$, then $Z_q(T)\le L/(q-1)$. Now $L=T_2\prod_{3\le p\le19}(T_p+1)$, with the product over primes. By independence and summing the differences of successive cubes against the given tails,

$$
\mathbb E[L^3]=13\prod_{3\le p\le19}\left(1+c_p\frac{7p^2-2p+1}{(p-1)^3}\right).
$$

Multiply this by the sum of $(q-1)^{-3}$ over primes from 750 through 9999 plus $1/(16\cdot4999^2)$. The last term bounds all remaining odd indices by integrating $1/(8x^3)$ from 4999. This gives a tail below 0.002204 independently of the size of the cover.

## 5. The finite minimization

[core.py](core.py) bounds from below the combined discount

$$
B(U)+\sum_{b\mid Q}W_b\frac{|U^*\cap H_b|}{|H_b|}.
$$

It suffices to do so on representatives obtained by transforming the **whole** covering system before Section 2. Such transformations preserve the covering property. We do not assume that the compressed discount itself is invariant.

* Suppose the current prefix has period $P$ and the next modulus is $m$. Let $g=\gcd(P,m)$. For prime powers $h=p^a\mid g$, in increasing order for each prime, consider the children modulo $h$ of the current residue modulo $h/p$. Among children unused by earlier classes with modulus divisible by $h$, only the least unused child need be tried if a new child is chosen. We may swap two unused children with their entire subtrees. This permutes the prime-power coordinate, preserves the earlier classes, and sends every congruence to a congruence with the same modulus. Lower digits are unchanged.
* Translation by a multiple of $P$ now reduces the new residue to its representative in $[0,g)$, without changing its digits modulo $g$ or earlier classes. Thus the restrictions in `equivalent` and `parts` can be imposed together. Continuing gives at least one path for any putative cover.

At every node, `loss` tracks the exact prefix excess. For each unplaced core or extra modulus the program adds the minimum intersection with the prefix, using the formula of Section 1 with $P$ in place of $Q$. This bounds the eventual overlap charge from below, since the covered set can only grow. The compressed covered set also grows under inclusion, as each digit sort is monotone. Hence from depth 9 the program also credits the current compressed term. Sorting is performed by adjacent comparisons of bits, moving covered points toward the higher digit values. The shift $h$ in `masks` changes the digit by one on the selected mask, keeping the other digits fixed by the Chinese remainder theorem.

The search prunes whenever this lower bound reaches its current threshold. When visiting children ordered by intersection cost it can replace the next modulus's minimum cost by the actual cost. The minimum over the representatives $0\le a<g$ is that over all residues by translation. The initial threshold is the discount to be proved. A leaf below it decreases that threshold. Arithmetic uses a scale of $10^{13}$ times the least common multiple of the core and extra moduli. All intersection counts are exact, and the coefficient $W_b/|H_b|$ is rounded **down** at that scale. The displayed program output is thus a lower bound even when the initial threshold survives unchanged.

## 6. Certificate

Run `python3 -B bounds.py` from the repository root. The first column of numbers below includes the tail where applicable. Strict upper bounds are rounded outward for display.

| Family | Sum before discounts, less than | Certified discount, at least | Covered probability, less than |
|---|---:|---:|---:|
| A | 1.160133 | 0.160200 | 0.999933 |
| B | 1.156095 | 0.159000 | 0.997095 |

The program tests the final inequalities over rational numbers. Every cover has probability one under every probability measure on its period. Both restrictions therefore lead to contradictions, proving the theorem.

In fact, in an arbitrary cover let $J$ be the moduli with at least two distinct prime factors above 19. Apply the construction in B to the other moduli, on a period containing the entire system. They have covered probability below 0.998. The conditional density bounds give any individual class modulo $m$ probability at most $(\prod_{p\mid m}c_p)/m$ by revealing its prime powers in order. Consequently

$$
\sum_{m\in J}\frac{\prod_{p\mid m}c_p}{m}>\frac{1}{500}
$$

with the parameters of B. This leaves unrestricted systems with enough weight on such moduli as the unresolved case.

## 7. A common largest prime

One can say more about how the moduli in $J$ are distributed. We use the ordered-coordinate idea of [this earlier argument with the primes above 3](https://github.com/1337isnot1337/solved-conjectures/blob/6aacd2bb/research/erdos-273-shifted-prime-cover/ordered-coordinates.md). See also [its companion convex comparison](https://github.com/1337isnot1337/solved-conjectures/blob/15382620/research/erdos-273-shifted-prime-cover/convex-domination.md).

**Strengthening.** In any cover some prime $q\ge29$ satisfies

$$
\sum_{m\in J:\ P^+(m)=q} q^{1-v_q(m)}>\max(2,q/50),
$$

where $P^+$ is the largest prime factor and $v_q$ is the exponent of $q$. In particular, at least three distinct moduli, each with two distinct prime factors above 19, have the same largest prime factor.

Suppose all these inequalities fail. For $q\ge29$ put $r_q=\max(2/q,1/50)$, and put $r_{23}=0$. Draw only the coordinates through 19 using family B. At each prime $q\ge23$ let $\alpha_q$ be the uniform proportion of its coordinate removed by classes outside $J$ ending at $q$, given the drawn coordinates. This is determined by the draw alone. A class in $J$ cannot end at 23.

We need a draw avoiding all the earlier classes and satisfying $\alpha_q<1-r_q$ at every later prime in the finite system. On failure of the latter condition, $g_q(\alpha_q)\ge1-c_q r_q>0$. Thus the union bound of Sections 2–6 works with each later payment divided by $1-c_q r_q$. For an upper bound we keep all the original discounts and add just

$$
\sum_{29\le q<750} A_q \frac{c_q r_q}{1-c_q r_q}
+\frac{3}{47}\cdot\text{tail},
$$

summing over primes. Indeed, the undiscounted $A_q$ bounds the original payment, and $c_qr_q=3/50$ for the tail. The exact comparison in `bounds.py` checks that even this increased bound is below 1. Hence such a draw exists.

Fix that draw and choose the other prime-power coordinates in increasing order. Regardless of earlier choices, the classes from $J$ ending at $q$ remove at most $\sum_{m\in J:P^+(m)=q}q^{-v_q(m)}\le r_q$ of its coordinate. Together with the other classes the removed proportion is strictly below 1. Choose any available value. The Chinese remainder theorem now supplies an integer outside the entire system, a contradiction.
