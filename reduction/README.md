# A finite sufficient condition for Erdős–Graham #273

**Status.** The criterion below would exclude **all** finite covers if its inequalities could be certified. We have bounds on the infinite remainders and a calculation for one placement through 97. The family of finite inequalities is unresolved. Failure of an inequality would leave the original problem open.

**Update.** [The conditional theorem](mixed/README.md) shows that the specific placement requires at least 10024 distinct moduli whose largest prime factor is between 101 and 200000 and which have two other distinct prime factors above 7. It combines [twelve rows](twelve/README.md) in the early stages and [a sharper tail](tail/phase.md) of 0.000481 above 200000. For the finite programs for that placement the new sufficient target is 0.013791, obtained by subtracting 0.000026 for truncation and 0.000481 for the prime tail from a remaining mass above 0.014298. The original, more demanding 0.011835 target is retained below for comparison.

The [dual calculation](dual/README.md) gives a deterministic lower bound on the six-row program. The [statistical test](test/README.md) gives evidence for the original target under a random sampling model. The conditional theorem is independent of that test.

## The setting

Use the measure from [the first note, §§1–3](../PROOF.md). Use multipliers $c_p=1$ through 7, then $1.48,1.49,1.52,1.47,1.61,1.59,1.57,1.60$ in order at the primes from 11 through 37, and $20/13$ thereafter. This calculation is independent of [the cutoff at four million](../DEGREE.md). There is **no maximum modulus**.

Enlarge any proposed finite cover by filling missing admissible 7-smooth classes through $10^8$ arbitrarily. Fix a placement of the 28 moduli specified in [small_exact.py](rows/small_exact.py) by CORE, base and anchors. Their period is $B=1058400$. Write $U$ for their union. Choose rational weights $0\le a_r\le1$ on rows $r\bmod 6$. Use the weighted measure with density $a_r$ with respect to the original distorted probability measure. Its total mass is $\sum_r a_r/6$. The weights can depend on the placement.

Let $R$ be a lower bound on weighted mass left uncovered by **all** 7-smooth classes, uniform over the remaining 7-smooth placements. The [row calculation](rows/README.md) describes how to obtain such a bound using individual maxima, a forest of intersections and a convergent geometric sum. Even the empty forest is allowed.

## A finite linear program for each prime

For each prime $11\le q\le 200000$, hold the first base-2 and base-3 digits fixed and use digit comparison on the remaining digits within each row. This is valid because the coordinates through 7 are independent uniform digits, and the density caps at later primes apply conditional on **every** past. Independently sample the lengths $T_p$ of the initial zero runs beyond any fixed digits, with $\Pr(T_p\ge j)=c_p/p^j$ for $p<q$, $j\ge1$. Write $T=\prod_{p<q}p^{T_p}$. Sort the indicator of the complement of $U$ within the row as in [table.py](rows/table.py). Write $v_{T,r}$ for the conditional surviving fraction of the sorted indicator given $T$ in that row, times $a_r/6$. Then $\sum_r v_{T,r}\le1$.

Retain $T\le10^{60}$. For each such state make a list $I_T$ of all $m=fq^e$ with $e\ge1$, $q^e\le10^{14}$ and $m+1$ prime, where

* $f=2i$ with $i\mid T$ and $3\nmid i$, or
* $f=6i$ with $i\mid T$.

The choice of a residue for $m$ fixes one address $b_m\bmod d_m$ with $d_m=\gcd(f,6)$, a parity or a row. The same address must be used at every state. The remaining digit requirements after compression are exactly $i\mid T$.

Put $w_m=q^{-e}$, $g_c(z)=(cz-c+1)_+$, and $L_T=g_{c_q}(\sum_{m\in I_T} w_m)$. Use variables $h_{m,T,r}$ separately for each row and state. Impose
$$
0\le h_{m,T,r}\le c_q w_m,\qquad
\sum_{m\in I_T}h_{m,T,r}=L_T.
$$
This is feasible since $g_c(z)\le cz$ for $c\ge1$. Minimize
$$
D_q=\sum_{m\in\bigcup_T I_T}\max_{b\bmod d_m}
\sum_{T:\,m\in I_T}\Pr(T)\sum_{r\equiv b\bmod d_m}v_{T,r}h_{m,T,r}.
$$
Each maximum can be bounded above by a variable with one linear constraint per address. The data are rational. Any feasible payments give an upper bound on the minimum.

