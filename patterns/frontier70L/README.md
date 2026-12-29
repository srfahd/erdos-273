# Two price comparisons and a conditional digit restriction in 0100100

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Scope

This experiment asks whether two particular sets of multipliers give positive margins. Both fail. The computation does not prove that the relaxation is feasible, that these placements are forced or that there is a covering system.

Start from the [conditional branch](../traceOneFull/README.md) with no private point of 70 in the progression of 30. Use geometry `555T` and orientation `111` in the transformed coordinates. Charge 70 only in region 1. In addition to the known locations, try the large parity for 250, region 0 for 180 in the half opposite 60, and region 1 for 198, 330, 378, 396, 420 and 462. Keep 112 free. Compare regions 0 and 1 for 270. These two examples do not enumerate all placements.

## Calculation

Write $q$ for the physical eighth and $j$ for the ninth. Use third zero for 180, 126 and 198 in their respective regions. Use ninth zero for 270 and 378. Retain the prices of 88, 112 and 396 without their optional contributions to the physical lengths. The multipliers use the [binary and ternary comparison](../more198Z/README.md) with the overlap term for 270 in region 0 or the rank-one term for 270 in region 1. Override the physical lengths and eligible addresses in [the script](check.py).

For the numerical score let $L$ be the length at 5 in thousandths, $H,U,V$ the discounts on 5, 7 and 11, and $d$ the cap at 5 in thousandths. Put $v=200/(1000-d)$. In region 1 let $D$ and $E$ be the increases in $U$ and $V$ from one further condition at 7 and at 11 respectively. Test the following correction to the joint width at rank zero.

$$
D\max\lbrace 0,\min\lbrace 2(1-H-3v),1-H-2v\rbrace\rbrace.
$$

This tries the smaller correction from two targets on one digit or one target on each of two digits. Use zero in region 0. For the [intersection term](../pair555T/product.md), score $(1-H)UV$ everywhere in the large regions. In region 1 add

$$
VD\frac{200-\min\lbrace 160,(d-L)_+\rbrace}{1000-d}+UvE.
$$

These choices define the experiment. No theorem here relies on their validity as bounds.

## Results

Margins are normalized by the total test weight, in units of $10^{-15}$. Each table entry adds the separately rounded base and credit from the indicated replay.

| Region of 270 | Tests | [Fast](fast.txt) | [Signed](signed.txt) |
|---|---:|---:|---:|
| 0 | 194 | −43558639166 | −43558639165 |
| 1 | 183 | −27137813664 | −27137813663 |

The next test is to retain the individual positions of 88, 112 and 396 and to separate the other placements of 180 and 198.

## Conditional result with distinct digits

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem), word `0100100`, and no private point of 70 in the progression of 30. Use the same geometry `555T` and orientation `111` as above. Make these additional assumptions in the transformed regions.

* The class at 250 occurs on the large parity. The class at 180 occurs in region 0 on the half opposite 60.
* The classes at 198, 330 and 378 occur in region 1. The third of 198 and the third containing the ninth of 378 both coincide with the third of 126.
* The class at 270 occurs in a large region. In region 0 assume its ninth lies in the third of 180. In region 1 assume its ninth equals that of 378.

**Then the residues at 70 and 210 agree modulo 5 and differ modulo 7.** The assumptions in this statement concern particular positions. The calculation does not force those positions. Here 396, 420 and 462 are unrestricted, even though the two unsuccessful trials above fixed them.

### Proof

Use [the placement of 210](../near0100/README.md#consequences-at-210), [the placement of 126](../trace126/README.md) and [the placement of 150](../traceOneFull/README.md). Omit 70 in region 0 because all its points there have other coverage. Both 70 and 210 have private points in region 1, so their digits at 5 both differ from that of 10. Suppose they differ from each other as well.

Let $r$ be the region of 270. Translate the ternary coordinate separately in each region. Use ninth zero for 378 and 270, and third zero for 126, 198 and 180. The alignments assumed above permit this. The lengths for region $z$ on eighth $q$ and ninth $j$ are

```math
\begin{aligned}
L&=208+240[z=0]+40[q\text{ odd}]+200[q\equiv1\pmod4]\\[1pt]
 &\quad+200[z=0,\ q\text{ odd}]+200[z=0,\ q\text{ even},\ 3\mid j]+200[z=r,\ j=0],\\[1pt]
b&=[q\text{ even}]+[z=1]\big(1+[3\mid j]+[j=0]\big),\\[1pt]
c&=1+[z=1]\big(1+[3\mid j]\big).
\end{aligned}
```

These are measured in units of $1/1000$, $1/7$ and $1/11$ respectively. At 5 the labels are 10, 250, 30, 150, 100, 40, 60, 180 and 270. At 7 use 28, 42, 126 and 378. At 11 use 22, 66 and 198.

Use the [binary and ternary comparison](../more198Z/README.md#row-deletions-and-compression). Neither large region loses a row. In each region all additional ternary restrictions occur in one third. Thus for each binary band the six unmarked ninths agree, with weights at least those in the marked third for high and pure bounds and discounts at most those in the marked third for the mixed bounds.

In region 0 use no digit correction from 70. For $r=0$ the [overlap correction](../more198Z/README.md#the-overlap-correction) applies unchanged with fine length 88. Its cells are all in the half of 60, disjoint from 180. For $r=1$ the [rank-one correction](../more198Z/README.md#retaining-part-of-the-saving-at-rank-one) applies there. The added length of 180 in the opposite half takes its total to at most 648, so the quarter of 40 is still the unique quarter exceeding 800 and has the same length 888 throughout. The four labels 10, 30, 150 and 250 still provide 448 throughout region 0.

In region 1 use [the union of the two digits](../unionR1L/README.md). With $M=1-H$, $v=200/(1000-d)$ and $T=\min(M,2v)$, the coefficients of the rank-zero contributions with and without the compulsory event are $T-v$ and $M-T$. In the high and pure estimates the two digits outside this union and outside 10 give the joint correction $D(M-2v)_+$. Use **no** intersection credit between 7 and 11.

Here 270 may change $M$ in one ninth. Apply the two mixed coefficients before sorting. Both are nonnegative and nondecreasing in $M$, so they can be sorted in the same order within each row. Use the ordinary binary band averages separately for the two coefficients. In each band the eight unchanged ninths agree and the exceptional one can only decrease each coefficient. The largest three therefore agree. Use their maximum inside and the mean of the six smallest outside. The verifier represents the first coefficient by discount $1-T$ and adds the second coefficient directly. Inactive bands have no charge.

The [comparison](union.py) reuses the same 377 regional tests. Both [fast](union-fast.txt) and [signed](union-signed.txt) calculations give positive normalized floors in units of $10^{-15}$.

| Region of 270 | Tests | Fast | Signed |
|---|---:|---:|---:|
| 0 | 194 | 12660923376 | 12660923379 |
| 1 | 183 | 41944766188 | 41944766191 |

The positive margins contradict the nonpositive comparison required of a cover. This proves the conditional agreement.

## Reproduction

Use the [external inputs](../choice389/README.md#replay) and [accelerators](../more198Z/README.md#replay), then run in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
    python3 -Bu union.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "union-$mode.txt" -
done
~~~
