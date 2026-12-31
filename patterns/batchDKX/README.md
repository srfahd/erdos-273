# Joint placements of 112, 336, 352 and 396 and a screen on ten projected addresses

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and estimates in the support theorem](../supportDKX/README.md#conditional-theorem). In word `0100100`, geometry `555T` and orientation `111`, put 150 in the progression $R_0$ of 30 modulo 6 and 210 in the progression $R_1$ of 42. Suppose 270 has even residue. Use [the placement of 180](../other486X/README.md).

**Only fourteen of 36 normalized placements remain possible** by the comparisons here. In particular write $q,i,h$ for the quarter of 88, eighth of 112 and half of 396. If $q=3$, then $h=1$. If $q=i=0$, then $h=0$. The [table of 65 necessary labels](support.txt) also puts 1008 and 2592 on the small parity and 990 and 2310 in $R_1$.

## Normalization and physical coefficients

Use the [seven earlier placements](../supportDKX/README.md#normalization). Thus $x=2t$ on the large parity, 240 is in eighth 3 and the possible pairs $(q,i)$ are $(0,0),(0,2),(3,0)$. For each of the two halves $h$ of 396, mark the sixteenth $s$ of 352 and eighth $r$ of 336. Use tags `qXLihsr`.

* The sixteenth $s$ is 0 or 4 when $q=0$, and 3 or 7 when $q=3$. This fixes 352 modulo 32 at $2s$ in transformed coordinates. If necessary interchange the two sixteenths inside the same eighth with their descendants. This fixes all other prescribed addresses modulo 16 and does not change any projection modulo 144. Both progressions receive an individual condition at 11 in this sixteenth.
* By the [distinct eighths theorem](../meet336X/README.md), $r$ takes the three values among 0, 2, 4 and 6 different from $i$. Fix 336 in $R_1$ with transformed residue $2r$ modulo 16. In that region count one individual condition at 7 on its eighth. The individual count is at most five since 112 and 336 are on different eighths.

Keep the [two clipped prefixes](../supportDKX/README.md#a-second-clipped-prefix). In $R_1$ keep the [two pairs in different thirds](../thirdX/README.md). Recompute the physical coefficients and the mixed intersection credit. Keep all prices of 336 and 352. Impose the [46 simultaneous restrictions](../supportDKX/signed.txt), intersecting each of the 46 supports with the projection of the [free grid](../gridDV/README.md#the-small-parity) since each label has a private point. Also impose [810 in the progression of 42](../outer810X/README.md) and [the three alternatives for 540](../half540X/README.md).

Apply the original seven lists in all 36 placements, one list per placement according to its original tag. The original tag ends in 9 except at `3XL01` where it ends in $s$. This gives ten positive base margins. For each of the other 26 placements use one further [list of integer weights](weights.gz). Twelve more base margins become positive. The smallest successful base among the best rows of the 22 excluded placements in fast arithmetic is 3072737 in units of $10^{-13}$.

## Integer inequalities

For a fixed tag and list write $g$ for total demand less upper charges, including the intersection credit on the demand side. Let $f_m(a)$ be the cumulative price of label $m$ at an allowed address $a$ modulo $\gcd(144,m)$, $M_m$ its maximum, $S=10^{16}$ the price scale, $W$ the total weight of regional tests and $L=10^{13}$. To test a projected residue $u$ modulo $\gcd(48,m)$ put

```math
b=\left\lfloor Lg/W\right\rfloor,\qquad
d_m(u)=\left\lfloor\frac{L}{SW}
 \left(M_m-\max_{a\equiv u\bmod\gcd(48,m)} f_m(a)\right)\right\rfloor.
```

All ten axes represent present classes. For [280](../small280V/README.md) and [420](../even420V/README.md) use their earlier necessity and for the rest use the 46-label result. By [price recovery](../moreRightFV/README.md#recovering-placements), the actual projections must satisfy $b+\sum_m d_m(u_m)\le0$ in every row. Each gain is nonnegative. Taking only the base therefore suffices for the 22 exclusions above. A positive sum can eliminate further projected tuples within each remaining tag.

| Label | 280 | 400 | 420 | 448 | 540 | 600 | 660 | 672 | 750 | 756 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Divisor | 8 | 16 | 12 | 16 | 12 | 24 | 12 | 48 | 6 | 12 |
| Choices | 2 | 8 | 3 | 9 | 3 | 8 | 3 | 8 | 2 | 5 |

Each tag gives 2,488,320 tuples. The first list eliminates 85,190,752 of the 89,579,520 tuples over all tags. The second list eliminates a further 2,670,224, leaving [1,718,544 undecided](screen.txt). Applying [the separate exclusion of 540 from the progression of 42](../right540X/README.md) removes transformed address 10 modulo 12 and leaves [1,269,104](masks.txt). These counts measure a product of projections, not covers or independent cases of the original problem.

## Reading off compulsory classes

The [support calculation](support.py) retains the same 62 comparisons and examines all 544 price arrays. It verifies the displayed gains on the ten axes. To test **absence**, it omits from consideration the same 28 special labels as the [earlier calculation](../supportDKX/README.md#recovering-addresses). For each of the other 516 labels, adjoin an extra symbol $-1$ with cumulative price zero. This uses the original orders, omitting that charge but keeping every other upper price. None of these 516 labels affects a physical count, intersection credit or clipped prefix. In particular 400 is unmarked in this calculation.

Discard a normalized tag if either comparison has positive base. Fourteen tags remain. In each remaining tag take the maximum of the one-coordinate lower bounds over its two lists **at the same symbol**, with all other charges left at their maxima. Then take the minimum over tags. Strict positivity excludes the symbol, in particular testing necessity at $-1$. There are [65 compulsory labels](support.txt), including all 46 in the earlier table. Each has a private point, since removing a redundant class would give a covering with the same defining hypotheses. Only after establishing necessity do we intersect its resulting support with the projection of the [free grid](../gridDV/README.md#the-small-parity). The table gives the least divisor of $\gcd(48,m)$ describing this final set.

In particular 990 and 2310 are in $R_1$, while 1008 and 2592 are on the small parity. Thus the [private-cell bound for 1008](../private1008X/README.md) applies unconditionally in the present case. Also 640 and 880 are on the large parity, and 756 has transformed residue 4, 10 or 11 modulo 12. The two labels 768 and 2016 are each on the small parity or in $R_1$.

## Verification

The [exporter](export.py) verifies the 62 comparisons with 9,653 regional tests per mode. The [placement audit](positions.py) checks [144 transports, 1,132,992 addresses and 10,368 individual cells](positions.txt). The [coefficient and price audit](audit.py) checks [153,108 physical cells and 47,564 clipped prices](audit.txt) with multiplicity for the cell count. The [independent screen](masks.py) forms the integer sums directly and compares every first hit to the bitset implementation. With the signed file it also checks each fast decision against the signed one.

After reproducing [the original comparisons](../supportDKX/README.md#verification), the [location of 810](../outer810X/README.md), the [half and digit theorem](../half540X/README.md) and [the distinct eighths theorem](../meet336X/README.md), use [the external inputs and evaluators](../grouped40V/README.md#verification) in this directory with NumPy.

~~~sh
python3 -B positions.py | diff -u positions.txt -
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
python3 -B export.py "$NOTE25" "$UPDATE" --fast | diff -u cuts.json -
signed=$(mktemp)
python3 -B export.py "$NOTE25" "$UPDATE" --signed > "$signed"
python3 -B masks.py "$signed" | diff -u masks.txt -
rm "$signed"
for mode in fast signed
do
    python3 -B support.py "$NOTE25" "$UPDATE" "--$mode" | diff -u support.txt -
done
~~~

## CPU and GPU

Each [backend](../batch111/computing.md) reads the [same integer table](cuts.json). Run the desired command in this directory.

~~~sh
sh run.sh cpu
sh run.sh metal --repeat 7
sh run.sh host --repeat 3
sh run.sh cuda --repeat 7
~~~

The CPU bitsets, Metal on an M2 Max and the host build of the CUDA arithmetic agreed on all 89,579,520 first-match decisions, including the undecided set. In a seven-repeat run the sums of per-domain medians were 0.0523 s for the CPU and 0.0724 s for Metal. This excludes constructing the table, compilation, warm-up and independent validation. These are local timings. The CUDA target defaults to `sm_89` and still needs an NVIDIA device test. The mathematical exclusions rely on the integer comparisons and do not require a GPU.
