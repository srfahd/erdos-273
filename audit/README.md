# Independent checks of the core lemmas

**22 December 2026** · written by Claude (Anthropic) at the author's request · no human review

These scripts test the statements on which the [113-smooth exclusion](../cut/README.md) rests. They share no code with the rest of the repository, except where a script deliberately calls a repository function in order to test it. Each lemma is checked on systems small enough for the truth to be computed by enumeration, with exact rational arithmetic. Most scripts also run **negative controls**: a hypothesis is altered and the script must then find violations. A control that finds none makes the script fail.

No tested statement failed. The checks found one inefficiency, described [below](#a-screen-that-keeps-composites), and they leave the large searches unaudited, as listed [at the end](#not-covered).

## Results

Run from the repository root with Python 3.10+. A C++17 compiler is used only to compare with `split/smooth.cpp`.

    python3 -B -m audit.check

The run takes about seven minutes. `--quick` takes about two. The figures below are from the [full run](../checks/audit.txt).

| Script | Statement tested | Outcome |
|---|---|---|
| [compare.py](compare.py) | Nested-event comparison of [PROOF.md §3](../PROOF.md#3-compressing-the-loss-on-surviving-points) and its two-block form in [SMOOTH.md §1](../SMOOTH.md#1-splitting-a-prime-power-coordinate) | 40,000 random joint laws, equality attained 3,913 times |
| [measure.py](measure.py) | Change of measure of PROOF.md §2 and the split stages: marginals, density bounds, hinge mass, digit tails, and the scalar comparison with independent valuations | 1,260 systems including covers, 107,876 exact inequalities, 307 equalities |
| [exhaust.py](exhaust.py) | Digit comparison of PROOF.md §3 for **every** survivor set, digit order, term multiset and threshold on groups of order 4, 6, 8, 9 | 4,878,464 cases, no counterexample |
| [compress.py](compress.py) | The same comparison on period 5040 in the order of the text, with extra digits outside the period. The bit loop of `core.py` against a separate implementation. Monotonicity used for pruning | 600 cases, 60 equalities, implementations agree |
| [normal.py](normal.py) | Normal form of [PROOF.md §5](../PROOF.md#5-the-finite-minimization) and of [weights/README.md §3](../weights/README.md#3-exhausting-placements): every orbit of placements under the digit permutations keeps a representative. Pruning of `core.excess` | 10 cores: each orbit has exactly one accepted placement for all four implementations of the rule. Exact minimum over all 239,360 normalized placements of a nine-modulus core equals the search result |
| [small.py](small.py) | $B(U)$ of PROOF.md §1, the forest deduction and its tree recursion, exactness of edge intersections when $\gcd(m,n)\mid Q$, the conditional union bound of [cut/README.md §1](../cut/README.md#conditional-union-bound-at-depth-18) | 2,000 cases each |
| [rows.py](rows.py) | Six and twelve rows: payments with capacity $a/q$, maxima over addresses after accumulation, layered weights with the row budget, prices at most $1/m$, the identity with the scalar expectation | 2,100 cases, 145 equalities |
| [powers.py](powers.py) | Pricing of higher powers in [weights/README.md §2](../weights/README.md#2-pricing-higher-powers), with different addresses for different exponents | 1,200 cases, 149 equalities |
| [crossing.py](crossing.py) | First-crossing correction of [dozen/README.md §2](../dozen/README.md#2-first-crossings) on a finite model. The four totals of `dozen/cross.cpp` at $q=29,31$ by a different algorithm | 400 model cases. Totals agree with `dozen/cross.txt` within $2\cdot10^{-18}$ |
| [stage.py](stage.py) | Split stage fee of [SMOOTH.md §2](../SMOOTH.md#2-finite-arithmetic-with-infinite-powers) recomputed with exact fractions for $q=11,\dots,29$ | Fees in `checks/split.txt` exceed the exact ones by at most $2\cdot10^{-12}$ and the shell sums of `split/smooth.cpp` lie below them by at most $6\cdot10^{-12}$, as rounding probabilities down requires |
| [fibres.py](fibres.py) | First-hit accounting, the bound $g_c(\alpha)\le c(\beta-\delta)_+$, the tree-path identity of [dozen/middle.md](../dozen/middle.md), the integer inequalities of [cut/README.md §3](../cut/README.md#3-reading-the-fibres) for all primes below 4000, the profile parameters of `cut/tail.py` | 300 covers with exact measures, 1,154 families read |
| [private.py](private.py) | Private-point argument of [SMOOTH.md §5](../SMOOTH.md#5-a-common-largest-prime-power) | 600 irredundant covers |
| [numbers.py](numbers.py) | Reciprocal sum of admissible 7-smooth moduli, moment identities, $\tau(n)\le4n^{1/3}$, the 29 pairs of `checks/weights-local.txt` and their inequalities, quoted overflow bounds | Sum is $1.0662074918$ with cutoff $10^{24}$, below $1.066208$ |

The scripts also confirm the counts of 99 admissible 7-smooth moduli through 10000, 396 between $10^4$ and $10^7$, and the scale $H=16003008000000000$.

Two headers added for the 113 step, [cut/smooth.hpp](../cut/smooth.hpp) and [cut/conditional.hpp](../cut/conditional.hpp), were read line by line against the text. Both match it.

## A screen that keeps composites

From `split/smooth.cpp` onwards the stage programs delete a modulus $fq^e$ only when $fq^e+1$ has a prime factor up to 127 or fails Fermat's test to base 2. Keeping undecided cases is valid for an upper bound. But numbers $n$ with smooth $n-1$ are often Fermat pseudoprimes, and the list retains small ones. Examples are

$$
49141=157\cdot313=13\cdot3780+1,\qquad 90751=151\cdot601=11^2\cdot750+1 .
$$

Neither modulus can occur in a cover. `python3 -B -m audit.stage --stages 6 --true` deletes all genuine composites instead, using deterministic Miller–Rabin. The exact fees fall as follows.

| $q$ | 11 | 13 | 17 | 19 | 23 | 29 |
|---|---:|---:|---:|---:|---:|---:|
| Recorded fee | 0.023671519 | 0.020337668 | 0.012646966 | 0.008692589 | 0.008293626 | 0.005161242 |
| With exact primality | 0.023646422 | 0.020284782 | 0.012592240 | 0.008657654 | 0.008290552 | 0.005152091 |
| Difference | $2.51\cdot10^{-5}$ | $5.29\cdot10^{-5}$ | $5.47\cdot10^{-5}$ | $3.49\cdot10^{-5}$ | $3.07\cdot10^{-6}$ | $9.15\cdot10^{-6}$ |

[screen.py](screen.py) sums the linear weight of the retained composites at every stage. With `--limit 100000000` the [total through 113](../checks/audit-screen.txt) is $5.7\cdot10^{-4}$, for cofactors up to $10^8$. On the six stages above the exact fall is 89% of that weight. The certified escape through 113 is $3.9\cdot10^{-4}$.

This is an estimate of what a stricter screen would recover in the raw sum $R$. It is not a new certificate. The discounts also depend on the list, so the stage tables, tariffs and crossings would have to be regenerated with one common screen and the search repeated. A verdict of composite from a strong pseudoprime test is a proof, so such a screen remains one-sided. [bounds.py](../bounds.py) is hardly affected, since it sieves exactly through $10^7$.

## Not covered

* The C++ searches and tariff generators, including `weights/prefix.cpp`, `branches/verify.cpp`, `dozen/tariff.cpp`, `dozen/combined.hpp` and `branches/expanded.hpp`. Their mathematical basis is tested above on small models. The programs themselves were not audited.
* Stage tables beyond $q=29$ and crossing tables beyond $q=31$.
* The estimates beyond 113 in `dozen/middle.py`, `dozen/hinge.py`, `cut/tail.py` and `cut/wheel17.cpp`: Rankin sums, wheel factors, block convolutions and the third-moment tail. These affect the statements on large families. The exclusion of 113-smooth covers needs only a positive prefix escape.
* [cut/centres.md](../cut/centres.md) and [cut/packing.md](../cut/packing.md), and the completeness of the enumeration in `weights/local.cpp`.
* [TRIPLES.md](../TRIPLES.md), [DEGREE.md](../DEGREE.md) and the notes in `four/`, `six/`, `sparse/` and `layers/`, apart from the constant $1.066208$.
* The criterion in `reduction/`.

A passing run shows that these statements survive enumeration on small systems and that the tested programs compute what the text says. It is not a proof of the theorem.
