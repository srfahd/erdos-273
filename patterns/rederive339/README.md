# Reconstructing the narrowest weighted inequality for (11,2)

**Fahd AfwAllah** · 28 December 2026 · [Attribution](../../README.md#attribution-and-review-status)

This reconstructs a weighted test as requested following [NPAFCJ](https://erdosproblemaday.com/submission/npafcj). We prove a conditional local obstruction. The input numbers for the principal calculation are just the [certificate](../halves339/cert.json.gz) and two tables in [Pérez's archive](https://github.com/sergiopereez/erdos-273/releases/tag/notes-1-25-v1). We give the comparison argument below, including the low price at 126 computed by hand. The two tables remain hypotheses. There is no upper cutoff on the largest modulus of the putative cover.

## 1. Local statement and inputs

Fix classes modulo $4,6,12,16,18,36,72,108$ with residues $1,1,3,2,5,11,2,35$ respectively. Assume the following restrictions for classes that occur.

* The classes at 10, 22 and 96 are even.
* The classes at 28 and 60 are 0 modulo 4, and 40 is 2 modulo 4.
* The classes at 30 and 60 are 0 modulo 6, and 42 and 66 are 4 modulo 6.

**Subject to the cell bounds below these conditions preclude a cover by distinct moduli $m$ with $m+1$ prime and $m\ge4$.** We need no earlier eliminations for this statement. The [full signature argument](../halves339/README.md) explains separately why these placements form one leaf in a larger tree. The margin for the other calculation [domain110](../domain110/README.md) belongs to a different leaf of a different proof.

Here is the precise hypothesis. Use the high-prime parameters of the archived bounds and the reference law and variables of Sections 2–5 below. Each of the 96 cells $i$ has an upper budget $K_i/10^{16}$ for the pooled reference mass times charge, with possible additional errors $e_i/10^{16}$, where $e_i\ge0$ and $\sum e_i\le E$. For the proof it suffices that, for every hypothetical cover in the statement, there exists a single choice of admissible $\delta_\ell$ for $\ell\ge13$ common to all tests, and a single error vector, satisfying (5) below for the actual charges. Under this hypothesis we need no explicit values of these parameters. Read $K$ by subtracting the last column from the penultimate in each data row of `early/early.txt` and `outerx/high.txt` and adding across files. The totals are 829189206450314 and 272896066954993 respectively, and $E=281437906704$. The checker pins both files by SHA-256. We do not certify the estimates for the infinite pool of possible moduli in these tables.

## 2. A test and its loss inequality

Use a common period divisible by all needed powers, increasing it as necessary. Prime coordinates are independent under the uniform law. Delete the eight fixed classes. On the period 432 index regions by $z=3(x\bmod2)+(x\bmod3)$. In an even region take either the whole set or the half with $x\equiv 2u\pmod4$, $u=0,1$. Counts are as follows. Every mass uses the **full** period in the denominator.

| Region | Whole | Half 0 | Half 1 |
|---|---:|---:|---:|
| 0 | 63 | 36 | 27 |
| 1 | 63 | 36 | 27 |
| 2 | 60 | 36 | 24 |
| 5 | 8 | — | — |

The domain of a test is the indicated set of mass $M$. A compatible class must agree with the region and half at all shared digits. Partition the remaining moduli into the following sets.

1. Listed 11-smooth moduli up to $10^6$ with $m+1$ prime. There are 32 pure labels supported on 2 and 3, and 517 other labels.
2. Larger 11-smooth moduli.
3. Moduli whose largest prime is at least 13.

On each point of the domain in the first two coordinates construct a subprobability avoiding the 517 compatible listed classes as in Section 3. For each later prime $\ell\ge13$, in increasing order, take the conditional uniform fraction $x$ of its coordinate forbidden by the active classes with this largest prime. Give that set mass $`h_\ell(x)=\gamma_\ell(x-\delta_\ell)_+`$ and its complement the rest, uniformly on both pieces. Here $`\gamma_\ell=1/(1-\delta_\ell)`$ and $0\le\delta_\ell\le1-1/\ell$. For $x=0,1$ use uniform mass. No density ratio exceeds $\gamma_\ell$, since both masses are bounded by that factor times their uniform fractions. Earlier marginals are preserved.

If the starting set is covered, the measure still present is supported on the union of the pure, unlisted and later classes. By the union bound,

```math
 M\le \text{loss in avoiding the 517}+\text{pure cost}+\text{unlisted cost}+\text{later cost}. \tag{1}
```

For the pure cost each possible residue at $m$ hits at most the largest multiplicity of a residue modulo $\gcd(m,432)$ in the chosen set, divided by $\operatorname{lcm}(m,432)$. This follows by counting compatible pairs in the Chinese remainder theorem. The low and later estimates that follow are versions of Pérez Notes 7, 8 and 16, with a split according to binary digits.

## 3. Derivation of the low prices

For each record `p` divide the three integers after the region and domain codes by 1000 to obtain the caps at 5, 7 and 11. Use the same $\gamma$ convention as above. Write $p$ for the selected singleton prime, $q<r$ for the others and choose target $q$ or $r$ according to the bit 0 or 1.

### Pair loss

After fixing the singleton, let $b,c$ be sums of the restricted lengths $q^{-i},r^{-j}$ for active classes involving only that member of the pair. Let $N_{ij}$ count the mixed requirements with exact exponents $i,j>0$. Put $v_i=\gamma_q/q^i$ and $w_j=\gamma_r/r^j$ for positive indices. A subprobability avoiding the requirements exists with loss at most

```math
 B=\max_{0\le s,t\le1}\left[t\gamma_q(b-\delta_q)+s\gamma_r(c-\delta_r)+\sum_{i,j}N_{ij}\min(s,v_i)\min(t,w_j)\right]. \tag{2}
```

Its marginals have density at most $\gamma_q,\gamma_r$ and its joint density at most $\gamma_q\gamma_r$. To prove this, delete the rows and columns forbidden separately. Scale lengths by the respective $\gamma$'s, leaving lengths $A,D$. Flow from the source through rows and allowed cells to columns and the sink. Row and column capacities are scaled lengths, cell capacities are scaled areas. If rows of length $S$ are on the source side and columns of length $T$ are on the sink side, the cut costs at least

```math
 A-S+D-T+ST-\sum_{i,j}N_{ij}\min(S,v_i)\min(T,w_j).
```

For the deficit take $s,t$ as in the table. The last column is $1-A-D+S+T-ST-t(1-A)-s(1-D)$.

| Case | $(s,t)$ | Difference |
|---|---|---|
| $S,T\le1$ and $A,D\ge1$ | $(S,T)$ | $(1-T)(1-A)+(1-S)(1-D)-(1-S)(1-T)$ |
| $T\le1$ and either $S\ge1$ or $D\le1$ | $(1,T)$ | $(1-T)(S-A)$ |
| $S\le1$ and either $T\ge1$ or $A\le1$ | $(S,1)$ | $(1-S)(T-D)$ |
| $S,T\ge1$ | $(1,1)$ | $-(1-S)(1-T)$ |

Every difference is nonpositive, and all mixed terms are maintained or increased since $v_i,w_j\le1$. Also $1-A\le\gamma_q(b-\delta_q)$ and similarly for $D$. Max-flow min-cut now gives the assertion, cutting the flow back to one if needed.

The maximum only needs the endpoints and mixed breakpoints, by separate linearity between breakpoints. It is increasing and convex in the inputs. The objective has increasing differences in every pair among $s,t$ and the inputs since each mixed product has nonnegative increasing factors. Using the coordinatewise maximum and minimum of two optimizers at the join and meet of the two inputs proves supermodularity of $B$. Convexity covers increments in the same input.

### Singleton loss and spare capacity

Let $a$ be the sum of restricted lengths for the active classes involving only $p$ among the three primes. Delete those restrictions and allocate at most $\gamma_p$ times uniform on the rest, filling up to the smaller of one and the available capacity. Loss is at most $h_p(a)$. Among the pair classes call the $C$ requirements of exact product $pq$ on the three primes targets (use $pr$ for the other bit). Put

```math
 \lambda=(p-1)/p^2,\qquad L=\min(C,(\delta_p-a)_+/\lambda).
```

Remove $\gamma_p\lambda$ of capacity from each of the first $\lfloor L\rfloor$ required residues modulo $p$, and the corresponding fraction for the next one if any. This means upper bounds on their total masses, taking the strongest bound for repeated residues. The full reduction leaves cap $\gamma_p/p^2$. If $L>0$, the total capacity before this operation is at least $1+\gamma_p(\delta_p-a)$, so mass one is possible. Otherwise the earlier loss bound applies directly.

For increasing supermodular charges of active labels, replace each event by an initial interval of its upper mass. Indeed, order the events by decreasing bound and telescope the charge along that order. At a point the sum of increments for present labels dominates the charge above its empty value, by increasing differences. Integrate and use the bounds, including mass at most one for the constant. This gives the claimed initial intervals. A restriction of depth $k>0$ now has ordinary length $\gamma_p/p^k$, with the refinement just imposed for targets. Only the exact rank-one interval, of length $\gamma_p\lambda$, is affected. Its mean number of targets is $C-L$ and the count takes the two adjacent integer values.

To justify telescoping **before** the singleton, write $f(x)$ for linear interpolation of (2) as a function of the number of targets at that rank. It is increasing and convex, with slopes at most $\gamma_q/q\le1$ in the $q$ case. Slopes increase weakly with every other pair input. Singleton loss plus that rank's pair loss is

```math
 h_p(a)+\gamma_p\lambda f\!\left((C-(\delta_p-a)_+/\lambda)_+\right). \tag{3}
```

Below $a=\delta_p$ the positive part of an affine sum gives increasing differences in $a,C$, preserved by $f$. Above it, the two terms separate. The slope in $a$ can only jump upwards at the join by the slope bound. Increments of any other pair input are nondecreasing in the interpolated argument, and at fixed $a,C$ the interpolation uses fixed convex weights. Thus the whole expression has increasing differences in all labels. The remaining ranks follow directly from (2).

### Compression and one hand calculation

For a fixed ternary row of width $u$ on the unit scale, a binary condition of depth $d$ occupies at most $\min(u,2^{-d})$. Apply the initial-interval argument in each row. At each resulting binary position apply it again to the ternary conditions, of depth $j$ and lengths at most $3^{-j}$. This gives the diagram of left-aligned rows sorted by decreasing width. Summing its losses over ranks and telescoping along the certificate order upper bounds the charge of **every** sublist by the sum of its listed increments. The rank counts in [kernel.py](kernel.py) are second differences of the areas inside the initial rectangles. The pair maximum evaluates all Cartesian pairs of relevant breakpoints with integer denominators cleared.

Take the first `p` record of the selected leaf. Its multiplier is 1025991533940. In whole region 1, use $(p,q,r)=(5,7,11)$, caps $(248,310,381)/1000$ and target 7. The order starts $10,22,42,70,126$. For 126 the compressed prefix has mass $(7/16)(1/9)=7/144$. On this prefix 10 consumes $1/5$, so the single target 70 retains length

```math
 \gamma_5(1/5-(248/1000-1/5))=19/94.
```

The class at 22 stays below its cap. With 42 but without 70, adding 126 gives only $2/7<310/1000$. With 70 the change is from two to three sevenths. There are no mixed pair terms. Thus the marginal price of 126 is exactly

```math
 \frac7{144}\frac{19}{94}\frac{3/7-310/1000}{1-310/1000}
 =\frac{1577}{933984}.
```

Its upper integer at scale $10^{16}$ is 16884657553021, checked in the replay.

## 4. Controlling all other moduli

### The unlisted tail

For $j=1_{3\mid m}$ and $g=\gcd(m,385)$ the full sum of reciprocals of even 11-smooth numbers in that group is

```math
 \frac1{1+j}\prod_{\ell\mid g,\ \ell\ {\rm prime}}\frac1{\ell-1}.
```

This follows by summing the geometric series on each coordinate. Subtract every term up to $10^6$ and, up to $10^{11}$ beyond that, each term failing $2^m\equiv1\pmod{m+1}$. These failures have composite $m+1$ by Fermat's theorem. For unlisted classes multiply the remaining upper sum by the product of $\gamma_\ell$ over primes dividing $g$, since we have bounds on the joint and marginal densities. If the binary valuation is one, fixing a half cuts the uniform starting class mass in two. The weighted average of the two half costs is bounded by the greater. Thus it suffices to maximize over a single choice of half even in a tail group containing both binary valuations.

### Why independent ranks suffice for later stages

For a high prime $\ell$, replace its forbidden fraction by the sum of lengths $\ell^{-v_\ell(m)}$ for active classes with this largest prime. This only increases the cost. Replace preceding coordinates in reverse order by independent ranks $T_t$ with tails $\Pr(T_t\ge j)=\gamma_t/t^j$ for $j\ge1$, setting $\gamma_2=\gamma_3=1$. At an ordinary step apply the initial-interval argument to the positive part of the active sum, using the density cap in that coordinate. The two axes $q,r$ require a joint step because of the flow construction.

Here are details of that step. Conditional on the earlier coordinates, each rectangle of depths $i,j$ has mass at most $v_i w_j$, using $v_0=w_0=1$. After clearing rational denominators it suffices to integrate the positive part of a count of active rectangles minus a nonnegative integer $d$, allowing repetitions. Sort by increasing second depth. For a new rectangle of depths $i,j$ let $h$ be the larger of $i$ and the $d$-th smallest earlier first depth. Take $h=\infty$ when fewer than $d$ precede it, and $h=i$ when $d=0$. On independent ranks its increment has mean $v_h w_j$, with $v_\infty=0$.

On the real second axis keep a list of unpaid requirements on each current residue, copying the list down to subresidues on refinement. Add each new rectangle to the list on its required residue. At overflow beyond $d$ discard a rectangle of greatest first depth. That depth is at least $h$, since the prior $d$ elements on this list are a subset of the preceding rectangles. Charge the discarded first residue truncated to depth $h$, crossed with the current second residue. This costs at most $v_h w_j$. At any point at most $d$ active rectangles have gone unpaid along its branch, so the positive part is bounded. This proves the joint step. Apply the ordinary bound at $p$ without the extra target reductions and then compress coordinates 2 and 3 as before. The same reasoning works at every high stage.

### Reference cells

Group the ranks by $i=(a,b,c,d,e)$, truncating $T_2,T_3,T_5,T_7,T_{11}$ at $4,2,1,1,1$ respectively. Only $a\ge1$ occurs in the compressed domain. Set the three low $\gamma$'s to one for the reference law. Then

```math
 \mu_i=\frac{(4,2,1,1)_a(6,2,1)_b(4,1)_c(6,1)_d(10,1)_e}{55440},
```

with subscripts starting at one for $a$ and zero otherwise. To restore the low parameters multiply by $R_i$, the product of the three factors $\gamma_t$ for a positive indicator and $(t-\gamma_t)/(t-1)$ otherwise. These follow from the positive-rank probabilities $\gamma_t/t$. Conditional distributions in positive-mass cells are unchanged. Compute the occupied fraction of the compressed diagram in each rank rectangle, splitting the last ternary bin into exact rank 2 and rank at least 3. Use the larger of the two fractions for this bin. Finer subdivisions are unnecessary since every row and column boundary lies on the $16\times27$ grid. Call this upper fraction $F_i$. Using the maximum permits arbitrary correlation of the charge with the finer ternary rank.

## 5. Splitting the high charges and eliminating them

Write $X_{z,i}$ for the conditional reference mean in cell $i$, summed over high stages, of $h_\ell$ applied to the active sum in the whole region. A class enters the sum when compatible and every earlier rank reaches its required exponent. This variable is defined even for an empty region. Each active indicator is a product of increasing threshold functions. Consequently $X$ is nonnegative, nondecreasing and has nonnegative mixed differences in distinct axes. Indeed, product increments can only increase when another axis increases, as can increments after applying an increasing convex function. Couple the cell distributions by keeping unchanged ranks identical and raising the changed ranks independently.

For a fixed high stage and realization in an even region separate the active sum into $A$ from binary valuation one and $B_0,B_1$ from higher valuations in their respective halves. At binary rank one only $A$ survives. For $h=h_\ell$ use the two differences

```math
 h(A+B_0)-h(A),\qquad h(A+B_0+B_1)-h(A+B_0).
```

Each is increasing in every rank by convexity. The second dominates $h(A+B_1)-h(A)$ by increasing differences. Define $D_0,D_1$ as their conditional means summed over the stages. Write $i_*$ for $i$ with $a$ replaced by one. Since $A$ is independent of the binary rank once that rank is positive,

```math
 D_0,D_1\ge0,\qquad D_0+D_1=X_{z,i}-X_{z,i_*}. \tag{4}
```

A whole test therefore contributes coefficient $\mu_i R_i F_i$ on $X_{z,i}$, and a half test the same coefficient, with its own profile, on $X_{z,i_*}+D_u$. A half has width at most $1/4$ so its profile vanishes at $a=1$. The argument uses the full-coordinate binary thresholds even in a half, since the compressed class lengths in Section 3 refer to the full starting mass.

At $b=0$ only classes prime to 3 can contribute, so collect terms at a given parity before using (4). For the certificate add the following quantities to the right of (1).

* `H` adds the indicated first or mixed forward difference of $X$ times the stored multiplier. The ordering is by degree, then axis set, then starting cell, all lexicographic.
* `d0`, `d1` add the corresponding increment difference $D_u(j)-D_u(i)$ times the mass $\mu_j$ and the **absolute** multiplier. A missing lower cell means a lower value of zero. The stored sign for `d1` is reversed since the original proof eliminated that variable first.

All are nonnegative. Now if the collected coefficients on $D_0,D_1$ are $u,v$, bound their sum of products by $\max(u,v)(X_{z,i}-X_{z,i_*})$. This works also for two negative coefficients. It eliminates both variables at once.

For $i^0$ obtained by setting $b=0$, let $B_s(i^0)$ denote the common conditional charge of parity $s$. For $b>0$ define $Y_z(i)=X_{z,i}-B_{\lfloor z/3\rfloor}(i^0)\ge0$. Use the following inequalities, in **conditional** units, putting $Y_z=0$ at $b=0$.

```math
 \sum_{s=0}^1 B_s(i^0)+\sum_{z=0}^5 Y_z(i)\le\frac{K_i+e_i}{10^{16}\mu_i}. \tag{5}
```

Indeed, at a fixed realization let $A_s$ denote the active sum from classes prime to 3 in a parity and $L_z$ the additional sum specific to a region. The total on the left before averaging consists of $h(A_s)$ once per parity and increments $h(A_s+L_z)-h(A_s)$. Starting with the two parity sums together and adding each $L_z$ in turn dominates that total by increasing differences and $h(0)=0$. This gives (5) from the pooled hypothesis, on taking means and summing stages.

Replace every $X$ in the objective by the corresponding baseline plus excess. At each $b>0$ take the largest excess coefficient with zero included. Multiply (5) by it, subtracting that same coefficient from both baseline coefficients. At $b=0$ take the largest remaining baseline coefficient with zero included. Divide each selected coefficient by $\mu_i$ to give its price on the cell budget. Charge $E$ just once at the greatest price.

## 6. The numerical contradiction

Sum (1) with the 149 positive test multipliers. Round individual listed prices up at scale $10^{16}$. For each listed modulus maximize its combined benefit by enumerating the possible residues modulo $\gcd(m,12)$ with the stated restrictions. This is sufficient since the entire assignment question here is compatibility with a parity, a residue modulo 3 and a half. In particular a modulus divisible by 4 must make a single choice of half across all its whole and half tests. A missing label has zero benefit. Apply the analogous maximum to each tail group as proved above. No assignment deductions are used in this leaf.

The weight sum is 100000000000001. Here are bounds after division by that sum and multiplication by $10^{18}$, with outward rounding. All arithmetic prior to the final display other than the listed ceiling is exact.

| Term | Direction | Integer |
|---|---|---:|
| Required mass | lower | 68634542831350818 |
| Listed | upper | 40558341195079348 |
| Unlisted | upper | 74453442549195 |
| High cells | upper | 27987549612955744 |
| Shared error | upper | 12565734496230 |

The required mass exceeds the entire upper estimate by at least $1632846270301/10^{18}$, contradicting (1). See [the unrounded calculation enclosed between adjacent integers](single.txt).

## Reproduction

Use an unmodified `expanded/note-25` directory from [the release](https://github.com/sergiopereez/erdos-273/releases/tag/notes-1-25-v1), as in [the extraction instructions](../case375/README.md#replay). Only the Python 3 standard library is needed. No code from the archive or the earlier checker is imported or executed. From this directory run

~~~sh
python3 -B rebuild.py "$NOTE25" --workers 2
~~~

[rebuild.py](rebuild.py) reads the old multipliers as data. It checks signs, indices, permutations of the 517 labels, rank profiles, pure multiplicities, the calculation at 126 and the final inequality. It also checks the simultaneous matching of the whole and both half profiles and pure maxima across the 54 possible triples at 36, 72 and 108 in this signature. This finite comparison concerns the inputs to the weighted tests, without claiming that an arbitrary change of coordinates preserves an arbitrary cover.


## 7. A stronger certificate for the entire tree

In the rest of this section keep the eight initial classes and require the following placements of any listed classes present. At 10, 22, 30, 40, 42, 66 and 96 require even residues. At 28 and 60 require residues 0 modulo 4. **No assumptions about the region of 30, 42, 60, 66 or 96, or about the half of 40, are necessary.** Under the same budget hypothesis as in Section 1 this is still impossible. Deriving these placement restrictions from a bare signature uses other arguments and remains a separate dependency.

Indeed split on the half of 40. At each internal node split on the indicated modulus and use all three even regions, except that before any of regions 0 and 1 is distinguished it suffices to use 0 and 2. Interchanging ternary residues 0 and 1 on even numbers, keeping the other digits fixed, is a permutation on a common period which carries classes to classes of the same moduli. It preserves the given even class at 72 in region 2. Alternatively, the equality of the two regions' whole and half data suffices at the level of the comparisons. Missing labels can be inserted or assigned arbitrary compatible addresses for the upper bounds.

The same calculation applies to the 54 triples $(a,b,46-a+36j)$ with $a$ equal to 11 or 35, $b=2\bmod 8$ in the standard range modulo 72 and $j=0,1,2$. On the odd side 36 removes one of the two surviving progressions modulo 36. The class at 108 removes one third of the other. On the even side the progression at 72 has a single ternary address modulo 9. Inside its region it removes one of the three remaining half-1 columns in three of nine rows modulo 27. The checker groups **the entire tuple** of whole and two half records before sorting within each parity. Each record contains the sorted row widths and all 32 pure maxima divided by their respective periods. Thus one permutation carries all tests, including their common high variables, and no label may be assigned a different region in different tests.

The [previous certificate](../halves339/cert.json.gz) has 38 leaves. Ignoring every assignment record `W` leaves **31** strictly positive margins. For the other seven we found [new weights](replacement.json.gz) on the very same paths using 638 tests. The proof now uses **no assignment savings anywhere in these 38 leaves**. The earlier exclusions used to reach this tree can still use such savings. The new implementation has no routine for computing them.

| Half of 40 | Leaves | Final tests | Minimum margin rounded down at scale $10^{15}$ |
|---|---:|---:|---:|
| 0 | 21 | 2218 | 3559258371 |
| 1 | 17 | 1751 | 1632846270 |

Run the full calculation and the separate geometry checks with

~~~sh
python3 -B rebuild.py "$NOTE25" --all --workers 4
python3 -B geometry.py
~~~

Compare [all.txt](all.txt). Each line beginning with `replacement` follows the failed margin for the old weights after dropping the assignment terms. Each replacement must be used exactly once and every final margin must be positive. See [search and cross-check](replacements.md) for regeneration and a second replay with the previous code. The [geometric appendix](geometry.md) addresses two further points from the public review, the fraction $2/3$ in signature $(0,11)$ and the common charges on the reduced domain at $(11,0)$. Those arguments concern separate tests.
