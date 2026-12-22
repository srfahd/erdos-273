# Two further small classes and a compatible family

**Fahd Afwallah** · [Reproduction and AI disclosure](../README.md)

**Theorem.** A finite covering of the integers with distinct moduli $m=p-1$, $p\ge5$ prime, must contain at least 97 pairwise disjoint classes with the following properties. Their largest prime factor is the same prime $97\le q<2^{36}$, their moduli are less than $10^{135}$, their number exceeds $q/5$, and their congruences reduced modulo $m/q$ have a common solution outside every class of smaller largest prime factor.

The [localization argument](tail.md) proves this from the finite calculation below. In particular 89-smooth covers are impossible. By the [private-point argument](../SMOOTH.md) there is also a prime $q'\ge97$ with at least $q'$ moduli of largest prime $q'$ and the same exact valuation there. The argument does not identify $q'$ with the bounded prime $q$. The existence of any covering remains open.

## 1. Set-up and finite test

Use the [normalization and distortion](../PROOF.md), [split stages](../SMOOTH.md), [six-row comparison](../transport/README.md) and [weighted prefix tests](../adaptive/README.md). Add arbitrary classes for each missing admissible 7-smooth modulus through 10000. Use the same 16 core moduli and period $Q=5040$. Normalize the whole system before applying compression. In the new search there are two more possible choices to fix, first the class modulo 180 and then the class modulo 210. Both divide $Q$.

Take the same multipliers through 73 as in the weighted prefix tests, and $a_p=2.68$, $b_p=2.40$ at $79,83,89$. Use the six-row estimate for the first digit of every prime from 11 through 89. The same enlarged list, cutoffs and integer arithmetic give a raw bound $R<1.179084224$ through 89 before the discounts below. The sum of the first-digit credits $C$ is at least $101831247673279923/10^{18}$. Set $t=0.179085$.

At a prefix write $U$ for the union of the fixed classes modulo $Q$ and $V$ for its complement. Write $M_0$ for the 99 small moduli through 10000 and $M$ for the unplaced members. Use layers $Y_i\subseteq V$ and coefficients $\lambda_i\ge0$ with
$$
 W(x)=\sum_i\lambda_i1_{Y_i}(x)\le 1.
$$
Require in addition $\sum_{i:\,Y_i\cap R_r\ne\emptyset}\lambda_i\le1$ for every row $R_r$ modulo 6. This bound applies after separate compression even when the layers overlap. It includes the earlier row weights. For $m\in M$ and $j\bmod d_m$ with $d_m=\gcd(Q,m)$, put
$$
 G_m(j)=\frac{\sum_{x\equiv j\bmod d_m} W(x)}{\operatorname{lcm}(Q,m)},
 \qquad G_m^*=\max_j G_m(j).
$$
A sufficient test is
$$
 1+t-\sum_{m\in M_0}1/m
 -\frac{\sum_x W(x)}Q+\sum_{m\in M}G_m^*
 -C-J(U)+P(W)-F\le0. \tag{1}
$$
Here $J$ is the scalar survivor discount for later digits only at primes from 11 through 89. $P$ bounds the retained first-digit losses for the chosen layer decomposition of $W$, and $F$ is a lower bound for the excess in the small-class estimate, including any penalties for choosing phases that miss the maxima.

