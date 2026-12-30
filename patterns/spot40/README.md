# A private point of 40 in each large region in 555T

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem), word `0100100` and [geometry `555T`](../loss0100/README.md#geometry). Use the original progressions $R_0,R_1$ of 30 and 42 modulo 6 respectively. Assume 150 lies in $R_0$ and 210 lies in $R_1$.

**In all eight orientations 40 has private points in both regions.** In particular its digit modulo 5 differs from those of 10 and 30. If 40 and 60 agree modulo 4, their digits modulo 5 differ as well.

## Proof

Use [126 with 42](../force126T/README.md) and the [transformed regions and orientation bits](../even210/README.md#physical-lengths). Write $s,h,p$ for the quarter of 40, the half of 60 and the half of 100 respectively. Normalize 28 to the even quarters, $s$ to 0 or 1, and 126 in region 1 to third 0. No condition on the digits of 70 and 210 at 5 is required. Neither 150 nor 210 is shortened anywhere.

Suppose 40 has no private point in $R_i$. Remove its trace from that region. Every point remains covered, since only points already covered by other labels have been removed. This is a local modification of the sets entering an inequality. It requires no new modulus in the covering system.

On the same physical fibres in region $z$ with binary eighth $q$ and ternary ninth $j$, the individual lengths at 5, 7 and 11 before marking are

```math
\begin{aligned}
1000a &=200+240[z=0]+40[q\bmod2=p]\\[1pt]
&\qquad+200[z\ne i][q\bmod4=s]+200[z=0][q\bmod2=h],\\[1pt]
7b&=[q\text{ even}]+z(1+[3\mid j]),\qquad 11c=1+z .
\end{aligned}
```

At 5 count 10 on both regions, 30 and 150 in region 0 for the term 240, then 100, the retained part of 40 and 60. At 7 use 28, 42 and 126. At 11 use 22 and 66. Mark 70 in each large region and 210 in region 1. Use [the individual marked events](../joint378/README.md#joint-bound) with $g=1$ throughout, $n=1+z$ and no mark at 11. Use [the binary and ternary sorts](../octQ0/README.md#tests-at-depth-four) after computing these physical lengths.

In every test in region $i$, [the checker](check.py) moves 40 to the end of the mixed order and sets its charge to zero. This gives exactly the order on the remaining labels, by [the sublist calculation](../rederive339/README.md#compression-and-one-hand-calculation). The other large region retains 40 at its original address. The small-region computations are unchanged.

Each of the sixteen comparisons, indexed by $shp$ and $i$, has positive normalized margin. The minima in units of $10^{-15}$ are 303,523,760,838 in the [fast](fast.txt) and 303,523,760,839 in the [signed](signed.txt) evaluation. This excludes every proposed deletion. Equality of digits at 5 with 10 or 30 would cover the entire trace of 40 in $R_0$. With matching halves the same holds for 60.

## Reproduction

The [audit](audit.txt) enumerates 503,552 projected residues and independently checks the physical counts, rank profiles and mixed orders of 1,304 tests, including 258 in the region of omission. Use [the same inputs and accelerators](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
~~~
