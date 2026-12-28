# Excluding (10,34) in case 389 by binary quarters

**Fahd AfwAllah** · 28 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume the rank comparisons, schedule and early cell estimates of [Sergio Pérez, Notes 1–25](https://github.com/sergiopereez/erdos-273/releases/tag/notes-1-25-v1) as used in [the weighted derivation](../rederive339/README.md), together with the ordinary ridge-four bounds and localized error in [his 27 December release](https://github.com/sergiopereez/erdos-273/releases/tag/partial-2026-12-27). These include numerical bounds for arbitrarily large prime factors. We have not independently derived all the external estimates. For each hypothetical covering we require [the pooled inequality (5)](../rederive339/README.md#5-splitting-the-high-charges-and-eliminating-them) with one schedule and one error allocation valid for every test. Use $K,E$ from [the table reader](../choice389/prices.py). This also permits the weaker Note 25 rates used in some prerequisites. Each ordinary ridge-four outer entry is at most its Note 25 counterpart and the sum of the localized errors and the 64 common units equals the former common allowance of 281437906704 units. No exclusion of a pair from the update is needed here.

Consider a finite covering of the integers by single residue classes at distinct moduli $m=p-1$, with $p\ge5$ prime. Write $a_m$ for the residue in the standard range. Suppose

```math
(a_4,a_6,a_{12},a_{16},a_{18})=(0,1,2,2,0),\qquad a_{10}\equiv1\pmod2.
```

Write $(a,b)=(a_{36},a_{72})$, allowing zero to be inserted at either missing modulus. **A covering is impossible if all three conditions hold.**

1. Each of $a,b$ is even or congruent to 1 modulo 6.
2. Neither equals 6 or 30.
3. If $a\equiv10\pmod{12}$ and $b\equiv22\pmod{24}$, then $a\equiv b\pmod9$.

These conditions define 1,006 of the 2,592 pairs in this frame. They include **$(10,34)$**, the last row of [Pérez's list of 176 targets](https://github.com/sergiopereez/erdos-273/blob/ed6ea538330d6f13715472b260fc74db45e1bc7d/updates/2026-12-27/profiles/targets176.txt). This is the only row of that list excluded here. The other six rows for 389 are $(6,22),(6,30),(10,6),(6,3),(6,10),(6,66)$. [Erdős #273](https://www.erdosproblems.com/273) remains open.

## Reduction to two positions

First use $(10,34)$. Apply [the private point argument](../class40/README.md) and [the parity argument](../class28/README.md) to force 28 and 40 to be present with odd residues. [The next 21 comparisons](../force389/README.md) force all seven additional placements there. Recall the coordinates. Delete just the seven classes at 4, 6, 12, 16, 18, 36 and 72. Translate by one and exchange first ternary digits 0 and 1 on transformed odd integers. Regions $z=3(x\bmod2)+(x\bmod3)$ have sizes $(24,24,0,6,0,5)$ modulo 144. Up to exchanging 0 and 1 on the transformed even parity, the remaining path `0100100` gives

| Transformed destination | Moduli |
|---|---|
| Even parity | 10, 22, 28, 40, 70, 88 |
| Region 0 | 30, 60 |
| Region 1 | 42, 66 |

In particular the placements at 96, 108, 192, 256 and 768 are **free**. In [the earlier comparison](../mix389/README.md) these five labels had reserved placements.

On the entire transformed even parity interchange the second binary digit if necessary to put 28 at 0 modulo 4. Interchange the third binary digit if necessary to put 40 at $2s$ modulo 8, $s=0$ or $1$. These permutations act on all labels simultaneously, including those prime to 3. They preserve the partitions modulo every allowed modulus, since it is even. They preserve the free domain because the two live even regions are full. The two values of $s$ exhaust the relative placements. Only the half containing 40 is split again.

## Tests and low prices

For $z=0,1$ use the whole region, both halves and both quarters of half $s$. For $z=3,5$ use only the whole region. A test location $(z,l,u)$ imposes

```math
 \lfloor x/2\rfloor\equiv u\pmod{2^{l-1}},\qquad l=1,2,3.
```

The corresponding sizes on the 144-grid are 24, 12 and 6 for $z<2$. The full starting mass is used throughout. A `p` record has fields $(z,l,u)$ followed by three caps in thousandths and an order of the 517 mixed labels. Use singleton 5 and target 7. Apply [Sections 2–4 of the derivation](../rederive339/README.md#2-a-test-and-its-loss-inequality) to these domains, using the 144-grid in place of the 432-grid. Each row modulo 9 may equally be split into three identical rows modulo 27. In particular the pure price is the greatest multiplicity modulo $\gcd(m,144)$ in the test divided by $\operatorname{lcm}(m,144)$, rounded up at scale $10^{16}$. There are 33 such labels including 108.

Add the weighted prices for each label before maximizing over its allowed residues modulo $\gcd(m,24)$. A label pays for every compatible location. In particular a label with binary valuation one can pay in both halves and in both tested quarters. The same binary digit choices apply in both regions if the label is prime to 3.

For the 16 unlisted groups, the upper price uses one full binary address modulo 8 and either one region or one parity according to divisibility by 3. To justify this when $v_2(m)<3$, complete the missing binary digits uniformly once per label. In a compatible test the reciprocal bound with the low density factors can be multiplied by

```math
 2^{-\max(0,l-v_2(m))}.
```

Indeed the extra digits cut the uniform starting class mass by precisely this factor before restricting to the rest of the domain. This is also the probability that the completion lands in the test. The weighted average is bounded by the maximum over completions. This argument uses the marginal and joint density bounds for the tail. It would not by itself justify averaging the listed marginal prices.

## High charges on a binary tree

We give the general argument since it permits a different stopping depth on each half. Use the reference cells $i=(a,b,c,d,e)$, with binary rank truncated at 4 and ternary rank at 2, the masses $\mu_i$ and the whole charge $X_{z,i}$ of [Sections 4–5](../rederive339/README.md#reference-cells). Write $i[r]=(r,b,c,d,e)$. Suppress $z$ temporarily.

Fix a high stage and couple the cells by retaining all ranks other than the binary rank. Let $A$ be the sum of active contributions of binary valuation one. The other active contributions are introduced in blocks.

* At depth 2 introduce those with valuation exactly 2, grouped by the second binary digit.
* At depth 3 introduce those with valuation exactly 3. Group by quarter in half $s$ and keep the other half together.
* At depth 4 introduce those with valuation at least 4, with the same grouping as at depth 3. Sample the full binary rank conditional on being at least 4 and include a contribution only when its required valuation is reached.

Order the groups at each depth consistently across regions and cells. For a block with contribution $L$ let $P$ denote the sum of $A$ and all earlier blocks. Its increment is

```math
 h_\ell(P+L)-h_\ell(P),\qquad h_\ell(t)=\gamma_\ell(t-\delta_\ell)_+.
```

Write $D_{z,i[r],u}$ for the conditional mean of this increment summed over high stages for group $u$ at depth $r$. Groups 0 and 1 denote halves at depth 2. At higher depths $s,s+2$ denote the quarters of half $s$, and $1-s$ denotes the unsplit half. The increments are nonnegative. At **fixed depth** they are nondecreasing in each of the four other ranks, since $P,L$ both increase under the common coupling and $h_\ell$ is increasing and convex. At $b=0$ every active label is prime to 3, so use identical increments in regions 0 and 1. We require no comparison between increments of different depths.

Telescoping gives the exact identities

```math
 \sum_u D_{z,i[r],u}=X_{z,i[r]}-X_{z,i[r-1]},\qquad r=2,3,4.
```

Indeed the cumulative sum through depth 2 or 3 uses the same classes at every higher binary rank until the next block is introduced. At the final step the lower sum through depth 3 is constant in the conditional binary tail, so averaging gives the last identity.

To bound the high charge in a test at depth $l>1$, discard incompatible groups. More precisely, keep the groups whose sets of binary addresses intersect the test. Starting from $A$, telescope the retained blocks through depth $a$ in their original order. Increasing the preceding sum before each retained increment to the sum of **all** earlier blocks can only increase the increment. Thus an upper bound is

```math
 X_{z,i[1]}+\sum_{r=2}^{a}\ \sum_{u\ {\rm compatible}} D_{z,i[r],u}.
```

For example, a quarter uses its parent at depth 2 and its own group at depths 3 and 4 when present. Its parent test uses both descendant groups. The compressed profile vanishes at $a<l$, since the width in the binary coordinate is at most $2^{-l}$. Use the unchanged whole charge for a whole-region test. Multiply by $\mu_i R_i F_i$ with the test's profile and low density factors as in the derivation. For $z=0,1$ the compressed diagram is an initial rectangle of binary width $2^{-l}$ and ternary height $1/3$. Thus $F_i$ equals one exactly when $a\ge l$ and $b\ge1$, and zero otherwise. The conditional averaging at depth 4 applies directly. For the two smaller regions, used only whole, take the fraction of each rank rectangle occupied by the compressed diagram as in Section 4. The boundaries lie on the 144-grid, so refining the terminal binary or ternary rank leaves those fractions unchanged.

### Exact elimination

The certificate stores integers, with `p` records giving positive test multipliers. Add `H` as in [the whole-charge calculation](../rederive339/README.md#5-splitting-the-high-charges-and-eliminating-them). A `D` record $(z,u,j,i)$ of weight $v>0$ adds $v\mu_i(D_{z,i,u}-D_{z,j,u})$ for comparable cells at the same binary depth. These additions to the right side are nonnegative.

Collect the common terms at $b=0$ before eliminating the increments. For a given $(z,i)$ write $c_u$ for the coefficient on $D_{z,i,u}$, in conditional units. Choose $t\ge\max_u c_u$. Nonnegativity and the sum identity give

```math
 \sum_u c_u D_{z,i,u}\le t\,(X_{z,i}-X_{z,i[a-1]}).
```

Use the maximum coefficient, raised if necessary to $-v\mu_i$ when a signed `eq` record $(z,i)$ of weight $v$ is supplied. This is safe for either sign of $v$. A larger choice can improve the final upper bound because the later pooling step bounds different cells separately. The original search discarded the `eq` rows and lost the desired sign on one trial. Both checkers now explicitly take this maximum.

After eliminating the increments, separate the common parity baselines from the nonnegative regional excesses by [inequality (5)](../rederive339/README.md#5-splitting-the-high-charges-and-eliminating-them). Use only [the ordinary table](../choice389/prices.py) with allowance $0.1063892636665223$, including the 64 common error units paid once at the largest final cell coefficient. No assignment discounts are used.

## Contradiction and transfer

The normalized margin is weighted demand less all upper costs divided by the sum of the `p` multipliers. Both calculations give the following floors at scale $10^{15}$.

| $s$ | Tests | `H` | `D` | `eq` | Floor |
|---|---:|---:|---:|---:|---:|
| 0 | 63 | 116 | 90 | 98 | 5,406,918,630 |
| 1 | 128 | 119 | 106 | 103 | 513,997,140 |

Both margins are positive, contradicting coverage in both positions. The [audit](audit.py) also enumerates the initial assignments directly in the original coordinates and checks the two values of the third binary digit at 40 for each. Of 16,384 tuples, 16,112 are excluded by whole tests, 256 by half tests and the last 16 by quarters. The 23 new leaves complement the earlier arguments for 28 and 40.

For the other pairs use [the same transfer](../force389/README.md#transfer). The original odd regions agree pointwise. Only the original even regions need a permutation and trimming. All tests on those regions are whole tests. A single comparison of widths and pure maxima there therefore works simultaneously for the 21 earlier leaves and both new leaves. The same relabeling preserves the common charges and the low choices in both parities. This proves the conditional theorem.

## Replay

Set `NOTE25` and `UPDATE` as in [the setup](../choice389/README.md#replay). In addition to [the checks for 28 and 40](../class28/README.md#replay) and their cited prerequisites, run [the 21 initial checks and transfer](../force389/README.md#replay). From this directory run

~~~sh
python3 -B audit.py
python3 -Bu check.py "$NOTE25" "$UPDATE" --fast
python3 -Bu confirm.py "$NOTE25" "$UPDATE" 3
~~~

Compare [audit.txt](audit.txt), [replay.txt](replay.txt) and [confirm.txt](confirm.txt). Omit `--fast` to use pure Python. The [first verifier](check.py) uses the Note 25 price routines on the transformed grid. The [second](confirm.py) works on the original grid, uses the [independently reconstructed kernel](../rederive339/kernel.py), and sums prices over compatible residues modulo 24. Both read [the same certificates](cert.json.gz). Only Python's standard library and the certificate files are required for the assignment audit.

The optional [search](search.py) requires [the floating-point dependencies](../priorities/README.md#replay). Each output file is one list of records. The supplied archive has these lists under keys `"0"` and `"1"`. Search results can depend on the solver. Every proposal needs an exact check.

~~~sh
python3 -Bu search.py "$NOTE25" "$UPDATE" /tmp/quarter0.json.gz 0
python3 -Bu search.py "$NOTE25" "$UPDATE" /tmp/quarter1.json.gz 1
~~~
