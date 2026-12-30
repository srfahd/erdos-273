# Joint positions of 280, 336, 420 and 462

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the hypotheses of the comparison at twelve moduli](../batchSmallDV/README.md#conditional-theorem). In particular 250 is even or absent in word `0100100`, geometry `555T`, orientation `111`, with 150 in the progression $R_0$ of 30 and 210 in the progression $R_1$ of 42. Write $H$ for the half of 28.

**If 420 lies in $R_1$ on $H$, then 462 lies in $R_0$ or $R_1$.** Both labels already occur by [the 39 placements](../markSmall60V/README.md). Six further conditional exclusions are listed [in the table](binary420.txt), using the transformed address divisors of [the preceding comparison](../batchSmallDV/README.md#integer-comparison).

## Proof

Use the twelve tags, addresses, three integer lists per tag and floor scale $10^{13}$ of [that comparison](../batchSmallDV/README.md). Use only the earlier 39 placements and the distinct eighths of 112 and 336 as input. For each of the six pairs $(q,i)$ giving the quarter of 280 and the eighth of 336, let $r$ be the transformed address of 420 modulo 12 and $h$ that of 462 modulo 6. The 54 coordinate choices have keys `qi/r/h` with

```math
 r\in\{0,4,10\},\qquad h\in\{0,4,5\}.
```

Keep the marked 280 in quarter $q$ and the extra individual length at 7 for 336 in eighth $i$ of $R_1$. Mark 420 after 280, using its physical position. The three values of $r$ correspond to $R_0\cap H$, $R_1\cap H$ and $R_1$ off $H$, respectively. For $h=4$ include the rectangle of 462 throughout $R_1$. For $h=0,5$ leave that rectangle unused in both regions, retaining the actual price address in either case.

Use the [additional marks at 7 and 11](../markRightFV/README.md#additional-marks-at-7-and-11), with $T=W_1$ throughout, followed by $W_2,W_3$ for the extra marks present in the cell. The bound only uses the types of those marks and their presence. No lift reduction is used. The previous bounds on individual counts still apply. In region 0 outside all extra marks the earlier coefficients are unchanged. Where the rectangle is used, apply [the joint rectangle estimate](../markRightFV/README.md#the-rectangle-of-462). Elsewhere set the rectangle terms and the extra cross deduction to zero, which gives [the ordinary multiple mark formula](../halves02/README.md#one-pair-and-additional-marks). All singleton credits and mixed price rules are unchanged.

Add the four address gains to the base at that physical choice, subtract their combined minimum as in [the two-label calculation](../batchSmallDV/README.md#integer-comparison), and keep that minimum as the new row base. This leaves eight uncombined axes. All gains are nonnegative. For $(r,h)=(4,5)$ the base plus the joint gain in the third list `q` has minimum **4151500** over all twelve tags and all six pairs in each. Thus $r=4$ implies $h=0$ or 4, as claimed. The [pair verifier](binary420.py) proves the six other exclusions the same way, keeping the listed gains and minimizing over unspecified joint coordinates.

## Numerical checks and limitation

On [the archived coefficients](cuts.json) the [screen](screen.txt) excludes 69,714,920 of 71,124,480 projected tuples. The [transfer check](transfer.py) aligns the coordinate systems of the two screens, compares the bases plus gains at 1,944 entries, and checks inclusion of the undecided sets bit by bit. This removes 29,636 more tuples and leaves 1,409,560. The [physical audit](audit.py) checks [6,178,032 cells](audit.txt) with multiplicity, counting the two unmarked addresses of 462 separately.

The archived rows are the fast floors. The signed computation produces [four gains larger by one unit](transfer.txt). Every first matching row agrees on the entire projected product. On the M2 Max the sums of per-tag medians over seven runs for the archived rows were 0.061049 seconds for CPU bitsets and 0.053035 seconds for Metal. These times exclude coefficient generation and validation. The arithmetic of the CUDA kernel was tested on the host. A device run on NVIDIA hardware is still unverified.

**[One vector per tag](vectors.md) survives all three fixed inequalities even with 544 price addresses specified simultaneously.** Exhaustive subdivision at these prices cannot eliminate the whole domain. The vectors do not establish existence of a covering system.

## Reproduction

Use [the external inputs and evaluators](../grouped40V/README.md#verification) from this directory. The optional last argument of [the exporter](export.py) is the process count. The commands below regenerate the fast rows and verify the four differences with the signed rows.

~~~sh
signed=$(mktemp)
python3 -Bu export.py "$NOTE25" "$UPDATE" --fast 6 | diff -u cuts.json -
python3 -Bu export.py "$NOTE25" "$UPDATE" --signed 6 > "$signed"
python3 -B transfer.py "$signed" | diff -u transfer.txt -
rm "$signed"
python3 -B binary420.py | diff -u binary420.txt -
python3 -B audit.py | diff -u audit.txt -
~~~

To run the screen without rebuilding coefficients, choose one [backend](../batch111/computing.md).

~~~sh
sh run.sh cpu
sh run.sh metal --repeat 7
sh run.sh host
sh run.sh cuda --repeat 7
~~~
