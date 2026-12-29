# Locating 180 in 333T and 555T at orientation 1111

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with **88 absent or even**. In the original coordinates suppose that 40 and 100 differ from 28 modulo 4 and that 270 lies in the progression of 42 modulo 6. Then **180 lies in the progression of 30 modulo 6 and agrees with 28 modulo 4**. Its digit modulo 5 is that of 40 or 150.

By [the comparison at 60](../twins1111/README.md#conditional-theorem) the only potential exception is `333T` with parity string ESL and 180 in region 1, the progression of 42, opposite 28 modulo 4. We exclude this exception. In the transformed coordinate $x=2q$ on the large parity use the [same positions](../twins1111/README.md#reduction-and-positions). In particular 112 is at octant zero, 352 is small, 448 is large and 198, 270, 330, 378 and 396 lie in region 1. The labels 240 and 420 remain free. The first digits at 10, 30, 40 and 60 are distinct, the digit of 60 is the common digit $G$ of 70 and 210, and 100 and 150 take distinct children modulo 25 in the remaining digit. No digit of 180 is prescribed.

## Partition

Both large regions have 81 rows. In region 1 use the [two ternary positions](../double1111/README.md#partition) `110` and `111`. The third of 180 contains the ninth of 270 in the first position and misses it in the second. In each position make the following splits.

1. For 336 take [the five addresses](../odd1111T/README.md#the-split-at-336), outside the even half of region 1 or at one of its four even octants $v$.
2. In every case distinguish 750 in region 0, the progression of 30, from 750 elsewhere.
3. Only when 336 has a marked octant and 750 lies in region 0, separate 400 on the small parity from each large octant $j$.
4. Only when that octant $j$ is odd, distinguish 196 on the small parity from each large half $h=0,1$.

Absence can always be placed in the outside or small case. The number of comparisons for either ternary position is $2+4(1+1+4+4\cdot3)=74$.

For each label choose one compatible residue across all tests. For 750 use zero modulo 6 inside region 0 and maximize over residues 3, 4 and 5 otherwise. For a marked large 400 or 196 the residue is respectively $2j\bmod8$ or $2h\bmod4$, and on the small parity maximize over odd residues of the corresponding modulus. Keep the whole charge when a label was left free. These are [the address rules for 400 and 750](../even1111T/README.md#addresses) and [the half rule for 196](../common180T/README.md#marking-196-at-7).

## Physical lengths

Use [the comparison F](../twins1111/README.md#the-last-comparisons). In region 0, 60 covers $G$ on odd $q$. Omit 70 there, taking binary depth two for 70 on a whole test. Keep the double event for 70 and 210 in region 1, and the same [tail bound](../tail355/README.md).

Let $a,b,c$ be the individual singleton sums at 5, 7 and 11. In region 0 use
$$
\begin{aligned}
1000a &=448+240[q\text{ odd}]+200[q\equiv1\bmod4]
                 +8[\text{750 in region 0}]+40[q=j\bmod8],\\
b &=\frac{[q\text{ even}]+[q\equiv0\bmod8]}7+\frac{[q=h\bmod2]}{49},
\qquad c=\frac1{11}.
\end{aligned}
$$
Omit each term whose index $j$ or $h$ is unmarked. In region 1 take [the three sums for 180 in the odd half](../odd1111T/README.md#further-physical-lengths-in-region-1) and add
$$
\frac{[q=j\bmod8]}{25}\quad\text{to }a,\qquad
\frac{[q=v\bmod8]}7+\frac{[q=h\bmod2]}{49}\quad\text{to }b,
$$
again omitting unmarked terms. Indeed $750=6\cdot125$, $400=16\cdot25$, $336=16\cdot3\cdot7$ and $196=4\cdot49$. Use the changed sums at 5 for the sorted mixed discounts. The nominal sum at 5 never exceeds $936/1000$ in region 0 or $888/1000$ in region 1, so there is no excess correction.

For high and pure terms use [the bound off the common digit](../case000/README.md#a-sharper-upper-bound-off-the-common-digit). In region $z$ count at least
$$
5(2-z+[q\equiv1\bmod4])+[q\text{ odd}]+[z=0]
$$
forbidden children modulo 25 outside $G$, from 10, 30, 40, 100 and 150 where present. This lower bound does not require the digits of the newly marked labels. Compute the physical coefficients before sorting. The ternary rows in region 0 are identical. In region 1 maximize each coefficient over all ninths of 270 and 378, all thirds of 198 and all compatible thirds of 180. No further length from 396 is used.

## Reproduction

The [verifier](verify.py) uses 25 weight files for 148 comparisons, recalculating prices and widths at every address. The [transcript](replay.txt) contains 15,168 regional tests, including 5,038 double events. Every normalized margin is positive, contrary to the nonpositive bound for a cover. The minimum, multiplied by $10^{15}$ and rounded down, is 3,676,492,081.

Each line gives the ternary position, addresses of 336, 750, 400 and 196, tests, double events and margin. At 336, $-2$ means outside the even half of region 1. At 750 use $-1$ for outside region 0 and zero for inside. At 400 and 196 use $-2$ for free and $-1$ for small or absent.

Run here with [the two external inputs](../choice389/README.md#replay). The flags `--fast --paired` enable the optional integer accelerators. Add `--cross` to check the altered mixed prices in Python.

~~~sh
python3 -Bu verify.py "$NOTE25" "$UPDATE"
~~~

The [independent audit](audit.py) takes the first test of each large region in each comparison. It recomputes the mixed discounts and checks all high and pure widths for those tests with integer survival numerators. In region 1 this expands all 243 or 486 admissible placements of the two ninths and two thirds. The [audit transcript](audit.txt) covers 296 tests. Run here without external inputs.

~~~sh
python3 -Bu audit.py
~~~
