# First crossings and twelve rows in Erdős problem 273

**Fahd Afwallah** · Partial result · 22 December 2026 · [AI disclosure and sources](../README.md)

## Result

Suppose finitely many congruence classes with pairwise distinct moduli $m=p-1$, $p\ge5$ prime, cover the integers. **Each row** of the following table guarantees a family of pairwise disjoint classes in the cover. The two families may differ.

| Minimum size $s$ | Common largest prime factor $q$ | Every modulus | Exact valuation at $q$ |
|---:|---|---|---|
| 107 | $107\le q<10^7$ | $m<10^{62}$ | 1, 2 or 3 |
| 109 | $109\le q<4\cdot10^7$ | $m<10^{72}$ | 1, 2 or 3 |

Within each family at least **51** classes have the same exact valuation. The family has more than $q/5$ members. On replacing each modulus by $m/q$ their congruences have a common solution outside every original class with smaller largest prime factor. More precisely, writing $h_i$ for the number of family members of exact valuation $i$,
$$
\prod_{i=1}^3(1-h_i/q)<\min\{1-(s-1)/q,\,4/5,\,(1-50/q)^3\}.
$$

In particular no 107-smooth cover exists. The [private-point argument](../SMOOTH.md#5-a-common-largest-prime-power) also supplies a possibly different prime $q'\ge109$ and $q'$ classes of the same largest prime factor $q'$ and the same exact valuation there. There is no upper bound asserted here for $q'$.

The existence question remains open. The estimates below force a positive contribution from the indicated intermediate range in any cover. They do not exclude such contributions.

## 1. Uniform surviving mass

Use the [normalization and digit comparison](../PROOF.md), [split stages](../SMOOTH.md), and [weighted prefix and forest inequality (1)](../branches/README.md). As there, insert arbitrary classes for missing admissible 7-smooth moduli through 10000. They can only reduce the escaping mass. The normalizations permute digits bijectively and preserve agreement on every initial segment. Thus the statements about reduced congruences, intersections and avoidance transfer back to the original system. The inserted classes cannot belong to either family.

Write $P$ for the last prime of the prefix. Use the same split multipliers as in the earlier computation through 89, continuing $(a_p,b_p)=(2.68,2.40)$ for $89<p\le P$. There is one probability measure for the prefix, with the early coordinates uniform through 7. A successful weighted inequality gives a lower bound for the unweighted escaping mass because every test weight is between zero and one. For clarity, write $R$ for the raw sum before the new corrections, $\Delta$ for the first-crossing correction in §2 and $t$ for the required discount from the prefix search. The test in [the earlier note](../branches/README.md#1-set-up-and-finite-test) gives the bound
$$
\Pr(\text{no hit through }P)\ \ge\ 1+t-R+\Delta.
$$
Indeed, the test bounds the cost of the unfixed small classes by their weighted maxima minus a forest correction, credits the scalar comparison for the covered part of the grid, and replaces retained first-digit costs by upper bounds for the same weighted layers. The first-crossing discount strengthens the starting scalar upper bound. The two computations use these parameters.

| $P$ | Upper bound on $R$ | $\Delta$ | $t$ | Strict lower bound on escape |
|---:|---:|---:|---:|---:|
| 103 | 1.184381082417476 | 0.003677722016780581 | 0.181300 | 0.000596639599 |
| 107 | 1.186301139983689 | 0.004427724735187587 | 0.181930 | 0.000056584751 |

## 2. First crossings

At a prime $29\le q\le P$, let $T$ be the independent valuation product on earlier primes. Its exponent at $p$ has tails $a_p/p$ at 1 and $a_pb_p/p^e$ at $e\ge2$. Put $N=4\cdot10^{11}$. Starting from 2, append factors in nondecreasing prime order. At a node $f\le N$ append each prime from $P^+(f)$ through the prime preceding $q$, inclusive. Stop on crossing $N$. The nodes form the set
$$
D=\{n\text{ even}: P^+(n)<q,\ n/P^+(n)\le N\}.
$$
Every even divisor of a member belongs to $D$. For a crossing $n=fr$, any divisor exceeding $N$ must retain the largest factor $r$ and after division by $r$ divides $f$.

Use the following enlarged list for the first digit throughout the comparison. Keep every even cofactor $d$ supported on earlier primes unless $d\in D$ and $1+dq$ fails the compositeness screen of [the stage program](../adaptive/stages.cpp). The screen rejects only on a proper prime divisor through 127 or failure of Fermat's congruence to base 2. At smaller $q$ keep the earlier list. Let $X(n)$ count retained divisors of $n$ and put $a=a_q$. Then
$$
g_a(X(T)/q)=aX(T)/q-\min\{aX(T)/q,a-1\}.
$$
The old raw sum charged the first moment on all cofactors apart from rejections up to $N$. It used the minimum only for $T\le N$. Two further deductions follow from the identity.

1. For a rejected crossing $n$ deduct $(a/q)\Pr(n\mid T)$ from the first moment.
2. On the event $E_n$ that the first crossing of the ordered factors of $T$ occurs at $n$, deduct $\Pr(E_n)\min\{aX(n)/q,a-1\}$ for the minimum. Here $n\mid T$ and the events for distinct crossings are disjoint.

The first deduction concerns individual divisors and the second concerns states. Their sum over all crossings and stages, rounded down, is $\Delta$. The finite scalar grid credits on $T\le N$ are unchanged. Likewise every retained row state at bound $M$ uses only cofactors at most the row modulus times $M$, at most $N$.

### Recomputing the correction

[The crossing program](cross.cpp) stores the tree in preorder. At each node the initial value is the indicator that the node itself is retained. Add the value at $n$ to that at $np$ along every prime edge within $D$. To see the order used in the code, factor $n=fs$ at $p$, with all primes in $f$ at most $p$ and all primes in $s$ greater. In the step for the child $fp$ of $f$, the direct addition handles $s=1$. The paired subtrees in `merge_at` handle every larger suffix $s$ by matching the same ordered list after $f$ and $fp$. Each destination has a source by divisor closure. Since the children of a nonleaf run consecutively from its last factor to the final prime, matching subtrees in order gives exactly those pairs.

Each edge occurs once. For consecutive edges $n\to np\to npr$ the second addition occurs later exactly when $p\le r$. In that case it occurs inside the subtree of $fp$ after the step just described. For $r<p$ it occurs at a prefix of $f$ with the smaller child $r$ processed earlier. Therefore each even divisor contributes by exactly one chronological path, with the quotient factored in increasing order allowing repetitions. This proves that the stored value is $X(n)$.

In the probability traversal start with both masses $1/2$ at 2. At $f$ keep the probability that the ordered list begins with $f$, and separately $\Pr(f\mid T)$. When considering a next prime $r$, the conditional probability of adding it is $a_r/r$ if new, $b_r/r$ if already present once and $1/r$ otherwise. Multiply both masses by this probability to obtain the child's masses. For the ordered list, carry the complementary probability forward to the next possible prime. The divisibility mass does not exclude other primes. All products round down at scale $10^{24}$, and the final two charges per stage round down at $10^{18}$. The finite and crossing probabilities sum to $1/2$ before rounding, checked with allowance for the integer losses.

All numbers screened by `cross.cpp` are below $2^{53}$ even in the diagnostic through 109. The crossing program squares in Montgomery form with radix $2^{64}$. Six Newton doublings starting with the inverse modulo 2 give the odd modulus inverse modulo the radix. Adding the chosen multiple of the modulus makes the square divisible by the radix, with numerator below $2^{118}$. The quotient is below twice the modulus. The unsigned low-word products intentionally use arithmetic modulo the radix. Every crossing count is bounded by the total number of nodes at that stage, below $332\cdot10^6$. The minimum and the sums use wide integers. At most $28+\lfloor\log_2 N\rfloor+1<70$ probability floors occur on one path. For the stage program the corresponding upper allowances on the row probabilities are 64 through 103 and 72 thereafter. The bound for the combined signed numerator in the split calculation is $(10900+268)268\cdot3\cdot10^{12}<9\cdot10^{18}$.

## 3. Covering all placements

[The prefix search](prefix.cpp) uses the same sixteen moduli, canonical residues and period $Q=5040$ as [the weighted search](../adaptive/README.md). Every unplaced small modulus contributes its maximum. Starting at depth 12 use the forest estimate on just the remaining core and the first 36 other vertices, rooting at the next core vertex when there is one. An edge corresponds to a pair with common divisor dividing $Q$. At any point at most $h-1$ forest edges can join the $h>0$ classes hitting it. Thus the sum of their weighted intersections is a valid deduction. The dynamic program adds this cost to the losses from failing to attain the individual maxima. It may discard vertex losses already at least the deficit and truncate subtree costs there, since all terms are nonnegative. It uses the conditional minimum at each next phase separately. A parent bound can remove a branch but no deduction is carried into a fresh computation.

The search tests the scalar estimate and the six-row estimates, with [transfers](../branches/README.md#2-first-digits-and-transfers) for states through 6000, primes through 37, and indices through 700. Its cache key contains every one of the $32\cdot6$ compressed counts. Each count fits in a byte as verified on the full grid. At depth 16 the two reported deficits exclude the conditional forest.

[The verifier](../branches/verify.cpp) then tries the original layers and forests as well as a [new calculation on six and twelve rows](rows.md). In this alternative recompute the first digits for primes from 11 through 37, leaving later digits and larger primes unchanged. [The integration](combined.hpp) cancels the old first-digit credit, uses the credit and payment for the original six-row labels above 37, and takes the smaller verified payment less credit for each replaced prime. There is no transfer of any old first-digit payment in this alternative. The tariff parameters are $M=20\,000\,000\,000$, $J=40000$, $K=1800$ and 60 iteration steps. The first 28 or all 32 matrices of [the reference file](refs.txt) are used respectively. A previously successful choice suggests a layer to try. All costs are recomputed for the actual test. Discarding a phase of 180 or 210 requires a valid bound for that phase, as in [the conditioning argument](../branches/README.md#3-conditioning-a-forest).

| $P$ | Visits including repeated work above the partition | Full prefixes tested | Requiring 180 | Phases of 180 tested | Requiring 210 | Unresolved |
|---:|---:|---:|---:|---:|---:|---:|
| 103 | 1,021,684 | 82,596 | 0 | 0 | 0 | 0 |
| 107 | 1,355,704 | 165,841 | 96 | 752 | 0 | 0 |

## 4. From escape to the two families

Apply [the localization argument](middle.md) separately to each row. This extends the distortion after $P$ using the stated threshold at each prime, preserving the prefix marginal. The total cost of the exterior and the omitted intermediate moduli is at most the following [verified amounts](../checks/dozen_middle.txt).

| $P$ | Prime cutoff $X$ | Modulus cutoff | Rankin parameter $j$ | Cost | Remaining mass exceeds |
|---:|---:|---:|---:|---:|---:|
| 103 | $10^7$ | $10^{62}$ | 5 | 0.000592656363788 | 0.000003983235 |
| 107 | $4\cdot10^7$ | $10^{72}$ | 6 | 0.000054922074893 | 0.000001662676 |

Both remainders are positive. In a cover, some earlier coordinates escaping the smaller primes must yield a hit fraction strictly above the threshold at an intermediate prime. The product inequality and all assertions follow by the path argument in [the same note](middle.md). The bound on $q$ is strict since each $X$ is composite.

## 5. Reproduction and limits

Run from the root with Python 3.10+ and a C++17 compiler supporting signed and unsigned 128-bit integers and overflow trapping.

```sh
python3 -B -m dozen.check --limit 107 --rebuild
python3 -B -m dozen.check --limit 103
python3 -B -m dozen.check --limit 97
python3 -B -m dozen.check --limit 109
```

The first command rebuilds [the stage tables](stages.txt), [the crossing counts](cross.txt) and [the reverse-order payment check](../checks/dozen_pay.txt) and compares them exactly. Omit `--rebuild` to use these files directly. The first two commands regenerate the tariffs and check the whole search and the exterior. Use `--jobs 2` to limit parallel verification. Results are in the [107 log](../checks/dozen107.txt) and [103 log](../checks/dozen103.txt). Branch counts can depend on the ordering of equally scored edges and on which integer tariffs are proposed by floating-point iteration. The verifier requires zero unresolved branches.

The other commands are single-branch diagnostics. At 97 the [previously open phases](../checks/probe97.txt) had deficit 0.000598979639. With exactly the old scalar bound and the old target, the [new test](../checks/dozen97.txt) gives surplus 0.000322671569 with twelve rows alone and 0.002146997905 with optimized six rows alone. These figures compare the two choices for the replaced primes only.

At 109 the [diagnostic](../checks/dozen109.txt) restricts the search to one given path, preserving its pruning tests. At $t=0.183100$ the first-crossing calculation gives slack 0.0000687696973 before charging a residual deficit. The chosen phases 155 modulo 180 and 3 modulo 210 leave a deficit of about 0.000622063296. Even on additionally fixing 14 modulo 240 and 13 modulo 280, the direct twenty-class test using all 32 references leaves about 0.000291638176. These are failures of specified inequalities. They imply neither a lower bound for all possible proofs nor an example of a cover.
