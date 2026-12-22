# Independent payments on the six rows

For the specific 28-class placement in [the earlier experiment](../../experiments/grid/README.md) take weights $(1,0,0.8700,0.9784,0.9570,0.8708)$ on the rows modulo 6. Keep multipliers 1 through 7, then $(1.48,1.49,1.52,1.47,1.61,1.59,1.57,1.60)$ through 37, then $20/13$. The small-prime estimate leaves more than **0.090806255** before treating primes from 11 onwards, including all 7-smooth classes with no cutoff on their sizes. The stages from 11 through 97 for unrestricted shifted-prime moduli contribute at most
$$
11274135418847806/144115188075855872 < 0.078231.
$$
This calculation applies to one placement. The [general criterion](../README.md) also requires other placements and the rest of the primes.

From this directory run

```sh
uv run --python 3.13 --with numpy python -B table.py
uv run --python 3.13 --with numpy python -B verify.py
clang++ -O3 -std=c++17 -ftrapv grid.cpp -o grid
./grid
```

The Python step uses integer counts on the period 1058400. The NumPy weighted bin count adds only zeros and ones and the result is below $2^{53}$. The C++ program uses signed 128-bit intermediates, with all decisions made using integers. The last column of its output gives the numerator of the contribution at each prime in units of $2^{-57}$. See [the small-prime check](../../checks/rows-small.txt) and [the stage sums](../../checks/rows.txt).

## The 7-smooth estimate

Use the residues in [small_exact.py](small_exact.py) for the 16 core and eight base moduli. For the other four moduli (96, 108, 100, 196), use the indicated residue modulo their gcd with 5040 and set the one extra digit to zero. Write $W(x)$ for the row weight times the indicator outside these 28 classes, of period $B=1058400$. For any other admissible 7-smooth $m\le10^8$ a phase $j$ modulo $d_m=\gcd(B,m)$ gains
$$
G_m(j)=\frac{\sum_{x\bmod B:\ x\equiv j\bmod d_m} W(x)}{\operatorname{lcm}(B,m)}.
$$
Subtract the sum of the individual maxima from the mean of $W$. For larger moduli subtract the entire remaining even 7-smooth reciprocal sum, obtained from $35/16$ by removing **all even** 7-smooth numbers through $10^8$.

One can add back a guaranteed loss from intersections. Take the 43-edge forest checked by [verify.py](verify.py). Each edge $m,n$ has $\gcd(m,n)\mid B$. For a pair of phases its cost is the sum of $W$ over residues modulo $B$ meeting both projections, divided by $\operatorname{lcm}(B,m,n)$. This equals the intersection mass by CRT, since the projections already determine compatibility. At a point hit by $k>0$ classes the induced forest has at most $k-1$ edges. Thus their combined intersection cost is at most the actual excess. Add vertex costs $\max_iG_m(i)-G_m(j)$ for the chosen phases. Minimize the sum by tree recursion, adding to each vertex cost, for each child, the minimum over child phases of the edge cost plus the child's subtree cost. Finally sum the minima at the roots. Direct calculation modulo $B$ reproduces the compressed calculation with the four extra digits and yields the lower bound
$$
R=2584390525807429963970871432601/28460490127321448448000000000000.
$$

## Setup

Fix the row r modulo 6 before using the comparison from [the first note, §3](../../PROOF.md). Within each row, compress the survivor indicator of the 28 classes only in the digits left free by the row condition. The successive low digits held aside are one digit for 2 and one for 3. The other zero-prefix lengths $T_p$ have tails $c_p/p^j$ for $j>0$, independently. Put $T=\prod_{p<q}p^{T_p}$. Write $v_{T,r}$ for the conditional surviving fraction on row $r$ given the valuations, multiplied by its weight and divided by 6. In table.py the index for a residue $x$ is $\gcd(\lfloor x/2\rfloor,16)\gcd(\lfloor x/3\rfloor,9)\gcd(x,25)\gcd(x,49)$. This equals $\gcd(T,1058400/6)$ on the corresponding shell. The denominator for the table uses all six rows together since their shell cardinalities agree.

