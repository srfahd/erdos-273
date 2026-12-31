# Joint screen on nine projected residues in orientation 101

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and estimates used to locate 270](../rightDistinctW/README.md#conditional-theorem). In word `0100100`, geometry `555T` and orientation `101`, put 150 with 30 and 210 with 42 modulo 6. Suppose the digits of 70 and 210 modulo 5 differ.

Write $x_m$ for the [transformed address](../routes389/README.md#proof) of the class at modulus $m$. Let $q,i$ be the [normalized quarter of 88 and eighth of 112](../support101W/README.md#the-seven-comparisons). **If 88 is on the half of 28, then**

```math
x_{420}\bmod 12\in\{0,10\},\qquad
x_{600}\bmod 24\in\{0,6,10,12,18,22\}.
```

In addition $x_{180}\bmod12\in\lbrace0,6,11\rbrace$ for `02`. The [full inequalities](cuts.json) exclude 12,723,344 of the 21,356,544 projected address tuples in the four cases. This counts tuples of a projection. The undecided tuples need not extend to covers and these counts give no estimate of the fraction of the open problem settled.

## Proof

Use the [restriction on 70](../restrict70W/README.md), the [placement of 240](../finish240W/README.md) in the progression $R_0$ of 30 and [the 25 compulsory labels](../support101W/README.md). In F the digit of 70 is that of 150, and in T it is that of 270. This gives exactly the four cases `T00,T02,F30,T30` to test. Restrict each compulsory label to the support of the corresponding normalized placement when tabulated, or to the union of supports otherwise, intersected with the projection of the free grid modulo 144. All of these restrictions hold simultaneously. In particular 600 is restricted here only by its proved support.

Use the F and T calculations for 70, keeping both the singleton of 100 and the entire singleton of 270. In each case use the original [support list](../support101W/weights.gz) and one [additional list](weights.gz). In `T00,T02` insert the [list from C](../restrict70W/weights.gz) between them. The integer weights alone are reused. The C assumption about 100 and its credit are both dropped. There is no physical mark for 240 or 352, nor any additional credit.

Take the Cartesian product of the projections of the nine compulsory labels 180, 240, 280, 336, 352, 396, 400, 420 and 600 onto their respective divisors $\gcd(48,m)$. For each of the ten lists apply [the integer inequality](../batchDKX/README.md#integer-inequalities). Explicitly, let $g$ denote the gap before fixing the nine addresses, $W$ the total weight of the regional tests and $f_m(a)$ the cumulative integer price on a permitted address $a$ modulo $\gcd(144,m)$. At scale $L=10^{13}$ put

```math
b=\left\lfloor Lg/W\right\rfloor,\quad
d_m(u)=\left\lfloor
\frac{L}{10^{16}W}\left(\max_a f_m(a)-
\max_{a\equiv u\bmod\gcd(48,m)} f_m(a)\right)
\right\rfloor.
```

A cover must have $b+\sum_m d_m(x_m)\le0$ for every list. The gains are nonnegative, they refer to distinct labels and all terms round down. No maximizer in one test is presumed to maximize the price in any other test.

| Case | Tuples | Undecided with single coordinates | Undecided with all pairs | Undecided with all nine |
|---|---:|---:|---:|---:|
| T00 | 2,883,584 | 1,081,344 | 356,096 | 339,312 |
| T02 | 3,604,480 | 811,008 | 630,784 | 591,872 |
| F30 | 7,434,240 | 6,195,200 | 4,347,904 | 3,490,560 |
| T30 | 7,434,240 | 7,434,240 | 5,120,000 | 4,211,456 |

The [direct sums](masks.txt) give the asserted projections. For a fixed list and tuple the largest gain tests all single coordinates and the sum of the two largest tests all pairs. Keeping all nine excludes 1,821,584 further tuples relative to the pair tests with the same lists.

## Verification

The [exporter](export.py) runs 1,406 regional tests per mode. The [audit](audit.py) checks [314,720 address projections, 26,532 physical cells, 930 endpoints and 686 projected price entries](audit.txt) with multiplicity. For each floor it checks the lower inequality on every lift and the upper inequality on at least one lift. The [independent screen](masks.py) verifies the first match or absence of a match for every tuple by direct vectorized sums. It compares both arithmetic modes, the bitsets and the 32-bit conversion.

After reproducing [the supporting lists](../support101W/README.md#verification), use [the external inputs and evaluators](../batchDistinctV/README.md#verification) with NumPy from this directory.

~~~sh
python3 -B export.py "$NOTE25" "$UPDATE" --fast | diff -u cuts.json -
signed=$(mktemp)
python3 -B export.py "$NOTE25" "$UPDATE" --signed > "$signed"
python3 -B audit.py "$NOTE25" "$UPDATE" --fast cuts.json | diff -u audit.txt -
python3 -B audit.py "$NOTE25" "$UPDATE" --signed "$signed" | diff -u audit.txt -
python3 -B masks.py "$signed" | diff -u masks.txt -
rm "$signed"
~~~

## CPU and GPU

Each [backend](../batch111/computing.md) reads [the same integer table](cuts.json). Run the desired command here.

~~~sh
sh run.sh cpu
sh run.sh metal --repeat 7
sh run.sh host --repeat 3
sh run.sh cuda --repeat 7
~~~

The CPU bitsets, Metal on the M2 Max and a C++ host build of the CUDA arithmetic agreed on all [21,356,544 decisions](screen.txt). In one seven-repeat run the sums of per-domain medians were 0.020319 s for the CPU and 0.017839 s for Metal. This excludes construction of the tables, compilation, warm-up and independent validation. The CUDA target defaults to `sm_89` and still needs an NVIDIA device test. Only the integer inequalities enter the proof.
