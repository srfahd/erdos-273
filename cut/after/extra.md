# Composite cofactors past the first crossing

**Fahd AfwAllah** · 24 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

For either projected prefix calculation, an additional deduction from the raw charge is available independently of the placements.

| Last prime $Q$ | Deduction in units of $10^{-18}$ | Even prefixes visited |
|---|---:|---:|
| 127 | 136,529,378,420,651 | 60,102,409 |
| 131 | 160,778,813,235,128 | 66,232,032 |

## Which terms can be removed

Use the notation of the [first crossings proof](../../dozen/README.md#2-first-crossings). At each prime $29\le q\le Q$, the independent valuation product $T$ on earlier primes satisfies
```math
w_p(1)=\Pr(p\mid T)=a_p/p,\qquad w_p(k)=\Pr(p^k\mid T)=a_p b_p/p^k\quad(k\ge 2).
```
Put $N=4\cdot10^{11}$ and $W=3\cdot5\cdot7\cdot11\cdot13\cdot17$. On the first digit the old list retained **every** even cofactor $d$ supported on earlier primes with $d/P^+(d)>N$. Delete those in the following sublist with $\gcd(1+qd,W)>1$. This is a proper factor test since $1+qd>W$.

Read the prime factors of $d$ in increasing order with multiplicities. Take the longest prefix with product $f\le N$. Write $d=fp^ks$, where $p$ is the next prime factor, $fp>N$, and $s$ uses primes strictly between $p$ and $q$. Require $1\le k\le5$ and that each exponent in $s$ be at most five. These bounds apply to factors **after** the prefix. Require also $k\ge2$ or $s>1$, precisely the condition of lying beyond the first crossing. The decomposition is unique.

Let $X(T)$ count retained even divisors. In
```math
g_{a_q}(X(T)/q)=a_qX(T)/q-\min\{a_qX(T)/q,a_q-1\}
```
the first moment drops by $(a_q/q)\Pr(d\mid T)$ for every deleted cofactor. The previous deductions for the minimum still hold. Every even divisor of a finite node or a first crossing belongs to the old divisor-closed set $D$, which this change leaves intact. The scalar corrections on $T\le N$ are unchanged. The original [six-row payments](../../adaptive/stages.cpp) in `transport` use $6t\le N$, and the [later row tariffs](../../dozen/rows.md) use cofactors at most $12M\le N$. Thus neither row comparison changes. Only the upper bound on the raw charge changes. There is no claim of independence between divisibility events for different $d$.

## Integer calculation

[extra.cpp](extra.cpp) sums the positive terms by residue modulo $W$. Write $h_q(x)$ for the indicator of the gcd test. Immediately before processing $p$ in descending prime order, the two arrays represent lower bounds for
```math
B(x)=\sum_{q>p}\frac{a_q}{q} h_q(x),\qquad
A(x)=\sum_{q>p}\frac{a_q}{q}
   \sum_{s>1}\Pr(s\mid T) h_q(xs).
```
The range of $q$ is restricted to $29\le q\le Q$. The inner sum uses just the suffixes on primes strictly between $p$ and $q$ with the exponent bounds above. For each $1\le k\le5$ form
$`w_p(k)(A+B)(xp^k)`$. Their sum is added to $A$ for the next iteration. Add the term for $q=p$ to $B$ if $p\ge29$.

For a new crossing prime $p$, the desired contribution is the same sum using only $A$ when $k=1$ to enforce the extra factor. The array `suffix` accumulates this over possible crossing primes from the current prime upwards. For a repeated crossing prime, `repeat` uses $p^{-k}$ in place of $w_p(k)$ for the current prime alone. When the prefix ends with exactly one copy of $p$, multiply this latter sum by $b_p$. These are exactly the ratios $w_p(i+k)/w_p(i)$ at the existing exponent $i\ge1$.

Traverse even prefixes starting with 2, appending primes in nondecreasing order strictly below $Q$ while the product is at most $N$. The first admissible crossing prime is the least prime at least $P^+(f)$ with $fp>N$. Use the corresponding suffix sum, replacing the first term by the repeated-prime rule if appropriate. Multiply by $\Pr(f\mid T)$ and sum over prefixes. The probability of divisibility by $f$ uses the same factors for every $q$ in the sum.

All terms are nonnegative. Arrays use scale $10^{15}$, prefix probabilities and the final total use scale $10^{18}$, and divisions round down. Products of scaled numbers use signed 128-bit arithmetic. Conversions back to 64 bits are checked or bounded by the other operand since each probability factor is at most one. Build with overflow traps and assertions.

~~~sh
c++ -std=c++17 -O3 -ftrapv cut/after/extra.cpp -o /tmp/ep273-extra
/tmp/ep273-extra 127
/tmp/ep273-extra 131
~~~

Compare [the integer outputs](../../checks/extra.txt). For [127](../next/projected.md) the escape mass is therefore greater than $0.000191085903$. At 131, the [verified discount](README.md) of $0.186183$ gives more than $0.000161060055$ with this correction. The divisor calculation alone does not establish a placement discount.

## A small direct comparison

Run `python3 -B cut/after/extra-audit.py` from the repository root.
The [driver](extra-audit.py) changes the cutoff in a temporary copy
to $N=64$ and uses $Q=29$. The [second calculation](extra-audit.cpp)
enumerates prime exponents directly, keeping the residue and the number
of appended factors after the finite prefix. It makes no suffix tables.
There are 20,749,234 eligible terms. The gcd test rejects 3,666,648.
Downward arithmetic at scale $10^{28}$ gives
$0.0256568608495703771732467713$, against $0.025656860849540321$
from the suffix calculation. This is a check at reduced parameters only.
