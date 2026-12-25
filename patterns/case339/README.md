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


## A restriction for 36 and 72 together

**If 36 and 72 both have the parity of 10, each of them must avoid the class at 16.** This statement uses the preceding tests and the [adaptive proof for 22](../adaptive339/README.md). Together they fix the parity of 10, 22, 28, 30, 40, 42 and 60. The proof for 22 leaves both 36 and 72 arbitrary.

For each of the 760 pairs, remove both classes from the free domain and the list of pure moduli. Recompute the sorted ternary widths in each region and the individual prices of all remaining pure moduli on the new domain. The [change of domain](../case375/README.md#recomputing-the-free-set) applies, here without any refinement beyond 144. All remaining inputs to the weighted comparisons depend on the pair only through these profiles and prices. As in Note 7 § 17, permutations within one parity preserve the necessary inequalities. They transport every region-specific assignment, keeping each parity-wide one. This remains true for the seven parity constraints. In this calculation no specific region has been prescribed.

The [pair checker](pairs.py) recomputes 15 distinct signatures under these permutations. A pair with both entries even fails the disjointness conclusion precisely when the first entry is 2 modulo 4 or the second is 2 modulo 8, by the two gcds with 16. Seven entire signatures have this property. With the new domain, use the same pricing as in the seven initial tests, maximizing each of 30, 42 and 60 over the three even regions.

| Representative | Pairs | Floor of normalized margin times $10^{15}$ |
|---|---:|---:|
| (0, 2) | 54 | 214549103443 |
| (0, 18) | 27 | 105651003954 |
| (0, 42) | 18 | 103877671633 |
| (2, 0) | 162 | 101156104289 |
| (2, 8) | 54 | 90533245369 |
| (2, 10) | 54 | 91727611529 |
| (2, 26) | 18 | 333703180783 |

This rules out **387** of the 760. The **373 remaining pairs** give eight signatures for this calculation. They have representatives (0, 4), (0, 6), (0, 11), (0, 54), (2, 11), (11, 0), (11, 2) and (11, 35). The last one is treated in part by the [binary split](../binary339/README.md). Equivalence here describes only the inputs to these weighted tests. More detailed placements may distinguish pairs within one signature.

Run the following command and compare [pair-replay.txt](pair-replay.txt).

~~~sh
python3 -B pairs.py "$NOTE25" --fast
~~~

For the optional search use the dependencies above. The last two arguments select a residue and modulus for sharding the 15 signatures.

~~~sh
python3 -Bu search_pairs.py "$NOTE25" /tmp/new-pairs339 0 1
~~~
