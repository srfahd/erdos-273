# Locating 270 in 555D

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem), word `0101100` and [geometry `555D`](../loss0100/README.md#geometry). Write $R_0,R_1$ for the original progressions modulo 6 containing the classes at 30 and 42, respectively. Then **only orientation 111 is possible, 250 has odd residue, 126 and 198 must lie in $R_1$ and 270 must lie in $R_0$.**

## Proof

Use [the seven binary orientations and the split of 111](../unionR1L/README.md#locations). In transformed coordinates put 28 on even eighths $q$, 40 in quarter $s=0,1$, and 60 and 100 on halves $h,p$ respectively. Use $j$ for the ternary ninth. In `111` the possibilities A, B and C cover a small 250, a large 250 with 126 outside region 1, and a large 250 with 126 in region 1 and 198 outside it. In D and E both 126 and 198 lie in region 1. Put 126 on the first third. Put 198 on third 0 in D and third 1 in E.

In D and E classify 270 as follows.

| Case | Location | Normalization |
|---|---|---|
| S | Small region | No additional compulsory length |
| L | Region 1 | Ninth $y=0,1,2$ |
| R | Region 0 | Ninth $y=0$ |

In L we can permute the three ninths within each third, leaving the normalized thirds unchanged. In R no other third is fixed in region 0. Both large regions have all 81 rows. A label absent or inactive may be assigned nominally to a small region. The [geometry](../loss0100/README.md#geometry) differs from `555T` in the treatment of 256. Here its possible charge is retained at every permitted address on the large parity when maximizing its contribution.

## Joint bound

Use the [compulsory lengths](../unionR1L/README.md#physical-bounds) $a,b,c$ at 5, 7 and 11. In L or R increase $a$ by $1/5$ precisely on the specified ninth of 270 in the specified region. This is the individual condition at 5 left by 270 after fixing its binary and ternary coordinates.

By the [common digit theorem](../unionPortfolio/README.md), 70 and 210 have one digit $G$ at 5 and distinct digits at 7. On $G$ there are $1+z$ extra individual conditions at 7 in region $z$. Off $G$ there are at most $2+z$ available digits at 5. Indeed 10 excludes one outside $G$ in each region. In region 0, 30 excludes a second distinct digit outside $G$ by the private points of [30](../routes389/README.md) and [70](../trace70allL/README.md). With the caps and functions of the [joint width bound](../group420/README.md#coordinates-and-widths) this gives the correction

```math
J=\big(1-H_5(a)-(2+z)\gamma_5/5\big)_+
\big(H_7(b+(1+z)/7)-H_7(b)\big).
```

Apply this before the factor at 11 in the high and pure bounds. Use the [ninth comparison](../ninth555T/README.md#compression-and-verification) with 270 on one ninth when specified. For mixed prices in region 1, [group 70 and 210](../group420/README.md#grouping-the-targets) whenever $2\gamma_7/7\le1$. They have the same low type and are present throughout the region. Use the ordinary price otherwise and throughout region 0. No mixed intersection credit is used. Retain the usual small-region and unlisted bounds.

## Checks and unresolved comparison

The [audit](audit.txt) enumerates 46,080 choices before normalization, checks 629,760 residue projections and reconstructs 45,324 physical entries. The [verifier](check.py) makes 2,748 regional tests including 558 grouped tests. The seven initial orientations, A, B, C and every S and L comparison have positive normalized floors. The minimum in units of $10^{-15}$ is **168774051** in `111C` in both the [fast](fast.txt) and [signed](signed.txt) runs. A cover requires a nonpositive comparison. Since absence would be allowed among the excluded cases, these four locations are compulsory.

The two diagnostic R comparisons both give **−54153032409**. This only records the failure of these weights. The [address refinement](../finish555D/README.md) treats R separately.

## Reproduction

Use the [external inputs](../choice389/README.md#replay) and [accelerators](../more198Z/README.md#replay). In this directory run with assertions enabled.

~~~sh
python3 -B audit.py | diff -u audit.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
~~~