The class projection to be counted at $q$ is $f q^e$, $e\ge1$. There are two types.

* A has $f=2i$, $3\nmid i$. The class can choose one parity.
* B has $f=6i$. The class can choose one row.

In both types activity outside the row is equivalent to $i\mid T$ after compression. Each class must use the same choice at every $T$. Group all exponents of $q$ for a fixed $f$ into weight $w_f=\sum q^{-e}$ over allowed exponents. This grouping in the payment rule is legitimate even for classes choosing different rows, because a payment for $f$ is distributed over the exponents in the fixed proportions $q^{-e}/w_f$. The maximum after summing over states bounds the average over their possibly different choices.

## Separate budgets

Let $Z=\sum_f w_f$, $L=(1+c_q(Z-1))_+$. At each $T$ choose for **each row r independently** a list of payments $0\le h_{T,f,r}\le c_q w_f$ summing to $L$. If the row excludes some classes, deleting all their payments reduces the budget by at most $c_q$ times their total weight. The remaining payments therefore still cover the positive part for that row. Thus a bound is

$$
\sum_f\max_{b\pmod{\gcd(f,6)}}\;
\sum_{T:i\mid T}\Pr(T)
\sum_{r\equiv b\pmod{\gcd(f,6)}} v_{T,r} h_{T,f,r}.
$$

The earlier rule required identical payments for the different rows. Releasing this restriction lets each row place its budget on the classes with the smallest additional cost. No game convergence is assumed.

For $T\le10^6$, couple the choices for $i\le2000$ across all retained states. Larger $i$ are pooled separately by type for each individual $T$, representing the relaxation of taking the maximum over rows in each state. Pay in units of $2^{-57}$. Use $F=\lceil 2^{57}\Pr(T)v_{T,r}\rceil$ with the already upward rounded probability. The target becomes $\lceil FL\rceil$. Use capacities $\lfloor F c_q w_f\rfloor$ and pay the positive part of the target over the sum of capacities as an unconditional rounding cost. Pooled payments are split proportionally to their actual weight. Each pass first removes a row's old payments, then refills up to the capacities, with a binary search for a convenient proportional level and a greedy remainder. Only capacity and total budget matter. Every pass is a valid bound, so the least may be used.

For $10^6<T\le10^{10}$ fill type B first and use a common list on all rows, with maxima local to $T$. If $Z_A$ is the type A sum and $L_A=(1+c_q(Z_A-1))_+$, the payment is bounded by

$$
L_A \max_{b=0,1}\sum_{r\equiv b\pmod2}v_{T,r}+(L-L_A)\max_r v_{T,r}.
$$

## Computation and truncation in T

Use $R=(q-1)q^{\lfloor\log_q 10^6\rfloor}$. For $i\le10^{10}$ start with all powers, and subtract $q^{-e}$ when $q^e\le10^6$ and compositeness of $f q^e+1$ is certified by a sieve, small trial divisors, or failure of Fermat's base-two test. Undecided candidates stay. For larger $i$ keep every power. The transformed weights are multiples of $1/R$. Separate prefix sums in each prime exponent over all smooth values of $T$ up to $10^{10}$ give the two type totals.

Before the subtractions, the first moments for A and B are
$$
\frac1{q-1}\prod_{p<q,\,p\ne3}(1+c_p/(p-1)),
\qquad
\frac1{q-1}\prod_{p<q}(1+c_p/(p-1)).
$$
Subtract each discarded weight times $\Pr(i\mid T)$, then the retained first moments $\Pr(T)Z_A$ and $\Pr(T)Z_B$ for each $T\le10^{10}$. Every term of both subtractions is rounded down using lower probability estimates, while the initial products and retained positive-part costs round up. The leftover estimates $E_A,E_B$ bound the moments restricted to larger states. On those states bound the hinge by its linear term. Any type A direction has total row weight at most $1/2$ and any type B direction at most $1/6$, giving $c_q(3E_A+E_B)/6$.
