# Large families above a 113-smooth prefix in Erdős problem 273

**Fahd Afwallah** · 22 December 2026 · [AI assistance and review status](../README.md#attribution-and-review-status)

## Theorem

Suppose a finite set of congruences covers the integers with pairwise distinct moduli $m=p-1$, where $p\ge5$ is prime. Write $q=P^+(m)$, $e=\nu_q(m)$ and $f=m/q^e$.

In the table each row guarantees a family of the given size or larger. Within each family the original classes are pairwise disjoint and have the same $q$. On reducing each modulus to $m/q$, the classes have a common point avoiding every original class with smaller largest prime factor. The different rows need not give the same prime or classes.

| Size | Largest prime | Moduli | Valuations | Further restriction |
|---:|---|---|---|---|
| 127 | $127\le q<5\cdot 10^{11}$ | $m<10^{160}$ | 1 or 2 | More than $21q/100$ members, at least 125 of one valuation |
| 118 | $127\le q<10^9$ | $m<10^{100}$ | 1 | More than $q/5$ members |
| 106 | $127\le q<10^{10}$ | $m<10^{130}$ | 1 | More than $q/5$ members |

In each case the lcm of the $f$ for the most frequent valuation exceeds **14,414,400**. In the first row at least **127** share a valuation unless both valuations occur at least **121** times and the total is at least **247**. In this alternative $q<1134$ and both groups satisfy the lcm condition.

The last row must occur many times.

* The intersections of the reduced classes within these families give at least [**2,130 distinct arithmetic progressions**](centres.md) pairwise incomparable under inclusion, even when forgetting $q$.
* We can also choose [**760 families**](packing.md) so that each has at least eleven original classes absent from any given other one. There is no assertion that these families are mutually disjoint.

In particular no 113-smooth cover exists. Applying the [private-point argument](../SMOOTH.md#5-a-common-largest-prime-power) also forces at least $r$ classes of the same largest prime factor $r$ and the same exact valuation for some $r\ge127$, without the upper bounds. The [existence question](https://www.erdosproblems.com/273) remains open.

## 1. Uniform escape through 113

We use the [weighted prefix inequality and exhaustive normalized search](../weights/README.md) with $P=113$ and the same split measure, extending $(a_p,b_p)=(2.68,2.40)$ through 113. As before, include all 99 admissible 7-smooth moduli through 10000, inserting arbitrary addresses for any absent ones. The added classes cannot be among the families and avoidance transfers to the original system. The normalization permutes initial digit segments and preserves all required congruences, including those after reduction, since $m/q$ is still even. It also preserves equality, inclusion and intersections of the reduced classes. We may work throughout on a normalized representative.

Use the earlier data through 109, the [additional stage](../weights/stage113.txt) and its [first crossings](../weights/cross113.txt). The [crossing calculation](../dozen/README.md#2-first-crossings) has 385,814,874 nodes at 113. It tests numbers at most $113\cdot109\cdot4\cdot10^{11}+1<2^{53}$. There are at most $29+\lfloor\log_2(4\cdot10^{11})\rfloor+1<70$ probability floors per path.
At this stage use $113^3=1\,442\,897$, the greatest power at most $10^8$, in the [split numerator bound](../SMOOTH.md#2-finite-arithmetic-with-infinite-powers). It gives $(11300+268)268\cdot30000\cdot113^3<2^{63}$. The [stage replay](../weights/pay113.txt) checks the finite payments.

The raw upper bound is $R<1.190431494224962$ and the crossing deduction is $\Delta=0.006223109053359763$. At $t=0.184600$, the tests below certify
$$
\Pr(\text{escape through }113)\ge1+t-R+\Delta>0.000391614828.
$$

### Additional small-prime moduli

All 7-smooth eligible moduli $m>10000$ were paid at full density in the [bound 1.066208](../triples/check.py). Fix a test weight $W\in[0,1]$ supported on the survivors modulo $Q=5040$, in hundredths. Put $d=\gcd(m,Q)$ and $P_d=\max_r\sum_{x\equiv r\bmod d}100W(x)$ on this grid. The contribution of a single class is at most $dP_d/(100Qm)$, by the Chinese remainder theorem. Thus for the 396 such moduli with $10000<m\le10^7$ the [extra deduction](smooth.hpp), in units of $1/(100H)$ with $H=16003008000000000$, is
$$
\sum_{d\mid Q}
\left\lfloor \frac{100Q-dP_d}{Q}
\sum_{m:\gcd(m,Q)=d}\lfloor H/m\rfloor\right\rfloor .
$$
Here the inner sum is restricted to that list. The same bound holds for an absent class since its charge is zero. On the [18 fixed phases](../weights/fit.cpp) at the original $t=0.184250$, this alone changes the signed deficit from $780816070226431$ to $-103839136604808$ in these units. This is the value in the recorded run. The [controlled comparison](review.md) also reproduces the reviewer's $-103839136606074$ by changing floating-point contraction in the payment proposals. Both values close the fixed example.

### Conditional union bound at depth 18

There remain 81 moduli from the list of 99. A projected phase specifies one residue modulo $d$. Conditional on a compatible $x\bmod Q$, the class occupies a fraction $1/b$ where $b=m/d$. Keep the individual maxima for mixed $b$ with at least two prime factors. For $b=1$ the class covers the entire fibre at $x$. For $b=p^i>1$ it depends only on the extra digits at $p$.

Given the assigned projected phases, let $s_p(x)$ be the sum of $1/b$ on each such prime axis at $x$. Unless an assigned $b=1$ class has covered $x$, the conditional union of assigned classes on these axes is bounded above by
$$
U(x)=1-\prod_{p\le7}(1-s_p(x))_+.
$$
This follows by independence across axes and the union bound on each axis. Set $U(x)=1$ on a full hit. The increase of **this upper bound** from one more assignment is at most $1/b$ times the product of the other positive parts, or all the positive parts for $b=1$, and zero on a full hit. The bound on the increase can only decrease as more phases are assigned.

The [search](conditional.hpp) starts from the deficit **before** the forest deduction. Use the incremental bounds for assigned vertices in their chosen order. For each unassigned vertex use its greatest possible incremental bound in the current state, maximizing the weighted sum over projected phases. This dominates every completion by telescoping the increases of $U$. In branching on one vertex we may immediately discard any phase for which replacing that maximum by its phase-specific bound closes the deficit. All other phases must close recursively. A node limit or running out of branching choices leaves an unresolved branch. The method is an alternative to the forest deduction on these vertices.

The per-axis denominators divide $32,81,25,49$ respectively for the pure powers tested. Their product $3\,175\,200$ divides $H/Q$. The code verifies exact divisibility and that the replacement charges never exceed the individual maxima. The [full run](../checks/cut113.txt) visited 75,490 prefix nodes and sent 4,589 roots to the first pass with the [main references](../dozen/refs.txt). All 31 unresolved roots were retried from depth 16 with the [fitted references](../weights/fitted.txt) and the extra conditional test available after fixing 180 and 210. None remained. Reference weights affect the search, and only the integer inequalities certify a branch.

## 2. Simultaneous accounting above 113

We apply the [excess and first-hit argument](../dozen/hinge.md) in three separate profiles. Here $d$ is the number of valuation levels used for the conclusion. Retain all $m<10^l$ at $127\le q\le X$. Choose
$$
\theta_q=\begin{cases}
\max(k/q,1/5)&d=1,\\
1-\min((q-124)^2,(q-126)(q-120),79q^2/100)/q^2&d=2 .
\end{cases}
$$
Through $B$ put $\delta_q=(1-\theta_q)x_q/100$ and $c_q=1/(1-\theta_q-\delta_q)$.

* For $d=1$, $B=700$. Use $x_q=39,42,45,48,51$ on the intervals starting at $127,138,180,250,400$ respectively. Above $B$ through $X$ use $c=2$ for blocks beginning below 2400 and $13/10$ afterwards.
* For $d=2$, $B=1250$. Use $x_q=57,35,25,14,6,2$ starting at $127,131,132,140,200,300$ respectively. Above $B$ through $X$ use $c=127/100$.

Here $\theta_q$ reaches its constant floor by $B+1$ and remains there by monotonicity. Above $B$ through $X$ put $\delta_q=1-1/c_q-\theta_q>0$. Above $X$ use multiplier 2 on all classes. Each prime uses a single distortion on all retained classes, with conditional covered mass $g_c(\alpha)=(1-c+c\alpha)_+$ at covered fraction $\alpha$. Earlier-coordinate constraints at intermediate primes therefore have tails bounded by $\min(1,c_p/p^i)$ for $i$ prescribed digits.

On an earlier fibre let $\alpha_{\le d}$ be the fraction hit by retained classes of valuation at most $d$. When $\alpha_{\le d}\le\theta_q$, the retained hits have conditional mass at most $c_q(\beta-\delta_q)_+$, with $\beta$ the sum of $q^{-e}$ over active retained classes of larger valuation. We may drop the earlier escape indicator in charging this nonnegative bound. We also pay all intermediate omissions and the entire tail above $X$. Every point escaping the prefix has a first hit if a cover exists. Consequently the prefix escape less these charges bounds from below the mass with a retained first hit on a fibre satisfying $\alpha_{\le d}>\theta_q$ and escaping every earlier prime. Ties with an omitted class can be assigned to omissions.

### Two refinements of the tail estimate

Use the [block, first-moment and Rankin bounds](../dozen/middle.md) and [higher-power charges](../dozen/hinge.md) with Rankin denominator 6. The [calculation](tail.py) uses the following refinements.

1. In the average over divisors, take the component at 17 separately. For a state of exponent $t$, one of the $t+1$ divisor choices has exponent zero. In that case $1+ub$ must also be nonzero modulo 17, for the chosen 13-smooth cofactor $b$ and some unit $u$. All screened final numbers exceed 17.
   Maximize the integrated hinge over the old phase and all 16 units before interpolation, as in the [extra sieve phase](../reduction/tail/phase.md). The [verifier](wheel17.cpp) uses the same 100,907 states through $10^{12}$ and pointwise ceiling weights at scale $10^{18}$. Counts are at most 3600. The unscreened first moment is below 3 by the product formula. Even twice the maximum integrated hinge is below $6\cdot10^{18}+2\cdot100907\cdot3600<2^{63}$. The final running sum can add at most the scaled probability plus the rounding count. For $t<21$ add one new and $t$ old first-moment columns with the usual shift for $t+1$ and the state probability. Use the old overflow beyond that. This is the same Jensen average, since the divisor selection is independent of the 13-smooth state.

2. For the infinite tail retain just the original sieve through 13. On 13-smooth states through $10^{12}$ subtract a lower bound for the unscreened third moment from its full upper bound, then add an upper bound for the screened third moment. The same integrated upper curve applies by
$$
y^3=6\int_0^\infty t(y-t)_+\,dt.
$$
   In the positive-part decomposition this amounts to multiplying the mass at each knot by its cube. Outside the retained states keep the raw third moment. All later multiplicative bounds and the geometric sum beyond $10^{12}$ are unchanged.

The four fees for $X<q\le10^{12}$, $q>10^{12}$, omissions $m\ge10^l$ at intermediate primes and the excess from $e>d$ are evaluated with integer and rational arithmetic. The following totals are rounded up. Each row makes a **separate** comparison with the same prefix escape.

| $d$ | $k$ | $X$ | $l$ | Total charge at most |
|---:|---:|---:|---:|---:|
| 2 | 124 | $5\cdot10^{11}$ | 160 | 0.000390003188480 |
| 1 | 117 | $10^9$ | 100 | 0.000387896821721 |
| 1 | 105 | $10^{10}$ | 130 | 0.000079232326405 |

## 3. Reading the fibres

For $d=1$ the good fibres have more than $\max(k,q/5)$ covered first digits of valuation one. Take one representative per such digit. After division by $q$ they agree on the earlier coordinates. For $k=105$ the [counting](centres.md) and [separation](packing.md) arguments use the positive mass of all these fibres.

For $d=2$ take $t$ representatives of distinct first digits of valuation one, one for each such digit. On every remaining first digit take a representative per covered second digit of valuation two. Write $n_2$ for the total number so obtained on all remaining branches and $u$ for the greatest number on a single branch, with $u=0$ if $t=q$. The $t+u$ representatives using that branch are disjoint and agree after dividing the moduli by $q$, since the remaining first digit can be set to the chosen one. If $t=q$ any first digit works. We have
$$
(q-t)(q-u)\le q(q-t)-n_2<\min((q-124)^2,(q-126)(q-120),79q^2/100).
$$
Hence $\max(t,u)\ge125$ and $t+u>21q/100$.

Suppose $t,u\le126$. Put $v=q-126$, $a=126-t$ and $b=126-u$. Then
$$
v^2+v(a+b)+ab<\min(v(v+6),(v+2)^2).
$$
Thus $a+b\le5$, improving to $a+b\le4$ when $v\ge5$. Both groups have at least 121 members and together at least 247. For $q\ge131$ these become 122 and 248. Also $(q-126)^2<79q^2/100$ implies $q<1134$. In this case with neither valuation reaching 127, and indeed whenever $t\le126$, we get
$$
n_2>\max(120(q-126),122q-15376).
$$
For $q\ge131$ this yields at least 607 valuation-two classes on the same fibre, pairwise disjoint and agreeing after dividing their moduli by $q^2$.

To check the lcm restriction use the [local enumeration](../weights/README.md#4-the-intermediate-primes-and-a-common-period). If $D\le14\,414\,400$ and at least $\max(106,1+\lfloor q/10\rfloor)$ members have one valuation and cofactor lcm $D$, the [list](../checks/weights-local.txt) applies. It allows at most 118 such members. This excludes the more frequent valuation in the two-level family since it has at least 125 members and more than $21q/200$. It also excludes both groups in the alternative since $q<1134$.

At $k=117$ only $(q,D)=(541,14\,414\,400)$ could occur with a small period. There are exactly 118 possible cofactors at that pair. Each group would use all of them, so the common point is fixed modulo $D$. Since $D=2^6 3^2 5^2\cdot7\cdot11\cdot13$, the entire additional charge is at most $1.57\cdot1.62/D<0.000000176448552$. Adding this to $0.000387896821721$ still leaves positive mass. This proves the second row. The [period argument for the last row](centres.md) includes its own small-period charge.

## 4. Verification and limitations

Run from the root with Python 3.10+ and a C++17 compiler supporting 128-bit integers and signed overflow trapping.

    python3 -B -m cut.check --rebuild

Omitting `--rebuild` uses the recorded stages and crossings. Use `--jobs 2` to reduce concurrency during tariff generation and root testing. The [driver](check.py) checks the prefix, all three profiles, the periods and the separation bound. The [log](../checks/cut113.txt) ends in `PASS`. The [separate rebuild](../checks/cut-stages.txt) checked levels 4 through 28 in parallel with level 29 and compared the regenerated data with the recorded inputs. The stage generation is memory intensive. Keep assertions enabled.

The [scalar diagnostic](scalar.md) and a [fixed assignment at 181](rigidity.md) describe two limitations. In particular the bound on mass escaping through 113 is insufficient for either indicated relaxation. The proof still allows the large families found here to occur. It neither constructs a cover nor rules out all such families.
