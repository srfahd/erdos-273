# Exact local coverage by all remaining powers of 2 and 3

**Fahd AfwAllah** · 24 December 2026 · [Attribution and review status](../README.md#attribution-and-review-status)

Fix seven classes of the [Perez representative](https://github.com/sergiopereez/erdos-273/blob/ff658dfaf78d287990fbaa31e8f9812d2f5d7bf0/CASES.md) as follows.

| Modulus | 4 | 6 | 12 | 16 | 18 | 36 | 72 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Residue | 0 | 1 | 3 | 3 | 5 | 17 | 9 |

Call a point free if it misses the seven classes. Write $z=3(x\bmod2)+(x\bmod3)$ for its region. For a finite set of distinct even moduli $m=2^i3^j>72$, excluding 144, 216 and 288, choose one residue for each. This includes every possible selection of further 3-smooth moduli in [Erdős #273](https://www.erdosproblems.com/273), since 145, 217 and 289 are composite. A direct check gives the seven displayed moduli as the entire admissible list through 72 with no prime factors above 3.

**Theorem.** The following formulas give the maximum natural density in the integers of free points in a **single** specified region covered by the additional classes. No other assumption from the Perez notes is needed. The optimal residues can depend on the region. Class choices shared across regions may prevent simultaneous attainment.

Let $A$ consist of moduli with $j\le1$, $B$ of those with $i\le2$, and $C$ of all others. The first two groups are disjoint because $m>72$. Define
```math
a=\sum_{m\in A}\frac{\gcd(m,12)}m,\quad
b_k=\sum_{\substack{m\in B\\ i=k}}\frac{12}m \quad(k=1,2),\quad
b=\tfrac12 b_1+b_2,\qquad c=\sum_{m\in C}\frac{12}m.
```

* For $z=0,1,2,3$ the answer is $(a+b-ab+c)/12$.
* For $z=4$ the answer is zero.
* For $z=5$, put $\alpha=a/2$, $\beta_1=b_1/2$ and $\beta_2=b_2$. The answer is
```math
\frac16\left(\frac23\alpha+
       \left(\frac78-\alpha\right)\beta_1+
       \frac12\beta_2+\frac c2\right).
```

For example, the sharp density in region 3 for 96 and 108 is $1/54$, a loss of $1/864$ compared to their individual maxima. Adding 192 raises the sharp density to $5/216$, with a loss of $1/576$. With all 33 admissible moduli between 73 and one million the density in that region is $559972307/15479341056$.

## Coordinates

Inside a progression $x=r+hk$ with $h=12$ or $6$, use the low digits of $k$ at 2 and 3 as the two coordinates. A class modulo $m$ either misses the progression or prescribes a rectangle of relative area $\gcd(m,h)/m$. Its width is $2^{-d}$ and height $3^{-e}$, where $d=\max(0,i-\nu_2(h))$ and $e=\max(0,j-1)$. Any such rectangle can be chosen by the Chinese remainder theorem. The uniform digits are independent. All statements can be checked in a common finite period.

Whenever we place disjoint digit intervals within reserved cells on one axis, use the shortest words first. At each depth the available capacity is an integral number of cells of that depth. Thus the bound on total length suffices when every word is at least as long as the reserved prefix.

## The first four regions

Take $h=12$. Directly modulo 144, the free points of the four regions are the progressions with $r=6,10,2,9$ respectively, with just $9\bmod72$ removed from the last. Region 4 is covered by $1\bmod6$.

The $A$ classes are binary strips and the $B$ classes ternary strips. Before the possible removal, independence makes their combined relative area at most $a+b-ab$, since their respective unions have lengths at most $a,b$. Adding $C$ costs at most $c$ by subadditivity. We show simultaneous equality within the given region.

Split the $k$ coordinates into halves $X_0,X_1$ by parity, and thirds $Y_0,Y_1,Y_2$ modulo 3. The possible deletion is exactly $X_0\times Y_0$. Summing geometric series gives
```math
a\le \sum_{i\ge7}\frac4{2^i}+\sum_{i\ge5}\frac4{2^i}=\frac5{16},
\qquad b\le\sum_{j\ge4}3^{1-j}+\sum_{j\ge3}3^{1-j}=\frac29 .
```
Place $A$ disjointly in $X_1$ and $B$ disjointly in two children of $Y_1$, possible since each ternary depth is at least two. This leaves one child of height $1/9$.

For $C$ we have $d=i-2\ge1$ and $e=j-1\ge1$. There is at most one class for each pair.

* When $d=1$, necessarily $e\ge3$ since $6\cdot12=72$ and $18\cdot12=216$ are excluded. Use $X_0$ across the reserved child of $Y_1$, with total required height at most $1/18$.
* When $e=1$, necessarily $d\ge3$ since $144$ is excluded. The widths sum to at most $1/4$. Use one of the two quarters of the full binary axis inside $X_0$, times $Y_2$.
* For $d,e\ge2$ use the other quarter times $Y_2$. For each $e$ reserve two bands of height $3^{-e}$. One band takes $d=2$ and the other all $d\ge3$, whose widths sum to at most $1/4$. The total height required is at most $2\sum_{e\ge2}3^{-e}=1/3$.

All mixed rectangles are disjoint and avoid the earlier strips and the deleted rectangle. This proves sharpness.

## The remaining odd region

Consider $R=5\bmod 6$. Use independent binary and ternary coordinates within $R$, with each axis of conditional mass one. Write
```math
 X_0=1\bmod4,\qquad X_1=(3\bmod4)\setminus(3\bmod16),
 \qquad Y_0=2\bmod9,\qquad Y_1=8\bmod9 .
```
The free set is $(X_0\times Y_0)\cup (X_1\times(Y_0\cup Y_1))$. Indeed the class at 18 removes the remaining ternary child, the class at 36 removes $X_0\times Y_1$ and the class at 16 excludes $3\bmod16$. The two binary widths are $1/2$ and $3/8$.

For the upper bound, the moduli with $j\le1$ cover binary strips of total width $x\le\alpha$ within $X_0\cup X_1$. They cover at most $2x/3$ of the conditional free set, expressed as a fraction of $R$. Every ternary strip from the group with $i=1$ has at most $7/8-x$ available width after them. The group with $i=2$ can use at most width $1/2$ and each mixed class can use at most its full area. Since $\beta_1\le1/18$, the resulting bound increases with $x$.

For equality, summing geometric series gives $\alpha\le5/32$, $\beta_1\le1/18$ and $\beta_2\le1/6$. Place the $A$ strips disjointly in $7\bmod8$, of width $1/4$ inside $X_1$. Place the $i=1$ and $i=2$ families in disjoint ternary intervals within two children of $Y_0$, using $X_0$ for the $i=2$ family. Their total height is at most $2/9$ and each has ternary depth at least two. This leaves an entire child of $Y_0$, of height $1/9$. In each such packing, assign shorter words first. At a given depth the remaining capacity is an integral number of intervals of that depth and suffices by the total mass bound.

For the mixed moduli put $d=i-1$ and $e=j-1$. Their widths and heights are $2^{-d},3^{-e}$. At $e=1$ all have $d\ge4$. Their total width is at most $1/8$ and they fit in $(11\bmod16)\times Y_1$. Place all remaining rectangles in $X_0$ times the reserved child of $Y_0$. Divide $X_0$ into its two children, each of width $1/4$.

* On the first child, $e=2$ only requires $d\ge3$ since $216$ is excluded. Its total width is at most $1/4$.
* On the second child use two bands of height $3^{-e}$ per $e\ge3$. One takes $d=2$, the other all $d\ge3$. Their total height is at most $2\sum_{e\ge3}3^{-e}=1/9$.

The Chinese remainder theorem realizes every selected rectangle. All charged mixed areas are disjoint from one another and the earlier strips, giving equality.

## Examples

Run `python3 -B patterns/pack.py` from the repository root. It constructs the placements for regions 0 through 3 in the three examples above and on a larger test set without the primality condition. It checks every intersection and projection by the Chinese remainder theorem. The [other construction](odd.py), run with `python3 -B patterns/odd.py`, checks region 5 independently. It gives density $275018077/7739670528$ for the 33 admissible moduli. The formulas and the case of arbitrary sizes follow from the argument above.

## Simultaneous optimum over all regions

There is also a simple global answer when the extra classes can be assigned freely to any regions. We may additionally fix any subset of $10,22,28$ with **even** residues. Free now means avoiding the seven fixed classes and these additional fixed classes. Let $\lambda$ be the product starting at one, with factors $4/5$ if 10 is present, $10/11$ if 22 is present, and $6/7$ if 28 is present with residue 2 modulo 4.

**Corollary.** For the same set of new moduli as in the theorem the maximum density covered on the free set equals
```math
\sum_{m}\frac1m-
(1-\lambda)\sum_{j=0}\frac1m-
\frac18\sum_{i=1}\frac1m .
```
The two restricted sums refer to the exponents in $m=2^i3^j$.

A pure power of two assigned to $2\bmod 4$ keeps exactly a $\lambda$ fraction of its mass, by independence at 5, 11 and 7. A residue divisible by four hits no free points. For an odd residue, region 4 is unavailable. At $1\bmod4$, at most a third of the original mass is available in region 3 and a ninth in region 5. At $3\bmod4$ only region 5 is available. Thus the odd fraction is at most $4/9<48/77\le\lambda$. A class with $i=1$ fixes its region and uses both binary children modulo four. In an even region or in region 3 at least half the class is lost. In region 5 at least one eighth is lost to the class modulo 16. The sum in the display follows by the union bound.

For equality put the pure powers of two in disjoint binary strips in $2\bmod4$, which has enough space since $\sum_{i\ge7}2^{-i}=1/64$. Put all $A$ classes with $j=1$ and all $C$ classes into region 3 using its construction, now with no $B$ classes there. Put all $B$ classes into region 5 using its construction, now with no $A$ or $C$ classes there. The three groups have disjoint regions of activity and attain all individual maxima. This optimizes the **sum over regions**. It does not attain the separate region maxima simultaneously.

In particular, for the eight fixed residues of the representative including 10 even, the original gaps have density $244/720$. Take all 33 further admissible 3-smooth moduli through one million. The [example check](pack.py) gives the exact minimum remaining density $22788449393/77396705280$. Later classes involving new prime factors can still cover some of these points.
