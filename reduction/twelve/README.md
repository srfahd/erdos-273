# Reserve another binary digit through 37

For the specific 28 classes of the [six-row calculation](../rows/README.md), we can pay less than $0.059833$ for all prime stages from 11 through 37, with unrestricted moduli. Together with the six-row bound for 41 through 97 this raises the sufficient threshold for the finite range 101 through 200000 from $0.011835$ to **$0.013556$**. We use exactly the same weights and distorted probability measure. The remaining range and other placements still need separate arguments.

## Four types of cofactor

Only at the stages $11\le q\le37$, hold fixed the two lowest binary digits and the lowest ternary digit when using digit comparison. This partitions the period $B=1058400$ into twelve rows, each retaining its old weight according to its residue modulo 6. The survivor indicator vanishes identically except in rows $2,3,5,6,10,11$. Sort within each row using the order in [prices.py](prices.py). The valuation product $T$ now counts zero runs after the three fixed digits. The 108 possible values of $\gcd(T,B/12)$ index the price table. A residue $x$ has index
$$
\gcd(\lfloor x/4\rfloor,8)\gcd(\lfloor x/3\rfloor,9)\gcd(x,25\cdot49).
$$
The denominator for the table counts the whole shell. Each row has the same number of residues in it. Thus the price $v_{T,r}$ equals the conditional survivor fraction in row $r$, times its weight divided by 12.

Write a candidate modulus as $f q^e$ with $e\ge1$. There is a unique decomposition
$$
f=di,\qquad d=\gcd(f,12)\in\{2,4,6,12\},\qquad \gcd(i,12/d)=1.
$$
After alignment its requirements are $i\mid T$ and $r\equiv b\pmod d$ for a fixed choice $b$ per modulus. In particular, if $d=2$ then $i$ must be coprime to 6. Keep the four types separate. Group admissible powers for fixed $f$ into weight $w_f=\sum q^{-e}$. As in the previous calculation each payment is split among these powers proportionally to their weights, which is valid even if they choose different addresses. For $Z=\sum_{d\in\{2,4,6,12\}}\sum_{i\mid T,\,\gcd(i,12/d)=1}w_{di}$ let $L=(1+c_q(Z-1))_+$. For each row and state, choose a payment list independent of the actual addresses. A budget at least $L$ and capacities $c_qw_f$ suffice. Deleting any classes takes away at most $c_q$ times their total weight. Any budget shortfall can instead be charged unconditionally.

## Finite calculation

Apply [the earlier first-moment subtraction](../rows/README.md) with its same cutoffs, retaining all $T\le10^{10}$ and excluding only powers $q^e\le10^6$ with proved compositeness of $diq^e+1$ for $i\le10^{10}$. For type $d$ the initial moment is
$$
\frac1{q-1}\prod_{p<q,\ p\nmid 12/d}(1+c_p/(p-1)).
$$
The omitted first moment $E_d$ contributes at most $c_q E_d/d$ since a fixed address reaches at most $12/d$ rows. These upper estimates use the same one-sided integer rounding rules as the six-row calculation.

For $T$ above a limit $J$ and at most $10^{10}$, calculate the maximum of $\sum_{r\equiv b\bmod d}v_{T,r}$ over the addresses of each type. Use a common payment list for all rows, allocating the budget first to types with the smallest maximum up to each type's total capacity. Pay the corresponding maximum times each allocation, averaging over $T$ with upward rounding. The limit $J$ is three million through 19 and 1.5 million for 23 through 37.

For $T\le J$, the maximum over addresses can be delayed until after summing over states. Use a separate label for each $(d,i)$ with $i\le2000$. Pool larger indices by $(d,T)$, with payments split proportionally to actual weights in each pool. This takes the maximum separately at each $T$ for these larger indices, which gives an upper bound.

In units of $2^{-57}$ let $F$ be the upward rounded probability of the state times its row price, using the upward probability estimate. Round the target $FL$ up and individual capacities $Fc_qw_f$ down. It is safe to cap each capacity at the target. For every label the charge is the maximum over $b$ of the sum of all payments made by states and rows with $r\equiv b\bmod d$. Add in full the positive part of the target minus all the payments at each state and row. This works even for arbitrary integers in the capacity intervals, as the shortfall is available whichever address is selected.

[The evaluator](twelve.cpp) proposes fractions of capacities by a projected gradient iteration. It smooths the maximum over addresses by projecting rescaled load vectors onto a simplex, then tries to meet each target by a common shift of the proposed fractions clipped to $[0,1]$. It uses floating point only to propose the fractions. At each check it converts them to integers, checks their capacity intervals, pays any shortfall and sums all maxima **using integers**. Every check is an upper bound. No convergence assumption or floating-point accuracy guarantee is needed. The least significant digits of the integer output may depend on the machine.

## Reproduction and combination

Run from this directory with standard Python 3 and a C++17 compiler supporting signed 128-bit arithmetic and overflow trapping. Keep assertions enabled.

```sh
clang++ -O3 -std=c++17 -ftrapv twelve.cpp -o /tmp/ep273-twelve
python3 -B prices.py | /tmp/ep273-twelve
```

[The run](check.txt) gives $8622674315347804/2^{57}<0.059833$ for 11 through 37. The [previous run](../../checks/rows.txt) gives $2403302570162712/2^{57}<0.016676262$ for 41 through 97, summing only those rows of the output. Thus the [finite criterion](../README.md) leaves more than
$$
0.090806255-0.059833-0.016676262-0.000740=0.013556993
$$
for 101 through 200000 at this placement. The 12-row argument changes the bound for the early stages only. It makes no claim that the original six-row linear programs for those stages have smaller minima.
