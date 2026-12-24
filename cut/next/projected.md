# No 127-smooth cover in Erdős problem 273

**Fahd AfwAllah** · 24 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

**Theorem.** A finite system of residue classes with pairwise distinct
moduli $m=p-1$, $p\ge5$ prime, all having largest prime factor at most
127, cannot cover the integers. More generally, under the split measure
below, for every placement the probability of avoiding all classes through
127 exceeds **0.000054556525**.

Use the [normalization, weights and forest test](../../weights/README.md)
and [additional small-modulus discount](../README.md) with the same
parameters, extending $(a_{127},b_{127})=(2.68,2.40)$. Insert arbitrary
classes for missing admissible 7-smooth moduli through 10,000. The
calculation gives a lower bound for escape even after this enlargement.
The [first-crossing argument](../../dozen/README.md#2-first-crossings)
gives $R<1.192397280889068$ and $\Delta=0.007216837414640780$. The
verification below certifies the required discount $t=0.185235$ and hence
```math
\Pr(\text{escape through }127) \ge 1+t-R+\Delta >0.000054556525.
```
Applying the [private-point argument](../../SMOOTH.md#5-a-common-largest-prime-power)
to a minimal subcover therefore forces at least $q$ classes at one largest
prime factor $q\ge131$ and the same exact valuation, with a common point
after division of their moduli by $q$. The existence of a finite cover
with no restriction on prime factors remains open. The [bounded family
argument](family.md) locates a group of at least 131 classes with one
of two possible valuations each.

## A survivor correction when one projected phase is known

Keep the small-class calculation in the [113 proof](../README.md) unchanged.
For each fixed layer $Y$ the large-prime payment need only be made where all
small-prime classes are absent. In particular we may use the smaller indicator
$1_Y 1_{A^c}$, where $A$ is **one** class among the 81 remaining moduli.
The weighted bound on the union of the small classes itself still uses the
original layers. Indeed, after charging this union, any point that still
requires a hit at a later stage is outside $A$.

Fix $d=\gcd(m,5040)$ and the phase $r\pmod d$ of $A$.
We use moduli with $m/d=p^i>1$ a prime power. Put
$`E=\{x\bmod5040:x\equiv r\pmod d\}`$. The class requires $E$ and one prescribed
tuple of $i$ additional digits at $p$ above those of $5040$.
In the row comparison with row modulus $h=6$ or $12$, compress these extra
digits before the grid digits. For $x\in Y\cap E$, all but one tuple survive.
Sorting the digits moves the one missing tuple to $(p-1,\ldots,p-1)$,
independently of its initial position. This follows by considering the
unique line with a missing element at each sort. For $x\in Y\setminus E$
all tuples survive. All requirements on the extra digits go to zero as
usual. The subsequent grid sorts therefore give the compressed $Y\setminus E$
for the last tuple and the compressed $Y$ for all other tuples. The first
compressed indicator is pointwise bounded by the second since each digit
sort preserves inclusion.

For a shell $g=\gcd(T,5040/h)$ and row $s$, write $c_{g,s}$ and $z_{g,s}$
for the respective hundredth counts of the original layers and the layers
with $E$ removed. When $\nu_p(g)<\nu_p(5040/h)$, the initial zero run at $p$
ends within the grid. Even conditional on the full valuation product $T$,
the extra digits are independent uniform, giving probability $1/p^i$ to
the last tuple. In this case use
```math
c'_{g,s}=c_{g,s}-\left\lfloor(c_{g,s}-z_{g,s})/p^i\right\rfloor.
```
Otherwise take $`c'_{g,s}=c_{g,s}`$, using inclusion. This gives an upper
bound at every retained state and respects the same row budget. All
omitted states can keep their previous charges. The same calculation
applies after conditioning on the first digit in the later powers test.
Both the six- and twelve-row tariffs therefore apply directly at $c'$.
No change is made to any scalar credit, first crossing or tail.

## Several projected phases

The above bounds can be used simultaneously. In a layer take the true
indicator of the points of $Y$ avoiding **all** small classes. This
indicator depends on a finite number of digits. In the digit comparison
use one fixed order of the extra small-prime digits before sorting any
grid digits. For each of the single-class indicators the sorts on
irrelevant extra digits leave the indicator unchanged. The true indicator
is bounded pointwise by each single-class indicator, and the same holds
after each sort, since a line with fewer ones becomes a shorter initial
segment. All class requirements are sent to the same zero digits.

Consequently, conditional on any state and row, the price of the true
sorted indicator after summing layers is bounded by the **minimum** of
the corresponding single-class price bounds. We may take this minimum
separately in every cell of each table. This step uses a common sorting
order before taking conditional expectations. It does not require the
unknown extra digits of the small classes to be independent.

For each modulus in the additional test, root the [small-class
forest](../../branches/README.md#3-conditioning-a-forest) at that vertex.
At a given phase, its dynamic-programming value plus the optima in the other
components is a lower bound for the small-class loss on every completion.
This value includes the loss of the phase itself relative to its maximum.

The calculation in [projected.hpp](projected.hpp) takes the positive part
of the original fee minus the new bound at each phase. We retain the
original option since it continues to apply. If the forest loss plus this
saving pays the deficit then this phase is excluded on every completion.
The saving need not be computed if the forest alone suffices.
The tested moduli are $96,150,196,108,100,162,192,250,256$.
For their remaining phases, apply the
[conditional search](../conditional.hpp) to the small-class union
**without** any forest deduction. Use the largest of the fee savings on
each path, including only assigned vertices. Once the first seven
projections have been assigned, evaluate one more fee using the cellwise
minimum for $96,100,108,150,162,192,196$. Again take the largest
guaranteed saving. No two fee savings are added.

## Reproduction

From the repository root with Python 3.10+ and a C++17 compiler supporting
signed 128-bit integers, assertions and signed-overflow trapping, run

    python3 -B -m cut.next.check --jobs 5

The recorded stage and crossing inputs are the same as in the
[earlier checks](../README.md#4-verification-and-limitations) and the
[127 diagnostic](README.md). Add `--rebuild` to regenerate the inputs,
including all earlier stages, and compare them to the stored values.
The last crossing uses 445,917,283 nodes. Its largest tested number is
at most $127\cdot113\cdot4\cdot10^{11}+1<2^{53}$, with no more than
$30+\lfloor\log_2(4\cdot10^{11})\rfloor+1<70$ floors per path.
The largest power of 127 through $10^8$ is $127^3$. The
[split numerator bound](../../SMOOTH.md#2-finite-arithmetic-with-infinite-powers)
is $(12700+268)268\cdot30000\cdot127^3<2^{63}$.
The additional stage uses the same upward allowance of 72 probability units.

The prefix enumeration and initial pass use the main table. The next
pass uses the fitted table and the original conditional test. Each retry
starts again from all 16 phases of the root and covers all choices of 180
and 210, even though a failed attempt stops at its first open child.
The final combined table concatenates the reference lists and the
corresponding proposals at each prime, after checking equality of the
credits, which are used once. Any proposed tariff is valid on every input
matrix. The projected test uses up to 32 references at the original counts
and two at the single-class counts, with four at the joint counts. The branch decisions use checked integer
arithmetic. Counts may vary with the platform and order of testing.

In the [five-batch run](../../checks/projected127.txt), the prefix visited
93,782 nodes and returned 8,443 roots. The table gives the visits at depths 16, 17 and 18, with failures
in parentheses. At depth 16 or 17 failure of a test leads to further
branching. At depth 18 the whole root then goes to the next pass.

| Pass | Core | After 180 | After 210 |
|---|---:|---:|---:|
| Main | 8,443 (467) | 5,218 (400) | 3,129 (136) |
| Fitted | 136 (96) | 1,886 (392) | 12,476 (23) |
| Combined with projected phases | 23 (23) | 656 (226) | 4,254 (0) |

The certificate requires zero unresolved roots. It does not depend on
these intermediate counts.

## Direct check of projected survivor counts

[projectaudit.cpp](projectaudit.cpp) evaluates the actual `grid`, `adjust`
and `combine` functions. Its comparison counts survivors directly on
an enlarged period. For each of the nine moduli it tests six placements
with four overlapping layers, on both six and twelve rows. It also checks
one simultaneous placement of the first seven projected classes on each
row system, using the full period 6,350,400. The fixed seed makes the
sample reproducible.

The reference calculation removes the actual classes, sorts each digit
line by counting ones and retains all zero-run lengths through the new
digits. It compares every extended shell average to the bound for the
corresponding original shell. For a single class, when the zero run ends
within the grid, it also checks that rounding adds less than one unit.
These tests cover the projected counts only. They are separate from
the proof and do not verify the tariff generation or the prefix search.

From the repository root run

~~~sh
work=$(mktemp -d)
c++ -std=c++17 -O3 -ftrapv -fsanitize=undefined cut/next/projectaudit.cpp -o "$work/projectaudit"
"$work/projectaudit"
~~~

The check passed 43,488 single-class and 3,456 joint comparisons. In 3,856
comparisons the projected estimate improves the original bound. As a
negative control, reducing each positive bound by one integer unit fails
46,089 comparisons.
