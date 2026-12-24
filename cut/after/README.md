# No 131-smooth cover in Erdős problem 273

**Fahd AfwAllah** · 24 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

**Theorem.** No finite family of residue classes with pairwise distinct moduli $m=p-1$, $p\ge5$ prime, can cover the integers if every prime divisor of every modulus is at most 131. There is no upper bound on the moduli in this statement. For the split measure specified below, the mass avoiding all classes through 131 exceeds **0.000161060055** for every placement.

This is a computer-assisted partial result on [problem 273](https://www.erdosproblems.com/273). The existence question with unrestricted prime factors remains open.

## Proof

Use the [normalization and weighted prefix inequality](../../weights/README.md), the [small-modulus discount](../README.md) and the [projected survivor calculation](../next/projected.md). Extend the latter measure with $(a_{131},b_{131})=(2.68,2.40)$. As in that argument, insert arbitrary classes for absent admissible 7-smooth moduli through 10,000. Escape after this enlargement implies escape for the original system.

The [additional stage](stage131.txt), [payment replay](pay131.txt) and [first crossings](cross131.txt) give $R<1.194496852263700$ and $\Delta=0.008314133506312984$ in the [first-crossing inequality](../../dozen/README.md#2-first-crossings). The [divisor correction](extra.md) gives a separate deduction $E=0.000160778813235128$. It leaves the placement tests unchanged.

At $t=0.186183$ the exhaustive calculation below verifies the required discount. The last pass uses the [rectangular refinement](rectangles.md). Conditional on each base residue, enlarging the coordinate sets already used gives an upper bound on the space occupied. One can then charge each further class only up to the product of the available widths intersected with its coordinate restrictions. The projected tariff reductions always refer to the original classes. Thus the prefix inequality yields
```math
\Pr(\text{escape through }131)\ge 1+t-R+\Delta+E>0.000161060055.
```
Positive escape contradicts a cover supported on those primes.

The [private-point argument](../../SMOOTH.md#5-a-common-largest-prime-power) on a minimal subcover forces at least $q$ classes with the same largest prime factor $q\ge137$ and the same exact valuation. Independently, the [exterior estimate](family.md) forces a bounded family of at least **137 disjoint classes**, with common largest prime factor in $[137,5\cdot10^{11})$, moduli below $10^{148}$, and valuations one or two. The primes in these two conclusions may differ.

## Exhaustive verification

The [five-batch run](../../checks/rectangles-full131.txt) visits 136,004 normalized prefix nodes, leaving 19,458 roots. The first and second passes use the same tests as at 127. Each retry starts from the original 16-class root and covers all continuations, including siblings of the first failed pair. Entries give visits with failures in parentheses. A failed test in either of the first two columns leads to more branching. Only failure in the last column sends a root to a retry.

| Pass | Core | After 180 | After 210 |
|---|---:|---:|---:|
| Main | 19,458 (1,709) | 18,272 (2,382) | 21,693 (630) |
| Fitted | 630 (455) | 8,316 (2,687) | 84,983 (163) |
| Combined with rectangles | 163 (163) | 4,869 (2,436) | 81,573 (0) |

From the repository root with Python 3.10+ and a C++17 compiler supporting signed 128-bit integers and overflow trapping, run

~~~sh
python3 -B -m cut.after.check --jobs 5 --rebuild
c++ -std=c++17 -O3 -ftrapv cut/after/extra.cpp -o /tmp/ep273-extra
/tmp/ep273-extra 131
python3 -B -m cut.after.family
~~~

Omitting `--rebuild` reuses stored stages, payment replays and crossing data. The separate [divisor](../../checks/extra.txt) and [exterior](../../checks/family137.txt) logs give the numbers used above. The choice of tariffs and traversal order can affect visit counts. Every root must close.

## Development tests on 21 placements

This diagnostic extends the [uniform 127 calculation](../next/projected.md)
by one stage, retaining the same multipliers and the same compositeness
screen through 127. At the smallest target in millionths with positive
nominal escape, $t=0.186183$, the [131 stage](stage131.txt) and
[first crossings](cross131.txt) give $R<1.194496852263700$ and
$\Delta=0.008314133506312984$. The corresponding nominal margin
$1+t-R+\Delta$ is about $2.8124\cdot10^{-7}$. This was the target before the divisor correction and the full placement verification.

Use the same [21 fixed inputs](../next/phases.txt) as in the
[earlier experiment](../next/README.md). Each consists of the 16 core
phases followed by the choices modulo 180 and 210. Apply the combined
tariff list and the single and joint projected-phase tests. The [recorded run](../../checks/probe131.txt)
leaves seven inputs open, numbered 4, 6, 10, 12, 16, 19 and 21.
For each unresolved row the last number is a tested forest deficit in units
of $1/(100H)$, with $H=16003008000000000$. It measures neither the
remaining deficit after partial conditional search nor the best achievable
bound. Closing these particular inputs would still leave the other
placements to be checked.

The crossing traversal uses 512,149,315 nodes, including 445,917,283 leaves.
The input to the compositeness test is at most
$131\cdot127\cdot4\cdot10^{11}+1<2^{53}$ and the probability calculation
uses at most $31+\lfloor\log_2(4\cdot10^{11})\rfloor+1=70$ floors per
path. The greatest power of 131 through $10^8$ is $131^3$ and
$(13100+268)268\cdot30000\cdot131^3<2^{63}$. The
[reverse replay](pay131.txt) checks the finite payments.

From the repository root run

    python3 -B -m cut.after.probe --rebuild

Omitting the flag reuses the recorded data. The flag checks the
additional stage, payment replay and crossing only.

### With the conditional rectangle bound

Append `--rectangles` to the command above to try [the new conditional estimate](rectangles.md), including the eight-policy retry. It closes [all 21 fixed inputs](../../checks/rectangles131.txt). This comparison tests the specified 18-tuples only. The [full search](check.py) branches over every 16-class root that reaches the first pass, then over all its remaining children.
