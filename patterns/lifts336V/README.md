# Private residues of 112 and 336 in the progression of 42

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and hypotheses of the regional theorem](../frontier64V/README.md#conditional-theorem). Thus the geometry is `555T` with orientation `111` in `0100100`, 150 lies in the progression $R_0$ of 30 and 210 in the progression $R_1$ of 42 modulo 6. The first witness set $A$ is proper.

**Both 112 and 336 have a private point in $R_1$.** Both differ from 28 and 42 modulo 7. Their residues modulo 112 are different.

Let $P_m$ be the set of residues modulo 2016 of points in $R_1$ covered by $m$ alone. The following bounds hold for each of $m=112,336$. In the table a 1 denotes absence of the indicated modulus. The final column counts subsets of six positions passing just the test below.

| 672 | 1008 | 2016 | Lower bound on $\lvert P_m\rvert$ | Subsets |
|---:|---:|---:|---:|---:|
|0|0|0|1|63|
|0|0|1|2|57|
|0|1|0|2|54|
|0|1|1|3|30|
|1|0|0|2|49|
|1|0|1|4|16|
|1|1|0|4|16|
|1|1|1|6|1|

In particular, if all three auxiliary moduli are absent there are **twelve distinct private residues modulo 2016** in $R_1$ for these two classes together. Neither can then agree with 126 modulo 7.

At the other extreme, suppose $\lvert P_{112}\rvert=\lvert P_{336}\rvert=1$. Then **112, 336, 672, 1008 and 2016 all have private points in $R_1$, agree with 28 modulo 4 and have pairwise distinct residues modulo 112**. Removing all five classes exposes between five and eight residues modulo 2016 in $R_1$.

## The two exchanges

By [the regional theorem](../frontier64V/README.md) and [the simultaneous placements](../proper111/README.md), 112 and 336 both lie on the half of 28, and 336 is in $R_1$. It has a [private point](../place336V/README.md#conditional-theorem), since deleting a redundant 336 would preserve every fibre in $R_0$. Thus 336 cannot be contained in 112. Each trace in $R_1$ is a single class modulo 336 since $\operatorname{lcm}(112,6)=336$. The traces are disjoint.

Work on [common fibres fine enough for all changes](../sixReserves/README.md#monotonicity-under-additions). The five moduli in the theorem all have type 7 in the [grid test](../liftR1/README.md#two-tests-on-the-same-grid). Their binary and ternary exponents are $(4,0),(4,1),(5,1),(4,2),(5,2)$ respectively. Their successors are prime. Changing only these moduli preserves the frame, word, geometry, orientation, 150 and 210. The set $V$ and counts $r,l,k$ in the first test stay fixed. If the count $t$ of active columns on every fibre in $R_0$ stays the same or increases, every old failure of the first test is still a failure. Thus $A$ remains proper and the regional theorem applies to any new cover. No preservation of the second witness set is required.

Suppose the residues of $P_m$ can be covered using one class at each of some absent auxiliary moduli, all in $R_1$. Add these classes.

* For $m=336$, delete 336. This preserves coverage and changes nothing in $R_0$. The regional theorem requires 336 to occur.
* For $m=112$, put 112 on the reduction of the old 336 and put 336 on the old trace of 112 in $R_0$. The new 112 covers all of the old 336. The new 336 covers the old 112 in $R_0$, providing a column on every fibre there that lost one. In $R_1$ only the private points of 112 could still need coverage and the added classes cover these. The third odd progression is covered by the frame class at 6. This is a cover with 336 in $R_0$, contradicting the regional theorem.

The empty collection of added classes is allowed. Hence neither $P_m$ is empty. Agreement with 28 or 42 modulo 7 would cover the entire trace by that class, proving the digit assertions.

## The six positions

Within a fixed trace modulo 336, the six lifts modulo 2016 form a $2\times3$ array. A residue modulo 672 specifies a row and one modulo 1008 specifies a column, by the Chinese remainder theorem. The two exchanges prove that $P_m$ cannot be covered using one row if 672 is absent, one column if 1008 is absent and one cell if 2016 is absent, combining the available choices.

To reproduce the table, for each subset of the six cells try the two possible rows, the three columns and the six cells for the available moduli, leaving the other choices empty. Discard a subset whenever it lies in one of these unions. Take the smallest cardinality among the remaining subsets. With all three choices available one can cover the complement of any one cell by taking the opposite row, one of the other columns and the remaining cell. Both arrays must therefore be full. Since [126 lies in the same progression](../force126T/README.md), agreement with it modulo 7 would cover an entire column, as $\operatorname{lcm}(126,336)=1008$.

## Concentration in one lift

Let $d$ be any auxiliary modulus. Suppose both private sets are singletons. The table forces $d$ to occur.

First put 336 over the old $d$ by reducing its residue modulo 336. Put $d$ on the reduction of the private residue of 336. This covers the old $d$ completely, including any intersection with the old 336, and covers the private points of 336. Since $336$ divides $d$, every column removed in $R_0$ has a replacement. The regional theorem puts this new 336 in $R_1$ on the half of 28. Its private point implies that the old $d$ differs from 112 modulo 112.

Next, if the old $d$ agreed with the old 336 modulo 112, carry out the exchange for 112, using $d$ on its private residue. The new 112 covers both old classes at 336 and $d$. Both were in $R_1$, so no additional column is lost in $R_0$. This gives the same contradiction as before. Each auxiliary class therefore projects outside both original residues modulo 112.

Finally suppose two auxiliary classes $d,e$ agree modulo 112. Repeat the first exchange with $d$. Since both classes were in $R_1$, the new 336 contains the old $e$. Delete $e$. All changed classes are disjoint from the class of 112. The set $P_{112}$ is still a singleton, impossible by the table with $e$ absent. This proves pairwise distinctness. Deleting any redundant auxiliary would give the same contradiction, so each has a private point.

The five traces are disjoint in $R_1$. The points exposed there by joint deletion are consequently the union of their private points. The five respective numbers of occupied lifts are $1,1$, between 1 and 3, between 1 and 2, and 1. This gives the claimed bounds.

[A joint exchange](joint.md) also bounds the residues exposed by removing several classes at once and treats two refinements to periods 4032 and 8064.

## Finite checks

The [audit](audit.py) checks all 3,024 ordered pairs of disjoint traces, 3,696 possible transfers to 336 and the 512 combinations of subsets and absences. See [the transcript](audit.txt). A [second check](reviewLifts.py) enumerates directly on residues modulo 2016 and tests the projection collisions. See [its transcript](reviewLifts.txt). The proof of monotonicity of the first test is independent of the enumeration.

~~~sh
python3 -B audit.py | diff -u audit.txt -
python3 -B reviewLifts.py | diff -u reviewLifts.txt -
~~~

With [the external inputs](../oneFull/README.md#running-the-22-tables-together) one can also check the types in the mixed list loaded for the regional proof.

~~~sh
python3 -B reviewLifts.py "$NOTE25" "$UPDATE" --signed | diff -u reviewLifts.txt -
~~~
