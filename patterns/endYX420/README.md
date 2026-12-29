# Locating 270 when the digit of 420 differs from that of 70

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem), word `0101100` and [geometry `555T`](../loss0100/README.md#geometry). Let $R_0,R_1$ be the original progressions modulo 6 containing 30 and 42. Let $G$ denote the [common digit of 70 and 210 modulo 5](../unionR1L/README.md).

**If the digit of 420 modulo 5 differs from $G$, then 270 belongs to $R_0$ and has a private point there.** In particular its digit differs from 30 modulo 5. This excludes [case YX](../limits420/README.md) and leaves only Y0 under this hypothesis.

## Proof

Suppose 420 uses a different digit. We know [198 lies in the progression of 42](../product420/README.md). Suppose 270 is outside $R_0$ or absent. By [the location calculation in YX](../yxfixed/README.md) the five labels 270, 330, 396, 462 and 378 must then occur in $R_1$ and 112 agrees with 28 modulo 4. In addition [88 and 396 agree with 28 modulo 4](../yxhalf/README.md). The last restriction at 396 is not needed in the final calculations.

As in that argument put 112 on eighth $q=0$ and 126 in the first third of region 1. The quarter $e$ of 88 is 0 or 2. The ninth $y$ of 270 can be taken to be 0 or 1. For the ninth $k$ of 378 take the options

$$
0,\quad 1,\quad 2,\quad y+3.
$$

Indeed the two choices for $y$ record whether 270 meets the third of 126. Within each third we can permute ninths. The only required distinction within a third is whether 378 occupies the same ninth as 270. No third for 198 or 396 is specified. We retain only the regional restrictions on ternary addresses in the mixed comparison. We allow either half for 396 there.

### Estimates

Use the [physical lengths for the two final quarters of N](../product420/README.md#physical-lengths) with one change. Add $1/5$ to the length at 5 on ninth $y$ of region 1. Thus for large region $z$ and ninth $j$ the lengths are

```math
\begin{aligned}
1000a &=208+240[z=0]+40[q\text{ odd}]+200[q\bmod4=1]+200z[q\text{ odd}]+200z[j=y],\\[1pt]
7b&=[q\text{ even}]+[q=0]+z(1+[3\mid j]+[j=k]),\\[1pt]
11c&=1+z+[q\bmod4=e].
\end{aligned}
```

The class at 270 only enters the first line. We omit the optional physical contributions of 198 and 396. Keep the two high and pure corrections and the [intersection calculation](../product420/union.md). Use the [union coefficients with the varying ninth of 270](../yxfixed/README.md#physical-terms-and-compression). On even eighths of region 1 the length at 5 is $208/1000$ except for the one ninth where it is $408/1000$. This computation is independent of $k$.

For each regional test take the largest high and pure factors separately over the four options for $k$, and the smallest summed mixed credit. Keep the ordinary small-region prices and [binary assignment comparison](../quarters0100/README.md). The multipliers were found by widening the search over caps, including $364/1000$ at 11 in the half of 28. Only the integer multipliers and exact prices enter the proof.

### Verification

The four files are named `ye`. The [verifier](check.py) uses 445 regional tests, eight with the union. All four summed mixed credits vanish for these multipliers. The following normalized floors in units of $10^{-15}$ are strictly positive in both implementations.

| File | Regional tests | [Fast](fast.txt) | [Signed](signed.txt) |
|---|---:|---:|---:|
| 00 | 107 | 57166424176 | 57166424180 |
| 02 | 122 | 58860838265 | 58860838268 |
| 10 | 107 | 57267400929 | 57267400933 |
| 12 | 109 | 59137495129 | 59137495132 |

A cover requires a nonpositive comparison. The four contradictions prove that 270 must be in $R_0$. Removing a redundant 270 would give the excluded case of absence. Agreement with 30 modulo 5 would put 270 inside 30. This proves the other claims. The restrictions derived assuming 270 outside $R_0$ have only been used under that assumption.

## Reproduction

The [audit](audit.txt) checks the addresses and the comparison over ninths. Use the [external inputs](../choice389/README.md#replay) and [accelerators](../more198Z/README.md#replay), then run in this directory with assertions enabled.

~~~sh
python3 -B audit.py | diff -u audit.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
~~~
