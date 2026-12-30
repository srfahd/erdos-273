# A restriction on 198 from distinct eighths of 112 and 336

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and estimates of the separation theorem](../same112DV/README.md#conditional-theorem). In particular the word is `0100100`, the geometry `555T`, the orientation `111`, 150 is in the progression of 30, 210 is in that of 42 and 250 has even residue or is absent. Use the [transformed coordinates](../routes389/README.md#proof) after normalization.

**The address of 198 modulo 6 belongs to $`\lbrace0,4,5\rbrace`$.** When 88 occupies quarter 0, the address of 180 modulo 12 belongs to $`\lbrace0,5,10,11\rbrace`$ and that of 240 modulo 24 belongs to $`\lbrace0,6,10,12,22\rbrace`$. These are restrictions on transformed addresses. In particular the ternary digits on the small parity have been permuted in the reduction to the representative.

## Three inequalities on the same twelve moduli

Use the [39 simultaneous restrictions](../markSmall60V/support.txt) and the [twelve tags](../same112DV/README.md#twelve-comparisons) for 88, 270 and 112. Here 336 has an eighth $i$ **different** from the one specified for 112. Keep every even $i$ in $0,2,4,6$ except the eighth of 112. The quarter $q$ of 280 is 0 or 2. This gives six pairs per tag, without any further symmetry reduction. No extra restrictions recovered in the proof by contradiction for coincident eighths are assumed.

Use the [comparison at 39 moduli](../markSmall60V/README.md) with its individual counts, clipping of the mixed prices and singleton credit. In region 1 count 336 at 7 on its actual eighth, and on quarter $q$ in either region mark 280 at 7 after 70 and, in region 1, 210. Mark 330 throughout region 1 as before. Off quarter $q$ in region 0 retain the old coefficients. In the modified cells use [the joint event bound](../six/events.md#high-and-pure-bounds) with 280 playing the role of the extra target at 7. Both have the same low type $5\cdot7$, and the position of 280 is fixed throughout each marked physical cell.

In the notation of that bound, $a\le640/1000$, $7b\le4$ and $11c+z\le10$ in the modified cells. At $7b=4$ and $z=1$ the pair already saturates the discount, so the extra increment is zero. In region 0 all marked cells lie on the half of 28 where 70 is active. The singleton credit is unchanged, including the coincidence in case F with effective length 600 and deleted length 40 in thousandths. No additional mixed intersection credit is taken. Marking changes high and pure coefficients before sorting. All twelve axes below are mixed labels and keep their original price rules.

Each tag uses one [earlier list](../markSmall60V/weights.gz) and [two more lists](more.gz) of integer coefficients and price orders. They are checked as separate inequalities with the current geometry. The B lists also supply the coefficients for C. All physical terms and prices are evaluated again.

## Integer comparison

Use the following divisors to project the transformed price addresses of the twelve labels.

| Label | 180 | 198 | 240 | 280 | 336 | 396 | 400 | 420 | 448 | 462 | 600 | 630 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Divisor | 12 | 6 | 24 | 8 | 16 | 12 | 8 | 12 | 8 | 6 | 6 | 6 |

First maximize each price over the [allowed addresses](../markSmall60V/support.txt), also excluding the eighth of 112 for 336. For 280 and 336 these maxima may range beyond the selected pair. Let $G$ denote the resulting exact gap including credit at the selected physical pair, $w$ the total weight of the regional tests and $S=10^{16}$ the price scale. For a label $m$ let $M_m$ denote its maximum price and $M_m(u)$ its maximum after also imposing projected address $u$. Put $L=10^{13}$ and form

```math
 b(q,i)=\left\lfloor LG/w\right\rfloor,\qquad
 g_m(u)=\left\lfloor L(M_m-M_m(u))/(wS)\right\rfloor .
```

These twelve gains can be summed in **one** row by [the placement inequality](../fiveFV/README.md#one-inequality). Each true maximum with the additional restrictions is at most the initial one. The exporter checks that these gains agree across the six physical pairs. On the first pair it also reconstructs each of the twelve price vectors at every full residue by direct congruence checks.

Combine the physical pair and its two gains into $A(q,i)=b(q,i)+g_{280}(2q)+g_{336}(2i)$. Take $\min A$ as the row base and use $A-\min A$ as the gain on the joint axis `quarter280-eighth336`. The two characters represent $q,i$ in that order. There are ten other axes. Every floor rounds down. A strictly positive row sum contradicts the comparison required of a cover. A row sum of zero gives no exclusion.

## Deductions and checks

For 198 at address 3 modulo 6 it suffices to add its gain to the base of the first row in each tag. The other gains are nonnegative. The [twelve lower bounds](support.txt) have minimum 1682579 at `0DS0`, strictly positive. This removes address 3 from the earlier set of four. For the other conclusions take the [projections of all remaining tuples](support.txt) over tags starting with 0. The independent enumeration checks both statements for each of those eight tags.

The [integer data](cuts.json) give [69,685,284 strict exclusions and 1,439,196 undecided tuples](screen.txt) across twelve domains of 5,927,040 tuples each. This projection can represent many underlying assignments per tuple. It provides no count of covering systems. The [physical audit](audit.py) checks [31,692 regional tests and 686,448 cells](audit.txt) with multiplicity. A [further check](sampleReplay.py) enforces all twelve addresses at once in [one sample per tag](sampleReplay.txt). This last check is a diagnostic.

## Reproduction

From this directory use [the external inputs and evaluators](../grouped40V/README.md#verification) to reconstruct the coefficients. Keep assertions enabled. The last argument of `export.py` is an optional number of processes, default 1. Both modes reproduce the same file. The physical audit uses the archived lists. The independent enumeration uses NumPy.

~~~sh
for mode in fast signed
do
    python3 -Bu export.py "$NOTE25" "$UPDATE" "--$mode" 6 | diff -u cuts.json -
done
python3 -B audit.py | diff -u audit.txt -
python3 -Bu sampleReplay.py "$NOTE25" "$UPDATE" --signed | diff -u sampleReplay.txt -
python3 -B support.py | diff -u support.txt -
~~~

To screen the archived rows alone, use the [shared CPU and GPU backends](../batch111/computing.md). The reference uses arbitrary precision integers. The export checks that the 32-bit conversion preserves every first match. For each device the launcher also compares every output with the reference. Choose one command.

~~~sh
sh run.sh cpu
sh run.sh metal --repeat 7
sh run.sh host
sh run.sh cuda --repeat 7
~~~

On the M2 Max the signed export took 67.15 seconds serially and 14.12 seconds with six processes. With the rows ready the sums of per-tag medians over seven runs were 0.062908 seconds for CPU bitsets and 0.057143 seconds for Metal. These evaluation times exclude compilation, setup and validation. The host version of the CUDA arithmetic also passed. CUDA targets `sm_89` by default and has not been run on an NVIDIA device here.
