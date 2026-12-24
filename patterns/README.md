# Sharp counts for the admissible divisors of 5040

**Fahd AfwAllah** · 24 December 2026 · [Attribution and review status](../README.md#attribution-and-review-status)

Take any subset of the divisors $m$ of 5040 for which $m+1$ is a prime at least 5. Choose one residue class for each selected modulus. In a period of 5040 let $G$ count the integers missed by all these classes and $S$ those covered exactly once. In a period of 720 let $f,s$ be the analogous numbers using only the selected classes among $4,6,10,12,16,18$.

**Theorem.** The following bounds on $G$ are sharp.

| Condition | Minimum $G$ |
|---|---:|
| All six present and $(f,s)=(248,427)$ | 871 |
| All six present and $(f,s)=(247,429)$ | 888 |
| All six present and $(f,s)=(250,423)$ | 892 |
| All cases outside these three | 900 |
| $s=375$ | 1,017 |
| Residues $0,1,0,3,3,5,17,9$ at $4,6,10,12,16,18,36,72$, respectively | 1,042 |

The last two rows refine the fourth row. With all 25 moduli present, the sharp maximum of $S$ is **3,577**. Allowing omissions, it is **3,783**. One maximizer omits $10,42,70$.

Consequently any cover in [Erdős problem 273](https://www.erdosproblems.com/273) must cover at least 871 entire residue classes modulo 5040 using moduli which do not divide 5040. With fewer than 900 such gaps left by the divisors, all six initial moduli must be present. Each of the three possible pairs in this range determines a unique labelled intersection graph on the six classes.

## Relation to Sergio Perez's submission

The [submission and review](https://erdosproblemaday.com/submission/zpcdyk) give the sharp bounds $f\ge247$ and $s\le429$ with all six present. The last row above uses the representative discussed in Note 25 of the [case list](https://github.com/sergiopereez/erdos-273/blob/ff658dfaf78d287990fbaa31e8f9812d2f5d7bf0/CASES.md). None of the exclusions in that project are hypotheses here. In particular we allow missing classes. These counts concern the indicated divisors only and leave open whether other moduli can fill their gaps.

## Exhaustive proof

The [verifier](verify.cpp) checks the list of 25 by trial division. Write a residue modulo 5040 as a pair modulo 720 and modulo 7. The 13 moduli dividing 720 act on every column of this array in the same way. The other 12 have the form $7d$ with $d$ dividing 720 and act on one arbitrary column as one arbitrary residue modulo $d$. These choices are exact by the Chinese remainder theorem.

Search first the 13 common moduli in increasing order and then the 12 individual ones. For $G$ it suffices to add any missing classes outside the first six, since this can only decrease $G$ and does not change $f,s$. For the fixed representative all eight specified classes are required and all other classes can likewise be added. In the unrestricted test of $S$ omission is an explicit choice throughout.

### Symmetry

Translate so that the residue for 4 is zero when present. For the fixed representative test its prescribed phases directly, without further normalization. For the other tests the following reductions apply.

* In a fixed parity, at level $h=2p^j$ with $p=2,3,5$ and $j\ge1$, each parent residue modulo $h/p$ has $p$ children. Permute the children at one parent while transporting higher digits unchanged. This acts on the $p$ coordinate, conditional on parity and lower digits, and preserves every partition into classes for an even divisor of 5040. A previously selected class can distinguish these siblings only if its modulus is divisible by $h$ and it uses that parent. Accordingly, a new choice of an unused child can always be sent to the least unused one while fixing earlier classes. Apply this from coarse to fine for each $p$. This is `canonical`.
* Among the seven columns use only those already touched by an individual class and at most one new column. Any permutation of untouched columns fixes the earlier choices.

### Bounds for all continuations

Maintain bit sets $A,B$ of gaps and singletons in each column. On adding a class with mask $C$, the new sets are
```math
 A'=A\setminus C,\qquad B'=(B\setminus C)\cup(A\cap C).
```
Minimize $G$ or $5040-S$. In either case the improvement is at most the number of hits on current gaps. For the second objective the exact improvement is hits on gaps minus hits on singletons. Since gap sets only shrink, the maximum number of gap hits for each future modulus computed now bounds its improvement at any later time. Count the hits seven times for a common class, and use the best column for an individual class.

In `search` and `extend`, `residual` is the current objective less the target and less the sum of those maxima for all moduli after the next one. If it is at least the improvement of a choice for the next modulus, that choice is certified. This also applies with improvement zero for omission. Before the sixth decision the general gap test uses 1,017, the largest target for that test. Thereafter the appropriate bound is known. In both gap tests all prefixes close by the time the common moduli have been chosen. For singletons the remaining branches continue column by column until bounded or exhausted. A violated bound triggers an assertion.

### Attainment and graphs

Each line of [examples.txt](examples.txt) contains $s$, the objective and 25 residues in the order printed by [examples.py](examples.py), with $-1$ for omission. The first six lines attain the gap bounds in order. The last two maximize $S$ in the full and optional tests respectively. The Python check counts these directly.

For the first six classes with none omitted, translation by multiples of the preceding period reduces the next residue to the range from zero to one less than the gcd of the preceding period and the next modulus. The successive range lengths are $1,2,2,12,4,6$. This gives 1,152 choices. Two classes intersect exactly when the residues agree modulo the gcd of their moduli. The check finds 220 labelled graphs in total, one for each of the three exceptional pairs above when restricted to that pair. The [21 difficult prefixes](../cut/next/phases.txt) from a separate search have these pairs with multiplicities 3, 6 and 12, respectively. This last observation is a diagnostic.

## Reproduction

From the repository root with assertions enabled, run

~~~sh
work=$(mktemp -d)
c++ -std=c++17 -O3 -Wall -Wextra -ftrapv patterns/verify.cpp -o "$work/check"
"$work/check"
python3 -B patterns/examples.py
~~~

| Test | Common part visits | Column visits |
|---|---:|---:|
| Gaps | 720 | 0 |
| Fixed | 23,914 | 0 |
| Full | 2,300,860 | 2,313,439 |
| Optional | 287,635 | 293,294 |

For the representative with 1,042 gaps at the optimum, a separate [local formula](pack.md) computes the best possible coverage of each region by the remaining admissible 3-smooth classes, with no upper bound on the moduli.
