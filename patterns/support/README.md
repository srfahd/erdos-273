# Distinct largest primes and the period

**Fahd AfwAllah** · 25 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

Consider a finite covering of the integers with pairwise distinct moduli $m=p-1$, $p\ge5$ prime. Let $L$ be their least common multiple. Call $q$ active if $13\le q\le10^8$ and in some region the compatible moduli with largest prime factor $q$ satisfy

```math
\sum_{m\sim z,\ P^+(m)=q}q^{-v_q(m)}>\delta_q.
```

Here $z$ fixes parity and residue modulo 3, with compatibility required only on the primes dividing $m$. The common thresholds at $q\ge13$ are those of Note 7, § 7.

**Conditional results.** Assume the comparisons and numerical inputs in [Sergio Pérez, Notes 7–8](https://github.com/sergiopereez/erdos-273/tree/ff658dfaf78d287990fbaa31e8f9812d2f5d7bf0/notes) and, for the factor 11 in the period, Note 9. We obtain

* At least one active prime is **at least 173**.
* The period satisfies $L\ge 5.191\cdot 10^{65}$.

For [configuration 339](../case339/README.md), replace the 671 supplied assignment rows by two new ones, using also the joint comparison of Note 16. Here the stronger conclusions are

* The total active weight exceeds 56, so at least **57 distinct primes** are active. One is **at least 311**.
* The period satisfies $L\ge 1.047\cdot 10^{125}$.

The 339 bounds use only the five specified residues and the parity of 10. They are independent of the new restrictions on 22 through 72. We have not independently derived all the external estimates. Existence remains open.

For comparison, [Note 8](https://github.com/sergiopereez/erdos-273/blob/ff658dfaf78d287990fbaa31e8f9812d2f5d7bf0/notes/08-period.pdf) gives more than 32 units of active weight and [Note 9](https://github.com/sergiopereez/erdos-273/blob/ff658dfaf78d287990fbaa31e8f9812d2f5d7bf0/notes/09-factor-11.pdf) gives $L>1.3838\cdot10^{65}$. The change is to retain prime identities when using the stage prices. We also obtain a bound on a possibly different prime without an upper cutoff. In any minimal subcover the largest prime divisor $p$ of the period must be at least 173, or 311 in the specified case. Indeed a subcover with all primes below the corresponding limit could be enlarged by restoring any missing initial classes, still below that limit. The [private-point argument](../../SMOOTH.md#5-a-common-largest-prime-power) gives at least $p$ classes at this largest prime with the same exact valuation.

## The necessary price inequality

Use $S=10^{16}$. The 671 rows of `combined.txt` and `low.txt` are indexed by the same frame and leaf. In each row use the integer target $d$ from Note 7 plus the increment of Note 8 § 2, the 96 integer coefficients $w_i$ and 13 multipliers $u_h$. The maximum coefficient is $w_{\max}$. These quantities are all in units of $1/S$. In each high stage through 8200 use the Note 7 principal, middle or outer bounds and the gains through 61. **Subtract the joint deduction of Note 8 § 3 once** at primes 151 through 313. This preserves the dependence of the first powers on the same divisor set. Write the resulting price as

```math
V_q=\sum_i w_i(K_{q,i}-J_{q,i})+w_{\max}\epsilon_q-\sum_h u_h L_{q,h}.
```

In integer units put $D=Sd-404294946339w_{\max}$ and $V_\infty=4\cdot10^{12}w_{\max}$. Let $R$ be the set of active primes and $\omega_q=\min(1,(8200/(q-1))^{3/2})$. The row reached by the original assignments satisfies

```math
D\le \sum_{q\in R,\ q\le8200}V_q+V_\infty\sum_{q\in R,\ q>8200}\omega_q.
```

Indeed an inactive stage through $10^8$ vanishes by the threshold condition. Note 7 §§ 15–18 charge a more distant active stage at most $V_\infty\omega_q$ and allow the single subtraction in $D$ for all stages beyond $10^8$. The joint deduction leaves the early gains unchanged. None of these terms depends on an assumed upper bound on the moduli. All explicit $V_q$ are checked nonnegative.

For 339, [roots.py](../case339/roots.py) computes the demand less the two low charges and the 96 coefficients **before** evaluating the high charges. The joint low test uses Note 16 §§ 2–6. After the low coordinates have been treated, the subsequent comparison needs only one common choice of thresholds for primes from 13 onwards. The first and mixed differences of the conditional charges hold for each included stage. Hence the Note 7 schedule and the preceding prime-by-prime formula apply. No mask multiplier is used, so $u_h=0$. Divide by the total region weight, round the target down and the coefficients up at scale $10^{14}$. The low prices already carry the factor $S$, so use the floor of $10^{14}$ times the net demand in price units directly in place of $Sd$. Gaps are now in units of $10^{-30}$.

## Largest prime and number of groups

Sum all the prices up to the proposed cutoff. If this leaves a positive gap, then at least one active prime lies beyond the cutoff. For a bound on the total active weight, order the prices above $V_\infty$ from largest to smallest. Each can occur at most once and uses one unit of weight. Supply any remaining weight at rate $V_\infty$, even fractionally. This gives an upper bound by exchanging a cheaper unit for a more expensive one. See the [integer output](replay.txt).

| Rows | Cutoff | Minimum gap at cutoff | Weight tested | Minimum gap at that weight |
|---|---:|---:|---:|---:|
| All 671 | 167 | $2249517775402405365251138689/10^{32}$ | 32 | $6272216673171588125660419378/10^{32}$ |
| 339, `numplain` | 307 | $67891964937599831915313869/10^{30}$ | 56 | $23579161225141133475382929/10^{30}$ |

## Paying for the period

Every prime in $R$ divides $L$. By Notes 8–9, $55440\mid L$ and this factor is coprime to the active primes. Charge each explicit prime the integer fee $f_q=\lfloor1024\log_2 q\rfloor$, computed from the bit length of $q^{1024}$. A prime above 8200 costs at least $F=13\cdot1024$ per unit of weight since its weight is at most one. The total fee is bounded above by $1024\log_2(L/55440)$.

We relax the items whose price per fee is at most $V_\infty/F$ into an unlimited supply at that ratio. Order the others by decreasing price per fee. Allowing fractions, take the best items first until the target is met. This minimizes fee by the same exchange argument. Round the answer up, valid since even the **sum of the actual integer log fees** dominates the fractional minimum. On 339 the `periodplain` certificate gives 408855. Across the 671 rows this gives 206099.

Retaining integrality on the ordered items raises the fee to at least **207404** across all 671 rows, and to at least **409139** in the separate 339 test with `periodplain`. In `below_limit` start with budget 207403 or 409138, respectively. At a node take the fractional upper bound on the price attainable with the remaining budget. If even that price falls short, reject the node. If the budget accommodates the entire remaining list, the remaining supply may be taken fractionally and the test is exact for this relaxation. Otherwise branch on including or excluding the **first** remaining item. Negative budgets fail. This accounts for every subset by induction on the list length, using integer cross products for the fractional comparisons. Every row fails the budget test.

For each certified lower fee $k$, the checker verifies the decimal lower endpoint by raising it to power 1024 and comparing with $55440^{1024}2^k$. The output gives four significant digits rounded down.

## Replay

Follow the [archive instructions](../case375/README.md#replay) and run `python3 -B prepare.py 8 25` in the extracted release directory. Set `NOTE25` to the absolute path of `expanded/note-25`. The sibling directory `expanded/notes-07-08` supplies the tables. The global check needs only this sibling directory and Python 3.10 or later. Run here

~~~sh
python3 -B check.py "$NOTE25" --global-only
python3 -B check.py "$NOTE25" --fast
~~~

Omit `--fast` to check 339 in pure Python. The [replay](replay.txt) uses the supplied tables. For full regeneration of earlier inputs see [Pérez's guide](https://github.com/sergiopereez/erdos-273/blob/ff658dfaf78d287990fbaa31e8f9812d2f5d7bf0/VERIFY.md).

The optional floating-point search needs the [priorities dependencies](../priorities/README.md#replay) and the accelerator. Use a fresh output directory. Its two objectives price active primes by count and by approximate logarithm, respectively. Neither optimizer output nor its convergence enters the proof.

~~~sh
c++ -O3 -std=c++17 -fPIC -shared ../priorities/quick.cpp -o ../priorities/quick.so
python3 -Bu search.py "$NOTE25" /tmp/new-support num
python3 -Bu search.py "$NOTE25" /tmp/new-support period
~~~