Indeed, start with the initial weighted mass $\sum_x W(x)/Q$. In the raw sum replace each small-class contribution through 10000 by zero for placed classes and by its weighted maximum for unplaced ones. These maxima are exact by CRT. For small classes beyond the cutoff use the original unweighted upper bound. In the later-digit terms keep the unweighted comparison outside $U$ since $W\le1_V$. For retained first digits replace the unweighted credit by the new payment. For unretained first-digit states the row budget bounds their prices by $1/6$ per row. With the notation of Section 2 their charge is at most $(L+2L_A)/6$, whose expectation over all states equals the undiscounted first-digit scalar expectation by the [six-row identity](../transport/README.md#3-reusing-the-infinite-scalar-estimate). Thus (1) leaves weighted surviving mass at least $1+t-R$ before charging any larger primes. The unweighted scalar alternative from the previous search remains available separately with its own unweighted forest.

## 2. First digits and transfers

Apply the row comparison to each indicator $1_{Y_i}$ separately. Within each residue $r\bmod 6$, compress it in the order of the [six-row argument](../transport/README.md). That argument needs only an indicator on the uniform coordinates. Each earlier digit requirement is sent to zero while the ones of the indicator move to the first positions. Thus in state $T=u$ the resulting list of active terms is the same for every layer, and the original row address of a class must be respected in all layers. For $g=\gcd(u,840)$ add the compressed counts on row $r$ at index $g$ with coefficients $\lambda_i$, and divide by $D_g$, the size of that index across all rows. Call the result $v_{g,r}$. It is at most $1/6$ since the sum of coefficients meeting any given row is at most one in our tests. Only the combined prices enter the payment. There is no assumption that the compressed indicators are disjoint.

For prime $q$ write $a=a_q$. The active terms are $2iq$ with $3\nmid i$ (type A, selecting a parity), and $6iq$ (type B, selecting a row), with $i\mid u$ and subject to the same enlarged eligibility test as before. Let $A,B$ denote the respective counts divided by $q$. Put $L=g_a(A+B)$, $L_A=g_a(A)$, with $g_a(z)=(1-a+az)_+$. The original payments give type A a total $L_A$ and type B a total $L-L_A$, each term having capacity $a/q$. Fill each list in increasing order of $i$.

**Transfer rule.** In each state and each row independently, redistribute the type B payments among active type B terms, preserving their total and keeping every payment in $[0,a/q]$. To verify the inequality in a row, remove terms of total input $z$ which have other addresses or are absent. The remaining payment is at least $\max(0,L-az)\ge g_a(A+B-z)$. The inequality is pointwise in the row, so different rows may use different allocations.

Multiply by $\Pr(T=u)v_{g,r}$ and sum. For a type B label the upper charge is the maximum over six rows of the resulting column. For a type A label take the larger of the two parity sums. In both cases maximize **after** accumulating over states because the address of the actual class is common. For terms not tracked by individual label one may split the label by index and maximize each piece separately. Terms at just one index with the same address type may be pooled before transfers because their original price vectors are proportional.

The [prefix transfers](transfers.py) use $u\le840$, $q\le23$ and the original individually tracked B labels supported on multiple indices. At depths 12 through 16 they improve the best of the eleven nonconstant row weights before the child test. Removing a known extra cost of a specified next phase remains valid since the parental inequality applies to every completion. The [leaf transfers](expand.py) start over with the original tables, using $u\le6000$, $q\le37$ and $i\le700$. They can separate contributions of a cofactor from a previously pooled label and synchronize decreases across tied maxima. Both routines stop transfers at the available capacity. No optimality claim is needed.

### Integer implementation

Take $H=10^6\operatorname{lcm}(Q,M_0)=16003008000000000$, with the lcm taken over the moduli, and measure costs in units of $1/(100H)$. Let $w/10^{18}$ be the downward probability for the even state $2u$ in the stage program. It is a lower bound for $\Pr(T=u)/2$. For a payment of $k/(100q)$ use
$$
 b=\left\lfloor\frac{2wH}{10^{18}D_g\,100q}\right\rfloor .
$$
For each row multiply by the combined compressed count in hundredths. Before this multiplication the safe movable amount is $bk$, and the available capacity for receiving is $b(100a-k)$. These are lower bounds from the actual state. The original upper estimate is reduced only by what has actually been moved. A transfer of a weighted amount can be realized by dividing by the positive state price, and zero prices permit no move.

For a term in a pool the leaf calculation first takes its movable portion out of the pool and gives it to a separate column for $(q,i)$. The residual stays nonnegative and proportional to the count vector at the original index. Its maximum can be charged independently, even if the split parts came from the same modulus. The separate column is common to all its extracted portions. Labels already tracked across indices keep their original columns. The [code](expanded.hpp) processes each state once. For a fixed row a term can send at most its initial movable portion and receive at most its initial free capacity. Even if both occur, the final payment stays within the permitted interval. The leaf test recalculates the total of the column maxima and checks its change. Its cache uses the entire vector of compressed counts.

All stage arithmetic follows the [split calculation](../SMOOTH.md) with $q\le89$. The combined numerator before multiplication by the point mass is at most $(8900+268)268\cdot3\cdot10^{12}<7.4\cdot10^{18}$. There are at most $23+\lfloor\log_2(4\cdot10^{11})\rfloor<64$ downward probability roundings. The credit rounds down and the original payment rates round up as in the six-row calculation. The [second payment computation](../adaptive/replay_pay.cpp) enumerates retained states in reverse prime order at scale $10^{24}$.

## 3. Conditioning a forest

Use any forest on the remaining small moduli, with edges restricted by $\gcd(m,n)\mid Q$. At vertex $m$ charge $G_m^*-G_m(j)$ for phase $j$ and on an edge charge
$$
 \frac{\sum_{x\equiv j\bmod d_m,\ x\equiv k\bmod d_n}W(x)}
 {\operatorname{lcm}(Q,m,n)} .
$$
CRT gives the exact intersection since compatibility is determined by the two projections. At a point hit by $h>0$ classes the induced forest has at most $h-1$ edges. Thus the total charge is a valid $F$ for the given phases in (1). The minimum over phases is valid for every completion.

Compute the minimum by summing the child minima conditional on each parent phase, including the edge to that child. Root the component containing 180 at that modulus. This gives a separate bound at every phase of 180 after adding the minima for the other components. A phase may be discarded if any tested weight certifies it. For each phase left open place the actual class, remove 180 from the unplaced list, shrink $V$ and recompute all costs. Repeat with 210. No forest saving from the parent is carried to its children. The procedure loses no phases because both moduli divide $Q$.

The [verifier](verify.cpp) selects edges in decreasing order of the minimum of the two vertex charges plus their intersection, skipping cycles. This score selects a forest only. The scores are not added as discounts. Some quick tests restrict the edges to the first 15 or 25 vertices, retaining all vertex maxima. The other tests allow all the remaining vertices. In the program a layer cut deletes the least populated nonempty residue class of a specified modulus from part of one row. All choices of coefficients, layers and cuts are explicit and each layer is checked for containment and the row budget.

## 4. Verification

From the repository root, with Python 3.10+ and a C++17 compiler supporting signed 128-bit integers, run

    python3 -B -m branches.check

The program enables overflow trapping and checks assertions. It partitions the normal-form tree at depth 10 into twelve disjoint parts by visit number and uses temporary files. Visits above that split are counted in each run. The table shows the [combined results](../checks/branches.txt).

| Stage | Tested | Requiring another branch |
|---|---:|---:|
| Full 16-class prefixes left after earlier tests | 855,282 | 466 |
| Remaining phases of 180 | 6,162 | 240 |
| Remaining phases of 210 | 2,720 | 0 |

This proves the required prefix bound for all placements. See [the two tail estimates](tail.md) for what follows when larger primes are allowed.


## 5. Where this test stops

Run the following separate diagnostic on one normalized prefix, with one more prime stage.

    python3 -B -m branches.probe97

It restricts a temporary copy of the search to the specified first 16 phases, keeping all pruning tests. It then prints the first unresolved extension of that prefix. In the core order followed by 180 and 210 the [result](../checks/probe97.txt) is

    0 1 1 6 2 3 5 2 17 47 1 21 23 14 101 81 15 53

With the unchanged list of tests and the threshold $0.180755$, the best deficit at this extension is $22822561807037/38102400000000000$, about $0.00059898$. The upward rounding of the raw bound leaves less than $0.000000518$ to recover. Thus changing only that rounding cannot certify this placement. This is a limitation of the particular inequalities and choices of weights. The prefix provides no construction of a cover.
