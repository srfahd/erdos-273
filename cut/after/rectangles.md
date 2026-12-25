# The conditional bound on the remaining digits

Use the [127 calculation](../next/projected.md) through the additional
[stage at 131](README.md). Keep the same tariffs, weights, shell
comparisons and discount tests. Only the last pass uses the following
refinement of the conditional small-class bound.

## A rectangular set of available digits

Fix a residue $x$ modulo $Q=5040$ and condition on it. The four extra
coordinates at primes $2,3,5,7$ are independent uniform on sets of sizes
$`C_p=32,81,25,49`$ respectively. For each of the 81 remaining small
moduli let $d=\gcd(Q,m)$, $f=m/d$ and $`f_p=\gcd(C_p,f)`$.
Here $`f\mid\prod_p C_p`$ and the sizes are pairwise coprime. A class
of projected phase $r$ vanishes unless $x\equiv r\pmod d$.
On a matching residue it selects a Cartesian product with $`C_p/f_p`$
values on coordinate $p$, by CRT.

The search assigns only classes whose extra factor $f$ is a prime
power or one. If a matching assigned class has $f=1$, the whole fibre
is charged and all further charges there vanish. Otherwise each assigned
class that matches $x$ uses one coordinate. Let
```math
 z_p=\min\left(1,\sum_{\substack{m\text{ assigned and matching}\\f>1,\ f=f_p}}1/f\right).
```
Enlarge the union of the selected sets on coordinate $p$ to a set of
size $`C_p z_p`$. This can be done separately for each $x$, since the
sum of the original sizes bounds the union size. The enlarged union on
the fibre has mass $`1-\prod_p(1-z_p)`$. Its complement is a rectangle.
Each further matching class, including one using several coordinates,
meets this rectangle in mass at most
```math
 D_m(x)=\prod_p\min\{1-z_p,1/f_p\}.
```
Thus the enlarged union mass plus the sum of these additional bounds
dominates the actual union on every fibre. No consistency among the
enlargements on different fibres is needed. The projected phase for
each remaining class is kept fixed when summing over $x$.

For a matching class using only coordinate $p$, the increment in the
enlarged union mass on assigning it equals
$`\min\{1-z_p,1/f\}\prod_{s\ne p}(1-z_s)=D_m(x)`$.
For $f=1$ the same conclusion follows from charging the entire
remaining fibre. The increases telescope along a branch, even though
the enlarged sets need not be nested. Previously charged maxima can
therefore be replaced by these increments for the assigned classes.
For the unassigned classes take the maximum over each projected phase
of the sum of the weighted $`D_m(x)`$. Retaining the old maximum for a
class also works since $`D_m(x)\le 1/f`$.

## Why both estimates can be used in the same inequality

This supplies a short check of the interaction asked about in [review DSTHRB](https://erdosproblemaday.com/submission/dsthrb). Fix a completion of all phases and a layer $Y$. Let $B$ be the **actual** small-class union in that layer. The two quantities that enter the loss bound are the mass of $B$ and a nonnegative later-stage payment on $Y\setminus B$.

1. For the first quantity fix a base residue. A union of one-coordinate sets can be enlarged on each coordinate to its capped sum of lengths. The complement of their union is the product of the remaining sets. Intersecting it with a new class takes at most the smaller of the two lengths in each coordinate. This gives the product bound above. For each further one-coordinate assignment the product is the exact increase of the numerical upper bound, since only that coordinate's remaining length changes. Summing these increases telescopes. Use the union bound inside the last rectangle for all unassigned classes.
2. For the second quantity use $Y\setminus B\subseteq Y\setminus A$ for each actual small class $A$ restricted to the layer. The common digit sorts preserve each inclusion line by line. Thus the conditional payment on the true survivors is bounded above by each of the [single-class estimates](../next/projected.md#several-projected-phases) and hence by their minimum. This remains true when the minimum is taken separately for each state.

For this **same completion** the sum of the two upper bounds dominates the sum of the two losses. Averaging over the base residues and layers preserves the comparison. Replacing the survivors in step 2 by the complement of the enlarged union would go in the wrong direction. The implementation uses that enlargement only in step 1.

## Implementation and replay

In [conditional.hpp](../conditional.hpp), the option `RECTANGLES` caps
each one-coordinate increment by the available length on that coordinate.
Starting at depth seven it also replaces the old individual maxima for
the 13 classes with mixed extra factors. The grid scale is
$32\cdot81\cdot25\cdot49=3175200$. The one-coordinate calculation divides
out a full coordinate size before multiplying by the smaller width.
This division is exact by construction. A product with a grid weight
at most 100 fits in a signed 32-bit integer.

The [projected tariff savings](../next/projected.md) refer throughout to
the original classes. The enlargement here is only used for the
small-class union estimate. No additional discounts on the tariffs
are inferred from the enlargement.

At a complete 18-phase prefix, [verify.cpp](../../branches/verify.cpp)
tries up to eight policies in increasing order of their one-reference
forest deficits, breaking ties by policy index. For these attempts it
uses 32 references and a node limit of 90,000 per conditional search.
A timeout always returns failure. Earlier passes and the prefix search
are unchanged. A retry restarts from the full 16-class root and checks
all its children. The final assertion requires every root to close.

From the repository root run

    python3 -B -m cut.after.check --jobs 5

The optional `--rebuild` also verifies the stored stages, payments
and first crossings through 131. The integer `--target` is the desired
discount in millionths. A positive nominal margin alone does not
certify escape.

### Direct checks on the final conditional step

[rectaudit.cpp](rectaudit.cpp) tests 160 configurations of available
widths for each of the 81 moduli, including the 13 with mixed factors.
Use one positive grid weight and one unassigned modulus. Count multiples
in the remaining coordinate slots directly, test the resulting gain,
and then require failure for a gain one unit larger. The 12,960 comparisons
check this step in isolation. The complete prefix run is separate.

~~~sh
c++ -std=c++17 -O3 -ftrapv -fsanitize=undefined -fno-sanitize-recover=all cut/after/rectaudit.cpp -o /tmp/ep273-rectaudit
/tmp/ep273-rectaudit
~~~
