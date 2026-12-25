# Necessary classes in configuration 339

**Fahd AfwAllah** · 25 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

Consider a finite covering system with distinct moduli $m=p-1$, $p\ge5$ prime. Write $A_m=a_m+m\mathbb Z$. Use the [Pérez representative](https://github.com/sergiopereez/erdos-273/blob/ff658dfaf78d287990fbaa31e8f9812d2f5d7bf0/CASES.md) numbered 30, with odd 10. Its first six classes cover 339 positions exactly once in a period of 720. Translate by $+1$ throughout, so that **10 is even** and

```math
(a_4,a_6,a_{12},a_{16},a_{18})=(1,1,3,2,5).
```

**Conditional theorem.** Any such cover must include 28, 30, 36, 40, 42, 60 and 72. At 28, 30, 40, 42 and 60 the residue must be even. In particular these five classes have the parity of 10 in either coordinate system. The [adaptive calculation](../adaptive339/README.md) then forces **22** with this same parity.

The theorem assumes the rank comparisons, joint low estimates and high cell bounds of [Pérez, Notes 7, 8, 16 and the Note 25 archive](https://github.com/sergiopereez/erdos-273/releases/tag/notes-1-25-v1). We have not independently derived all of them. There is no assumption on a largest modulus and no use of the 19-case reduction in proving the representative statement.

## Seven tests before splitting the placements

Use the [weighted-test argument](../case375/README.md#verifying-a-weighted-test) **without assignment masks**. Use only the five displayed classes to form the free domain $U$ modulo 144. Its sizes in regions $z=3s+j$ of parity $s$ and residue $j$ modulo 3 are $(21,21,21,0,0,8)$. Include 36 and 72 among the listed labels. Fix only the parity of 10 and the indicated adverse choice in each row.

| Modulus | Choice tested | Floor of normalized margin times $10^{15}$ |
|---:|---|---:|
| 28 | odd | 372825373037 |
| 30 | region 5 | 1237465168608 |
| 36 | missing | 534594359616 |
| 40 | odd | 194758548380 |
| 42 | region 5 | 36835033637 |
| 60 | region 5 | 1732317049721 |
| 72 | missing | 110320480227 |

An odd class divisible by 3 can be moved to region 5 if it served an empty region. A missing class may be inserted with the tested odd parity. Hence the five parity tests also prove presence.

Here are details of the certificate format in [roots.py](roots.py). A file `mzj.json.gz` tests modulus $m$ in region $j$ or parity $j/3$ for a class prime to 3. Index 6 means absent. Each `p` record gives a region, the three parameters in thousandths, a singleton prime, a target bit and the order of the listed labels involving 5, 7 or 11. Its weight is a nonnegative integer. Use the joint prices of Note 16 for this order, the maximum free count for each pure modulus, and the grouped residual estimate of Note 8 § 2. Sum each label's weighted prices **before** maximizing over its allowed assignments. An absent label costs zero. We may include zero as a further option in the maximum.

An `H` record adds a nonnegative multiple of a first or mixed difference of the conditional charges. Let $b_{z,i}$ be the resulting coefficient of $\mu_i X_z(i)$, indexing cells as in the linked argument. For a cell with positive ternary rank set $\rho_i=\max(0,\max_z b_{z,i})$. Its specific charges cost at most $\rho_i(K_i+e_i)$ less the common component at that rate. Hence add $\rho_i$ to the high cell coefficient, and, for each parity $s$, collect at the corresponding zero-ternary cell $i_0$ the common coefficient

```math
\frac{\mu_i}{\mu_{i_0}}\left(\sum_{z=3s}^{3s+2} b_{z,i}-\rho_i\right).
```

At zero ternary rank include the initial sum over the parity. Take the larger of zero and the two final common coefficients. Charge the error once at the largest resulting rate. This uses the high table only after these operations. The output divides demand less the upper charges by the positive total weight of the region tests. Every positive margin contradicts coverage. The scale of the prices from the archive is $10^{16}$. The comparison uses rationals.

## Immediate consequences

Each forced class is essential, since deleting it would preserve the initial six classes. Thus if $d\mid m$ and $m$ is forced, $A_m$ must be disjoint from any other $A_d$ in the cover. Otherwise it is contained in $A_d$. For example, 30, 40 and 60 must each avoid 10, and 72 must avoid 36.

Of the $36\cdot72=2592$ pairs, retain only those in which each of these two classes meets $U$ outside the other. The last loop of `roots.py` counts 612 even-even, 72 even-odd, 72 odd-even and 4 odd-odd pairs, **760 in total**. This filter alone does not establish feasibility.

## Replay

Follow the [archive preparation at 375](../case375/README.md#replay). Set `NOTE25` to the absolute path of `expanded/note-25`. In this directory run

~~~sh
python3 -B roots.py "$NOTE25" --fast
~~~

Compare [replay.txt](replay.txt). Omit `--fast` to use pure Python. The optional [search](hunt.py) requires the [priorities dependencies](../priorities/README.md#replay) and the compiled integer accelerator. Use a fresh output directory and test any new candidates separately. Solver output can vary.

~~~sh
c++ -O3 -std=c++17 -fPIC -shared ../priorities/quick.cpp -o ../priorities/quick.so
python3 -Bu hunt.py "$NOTE25" /tmp/new-roots339
~~~

