# Two levels above a 109-smooth prefix in Erdős problem 273

**Fahd Afwallah** · 22 December 2026 · [AI assistance and review status](../README.md#attribution-and-review-status)

## Theorem

Suppose finitely many congruences cover the integers, with pairwise distinct moduli $m=p-1$ where $p\ge5$ is prime. Put $q=P^+(m)$, $e=\nu_q(m)$ and $f=m/q^e$.

There must be a family of at least **113 pairwise disjoint classes** with a common $113\le q<2\,500\,000\,000$, all $m<10^{101}$ and $e\in\{1,2\}$. The family size exceeds $21q/100$. After dividing each modulus by $q$, the congruences have a common solution outside every original class with smaller largest prime factor.

* At least **113** members have the same $e$, with one possible exception. In the exception $q=113$, both valuations occur at least 107 times, one at least **111** times, and the total is at least **219**.
* Among the members of the more frequent valuation (either in a tie), the least common multiple of the $f$ exceeds **14,414,400**.

There must also be a family of at least **106** pairwise disjoint classes with a common $113\le q<400\,000\,000$, all $m<10^{100}$ and **all $e=1$**. Its size exceeds $q/5$, it has the same common-solution and avoidance property, and the least common multiple of its $f$ exceeds 14,414,400. The two families may differ.

In particular no 109-smooth cover exists. The [private-point argument](../SMOOTH.md#5-a-common-largest-prime-power) also forces at least $r$ classes with largest prime factor $r$ and the same exact valuation, for some possibly different $r\ge113$ without the asserted upper cutoff. The existence question remains open.

## 1. Uniform escape through 109

We use [the prefix measure and the first-crossing correction](../dozen/README.md#1-uniform-surviving-mass) through $P=109$, with the same multipliers. Keep the 16 core moduli and all 83 further admissible 7-smooth moduli through 10000. Insert an arbitrary class for any missing one. Any conclusion about the large-prime families for the enlarged cover transfers back. Take $Q=5040$ and $H=16003008000000000$. The [stage data](../dozen/stages.txt) and [crossings](../dozen/cross.txt) give a raw upper bound $R<1.188300788001554$ and a deduction $\Delta=0.005269557698814893$. The tests below certify a total required discount $t=0.183500$. Thus
$$
\Pr(\text{no hit through }109)\ \ge 1+t-R+\Delta>0.000468769697.
$$
This is a lower bound for every placement, with no hypothesis on moduli having larger prime factors.

To recall the [weighted test](../branches/README.md#1-set-up-and-finite-test), let $V$ be the complement of the fixed classes on the grid, $M$ the unfixed small moduli and $W=\sum_i\lambda_i1_{Y_i}$ supported on $V$. Require nonnegative weights of total at most one on the layers meeting any fixed row modulo six. For each unfixed modulus let $G_m^*$ be the largest weighted mass of a phase, and let $F$ be the forest lower bound for the sum of losses from those maxima and of intersections on the selected edges. For scalar credits $C$ and replacement upper payments $A$ the test is
$$
1+t-\sum_{m\in M_0}1/m-\frac1Q\sum_xW(x)
+\sum_{m\in M} G_m^* - F - C + A \le 0
$$
where $M_0$ is the list of 99 small moduli.
Indeed $W\le1$ gives a lower bound for the unweighted escape by using the weighted uncovered mass, and an induced forest on $h>0$ hits has at most $h-1$ edges. The remaining small moduli above 10000 and the unrestricted charges on unfixed coordinates are already included in $R$. Rearranging gives the escape inequality.

### An eight-layer test

For the specific twenty phases of the [earlier diagnostic](../dozen/probe20.cpp), write $V_r=V\cap\{x\equiv r\bmod 6\}$ and $V'_r$ for $V_r$ with its smallest nonempty residue class modulo 7 deleted, choosing the least residue in a tie. Use the following layers, with coefficients in hundredths.

| Row | Whole row $V_r$ | $V'_r$ | $V_r$ excluding $6\bmod16$ |
|---:|---:|---:|---:|
| 2 | 41 | 47 | 6 |
| 3 | 29 | 68 | 0 |
| 4 | 17 | 83 | 0 |
| 5 | 100 | 0 | 0 |

At the original $t=0.183100$, with the same first-digit tariffs and the full forest, [this test](example.cpp) changes the deficit from $466708805741672/(100H)$ to $-318941018884794/(100H)$. The example is separate from the universal search at the higher target.

## 2. Pricing higher powers

For the first digits use the existing [six- and twelve-row tariffs](../dozen/rows.md) up to 37 and the original six-row payments thereafter. The new option also replaces part of the charge for **all** exponents $e\ge2$ of each $11\le q\le23$.

For a fixed $q$ write $a_q,b_q$ for the split multipliers. Each such class requires a particular first digit at $q$. By the [nested comparison](../SMOOTH.md#1-splitting-a-prime-power-coordinate) those requirements are aligned on one event of probability $a_q/q$.
On this event a cofactor $f$ contributes $q^{1-e}$ for each eligible exponent. Compress the earlier coordinates as in the row argument, keeping the row modulo $m=6$ or $12$. With $d=\gcd(f,m)$ and $i=f/d$, the cofactor is active when $i\mid T$ for the remaining valuation product $T$, and its address for a given exponent is a single residue modulo $d$.

Let $h$ be the greatest power of $q$ at most $10^8$, $R_q=h(q-1)$ and $b=100b_q$. At retained states $T\le M=2\cdot10^{10}$ all active cofactors divide $mT\le4\cdot10^{11}$. Use the exact same enlarged list as the scalar calculation. Exclude an exponent only if $q^e\le h$, $fq^e\le10^{16}$ and the compositeness screen rejects $fq^e+1$. Thus
$$
K_f=R_q\sum_{e\ge2\ {\rm eligible}}q^{1-e}
=h-\sum_{e\ {\rm excluded}}\frac{R_q q}{q^e}
$$
is a nonnegative integer. The entire unscreened infinite remainder is included. For a sum $z$ of these integers put
$$
L(z)=(bz-(b-100)R_q)_+,\qquad D_q=100R_q.
$$
The aligned conditional cost is $L(z)/D_q$. Replacing counts in the [scalar credit formula](../dozen/rows.md#scalar-credit) by sums of $K_f$ and multiplying by $a_q/q$ gives the scalar credit on the retained states. Moving weighted terms together one digit at a time still maximizes the uniform convex cost. Reattaching the uniform row gives the original scalar law for this enlarged list. States beyond $M$ retain their scalar bound.

At each retained state pay $L(z)$ in each row, with capacity $bK_f$ per cofactor. **Different exponents can have different addresses.** When $K_f>0$ split every payment to $f$ among exponents in the fixed proportions $R_q q^{1-e}/K_f$. The proportions sum to one and do not depend on the state or row. Deleting any subset of the exponent terms removes at most $b$ times its deleted input in integer units. The payment left dominates the hinge on the remaining terms, by nonnegativity and the slope bound. For a tracked cofactor the sum over its exponents with their actual addresses is a convex combination of the accumulated address costs of the parent column. It is bounded by the largest such cost, even for infinitely many eligible exponents.

An untracked pool in a single state and type uses the same proportional splitting by capacity. In large states the type order and the tracked payments are independent of the row. At any one shell and type, untracked payments are then multiples of a common row-price vector, so the sum of their individual maxima is bounded by the maximum of the pooled column, prior to upward rounding. The [generator](../dozen/tariff.cpp) uses $J=20000$, $K=700$ and 40 iterations for the powers. First digits use $J=40000$, $K=1800$ and 60 iterations. All reference matrices are proposals only.

In the integer verification use the [rounding rules for the rows](../dozen/rows.md#integer-bounds), with $F=10^4$ for powers. The state probability gets one further downward multiplication by $a_q/q$, still fewer than 64 roundings in total. The integer payments for a row must add to $F L(z)$, each between zero and $F$ times its capacity. The [divisor bound](../SMOOTH.md#2-finite-arithmetic-with-infinite-powers) $\tau(mT)\le30000$ gives $Fb\sum_f K_f\le10^4\cdot166\cdot30000\cdot10^8<2^{63}$. The products with scaled probabilities use signed 128-bit integers. All runs enable signed overflow trapping and assertions.

### Integration without repeated deductions

In the original leaf computation $C$ includes the first-digit credit and a later-digit survivor discount $J(V)$. The [modified test](../branches/verify.cpp) adds **all** of $J(V)$ back when it uses the powers option. The [replacement](../dozen/combined.hpp) also undoes the original first-digit credit and substitutes the first-digit account through 37, the remaining first-digit columns above 37 and the new net payments for powers through 23. Thus no later-digit survivor discount is reused. Only terms depending on compressed counts and the chosen number of references are cached. For each prime and each of the two blocks one can take the least payment minus credit over valid proposals.

## 3. Exhausting placements

The [prefix search](prefix.cpp) uses the [earlier translation and digit normalizations](../PROOF.md). At a new modulus $m$ one need only try $0\le a<\gcd(m,L)$ with $L$ the least common multiple of the earlier moduli. Translation by a multiple of $L$ suffices. For a digit at $p^i\mid\gcd(m,L)$ a previously unused child can be permuted to the first unused child of its parent. At odd $p$ use the previously assigned residues **on the same parity only**. All moduli are even, so the two permutations on odd-prime coordinates act independently on the two parity fibres and send every congruence to a congruence. At $p=2$ use the global tree. These bijections and their inverses preserve agreement and avoidance, also for the reduced moduli of the theorem, which remain even. The choice of fresh upper digits from translation imposes no extra restriction on the lower digits.

Starting at depth 12, build a forest on all unfixed small moduli including the remaining core. Root the component containing the next core modulus at that vertex. For each candidate phase its minimum loss is its own vertex loss plus, for each child, the minimum of the child cost and connecting edge charge taken together over child phases. Add the independent component minima. These are valid lower bounds for every completion with that phase.
All costs are nonnegative, so clipping at the positive deficit preserves the decision. For the unweighted and a selected weighted test, a branch is pruned when either lower bound pays its deficit. A separate phase test with the loss of just the next vertex is also sufficient. The edge scores affect only the choice of a forest.

At depth 16 transmit the phases, weights and two deficits **before** the forest deduction. The [leaf search](../branches/verify.cpp) recomputes forests and can branch on 180 and 210. If a root fails, it prints its first failing pair. The [driver](check.py) sends the entire 16-phase root for another pass, including every child, with the original deficits still valid and the new table available for fresh tests. The main table has 32 references. The extra pass uses a single matrix and the third uses 36 matrices fitted during the experiment at 113. Only a verified inequality can discharge a node.

In the [recorded run](../checks/weights109.txt), 53,824 prefix visits produced 1,427 roots. Eight required a second pass and six required a third. Zero remained. The [basic run](../checks/weights109-old.txt) at $t=0.183100$ had 929 roots and two retries.

## 4. The intermediate primes and a common period

Apply the [higher-power excess argument](../dozen/hinge.md) with its final two profiles, separately. In the first profile the chosen fibre yields $t_1$ first digits and a largest second-digit group of size $u$. In the second it yields first digits alone. If the asserted group sizes could never be found outside a specified exceptional set of earlier coordinates, we can bound the mass of a first hit there by the unconditional mass of that set. We now bound the set where a largest group of a single valuation has small cofactor lcm. This additional charge is taken **once in each profile**.

Let $D$ be the lcm of the $f$ for that group. The number of group members is at least
$$
B_q=\max(106,\lfloor q/10\rfloor+1).
$$
Indeed, the two-level family has more than $21q/100$ members and at least 111 of one valuation. The one-level family has more than $q/5$ and at least 106 members. The $f$ in the group are distinct even divisors of $D$. Write
$$
X_q(D)=\#\{f\mid D:2\mid f,\ 1+qf\text{ prime}\},\qquad
Y_q(D)=\#\{f\mid D:2\mid f,\ 1+q^2 f\text{ prime}\}.
$$
If $D\le14\,414\,400$, then $106\le\tau(D/2)\le432$, so $113\le q<4320$. The [local verifier](local.cpp) enumerates all even $D$ in this range by counting divisors of $D/2$ with a multiples sieve. It finds 45,242 candidates. It sieves the primes up to 17,000,000, sufficient for trial division since $4320^2\cdot14\,414\,400+1<17\,000\,000^2$. For each prime $q$ first screen by trial divisors through 223. Use the resulting upper counts to discard impossible pairs, then perform full trial division on any remaining undecided entries. There are exactly [29 pairs](../checks/weights-local.txt) with $\max(X_q(D),Y_q(D))\ge B_q$. For each pair $Y_q(D)<B_q$ and $D/2\ge4\,000\,000$. Every prime factor of $D$ is at most 19. Factors above 7 occur at most once.

Fix a surviving pair. Two such groups, even if selected on different fibres, have at least $2B_q-X_q(D)$ original moduli in common. Each shared modulus gives a common congruence on the earlier coordinates, since the original moduli are distinct. The verifier checks
$$
X_q(D/p)<2B_q-X_q(D)\quad(p\mid D,\ p\text{ odd}),\qquad
X_q(D/4)<2B_q-X_q(D)\quad(4\mid D).
$$
Hence the lcm of the shared cofactors is divisible by $D/2$. All points producing this pair lie in **one** class modulo $D/2$. The [projection bound](../dozen/middle.md#omitted-classes) gives mass at most
$$
\frac{1.57\cdot1.62\cdot1.70\cdot1.74}{D/2}
<\frac{8}{4\,000\,000}.
$$
Taking the union over pairs costs at most $0.000058$. The [two calculations](../checks/weights109.txt) therefore give

| Profile | Other charges at most | Including small periods | Remaining escape exceeds |
|---|---:|---:|---:|
| Two levels | 0.000380929113257 | 0.000438929113257 | 0.000029840583743 |
| One level | 0.000379743356762 | 0.000437743356762 | 0.000031026340238 |

Both remainders are positive. Thus in each profile some earlier coordinates escaping the previous primes force the claimed family outside all 29 exceptions. Both upper cutoffs for $q$ are composite, so the upper inequalities are strict. This proves the theorem.

## 5. Reproduction and limitation

From the repository root, with Python 3.10+ and a C++17 compiler supporting signed and unsigned 128-bit arithmetic and overflow trapping, run

    python3 -B -m weights.check --rebuild
    python3 -B -m weights.check --basic
    python3 -B -m weights.check --probe113 --rebuild

Omitting `--rebuild` uses the recorded stage and crossing inputs. With the flag the first command verifies all inputs through 109 and the last checks the additional stage at 113. Set `--jobs 2` to limit parallel work. Floating-point iteration selects proposals only. The numbers of visits can change between platforms. Every certificate run must finish with zero unresolved roots.

A local condition alone cannot exclude a cover. For example $D=14\,414\,400$ has exactly 113 even divisors $f$ for which $113f+1$ is prime, with lcm $D$, as seen in the local check. Choose an earlier point $x$. Give each modulus $113f$ the address $x$ modulo $f$ and a different digit modulo 113. This covers the entire fibre over $x\bmod D$ with distinct valid moduli. The cost argument above controls this concentration.

At $P=113$, $t=0.184250$, the [diagnostic](fit.cpp) fixes 18 classes, ending at 63 modulo 180 and 23 modulo 210. The [run](../checks/weights113.txt) has nominal escape $0.0000416148284$ before the remaining deficit. The best reported joint test still has deficit $780816070226431/(100H)$, about $0.000487918315$. The attempted pointwise weight optimization rounds the fitted weights to hundredths and tests nested superlevel sets with the integer verifier. It gives a larger deficit. This only diagnoses the tested inequalities. It gives no obstruction to other weights, other proofs or a cover.