To see why this works, fix the actual addresses. In row $r$ delete the absent classes and those with $b_m\ne r\bmod d_m$. The corresponding payments lost are at most $c_q$ times the deleted weight. When the remaining hinge is positive it is exactly $L_T$ less $c_q$ times that weight. When it is zero, the remaining payments are nonnegative. They therefore dominate the compressed cost in either case. Multiply by $\Pr(T)v_{T,r}$ and sum. Taking the maximum for each $m$ **after** summing over states gives the displayed upper bound. Enlarging the class list for this argument is also valid, with the surplus entries deleted as needed.

## Why the remaining infinite terms are small

For the omitted states and powers use $\tau(T)$, the number of divisors. There are at most $2\tau(T)$ candidate cofactors. On $T>10^{60}$ bound the hinge by its linear term and use $1\le T^{1/5}/10^{12}$. For the omitted powers use the Lipschitz constant $c_q$ and the geometric sum starting at the first power above $10^{14}$. The error over any subset of the primes from 11 through 200000 is bounded by the sum over that subset of

$$
\frac{2c_q}{(q-1)10^{12}}\mathbb E[\tau(T)T^{1/5}]
+\frac{2c_q q}{(q-1)10^{14}}\mathbb E[\tau(T)] .
$$

For $\beta=0,1/5$, independence and the point probabilities give
$$
\mathbb E[\tau(T)T^\beta]
=\prod_{p<q}\left(1-\frac{c_p}p+c_p(1-1/p)
\left((1-p^{\beta-1})^{-2}-1\right)\right).
$$
[truncate.py](truncate.py) bounds fifth roots from above by binary search with integer powers and rounds the running products up in units of $10^{-30}$. The [combined error](../checks/truncate.txt) is below **0.000026**.

For primes above 200000 drop the weights and the survival indicator since both are at most 1. Apply the original comparison **without fixing rows** to that part alone. This is the same measure throughout. The [sieve through 13](tail/finite.md) gives a total below **0.000714** for these primes, including the infinite remainder. See [the output](../checks/wheel.txt).

## Criterion and unresolved range

If for every placement of the 28 classes one can choose weights and a bound $R$ with
$$
\sum_{11\le q\le200000} D_q+0.000740 < R,
$$
then the proposed cover leaves positive weighted mass uncovered, a contradiction. This is a finite sufficient test. For a finite list of candidate row weights the entire test is finite even by enumeration. The constraints can also use scaled variables $v_{T,r}h_{m,T,r}$, multiplying the capacity and total by $v_{T,r}$.

For [one placement](rows/README.md) we obtain $R>0.090806255$ and cost below $0.078231$ for $11\le q\le97$ including unbounded states and powers. Using this bound directly for those stages, it would suffice **for that placement** to show
$$
\sum_{101\le q\le200000}D_q < 0.011835.
$$
The inequalities for this range and for all other placements remain to be proved. The gap cannot be interpreted as a percentage of the proof completed.

Even at the single largest prime below 200000 there are 17979 earlier primes above 7. Multiplying $2^8 3^5 5^3 7^2$ by any nine distinct ones gives a state below $10^{60}$. This accounts for $\binom{17979}{9}>5\cdot10^{32}$ possible states before removing zero costs. A direct enumeration of the truncated states is impractical. The next step is to bound groups of states sharing small-prime divisibility data while retaining enough of the dependence on the residues of their other factors.

## Reproduction

From the repository root, run the following and the commands in [the row note](rows/README.md).

```sh
python3 -B reduction/truncate.py
(cd reduction/tail && python3 -B wheel13.py)
```
