# Locating 432 and 576 by private points

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Subsequent results in 1010Y

The [complete D comparison](oct400.md) excludes this orientation in both `333D` and `555D`, without specifying the locations of 432 and 576. It uses [the region](whole180.md), [the third](inside180.md) and [the digit](outside180.md) of 180. The final calculations treat [555D](G180.md), then [352 and 750 in 333D](G333.md) and [the octant of 400](oct400.md#one-octant-across-both-large-regions).

An independent route for the first profile in `333D` starts with [three destinations](next.md), [the joint profiles for 553 and 555](triple.md), [private points and the position of 378](companions.md) and [the necessity of 88](mandatory88.md). The [restriction on 180](odd180.md) and [four positions in region 0](first.md) exclude that entire profile. The [transfer to the other profiles](remaining.md) records why we needed new weights.

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with 88 absent or even. Use [the nine tuples and fourteen keys](../thirds0103/status.md#counting-the-remaining-assignments). A private point belongs to just one class of the cover. Count the distinct original residues modulo $N=256\cdot243=62208$ represented by private points of each indicated class.

| Hypothesis | Lower bound at 432 | Lower bound at 576 |
|---|---:|---:|
| Original residue of 256 odd, with any key | 109 | 73 |
| Key `1010Y`, with either parity of 256 | 97 | 61 |

**In both rows 432 and 576 must occur with even residues.** In the first row they must be disjoint. They may occupy different small regions.

## Cases and comparisons

The first row means `333D` or `555D`. By [the location result for 112](../bothD/README.md), only the following seven keys need checking there.

* For `0102` and `0112` allow any 112.
* For `1002`, `1102`, `1011` and `1110Y` use alternative E of 112.
* For `1010Y` check all alternatives of 112. Repeat this key on each of the seven T tuples.

Use the [orientation and parity conventions](../extend355/README.md#proof-of-the-comparison) and the [support refinement](../tail355/README.md). In particular E means that 112 is in the half of 28. The other two letters specify the parities of 352 and 448. The [verifier](confirm.py) checks that the weight files cover each required key and parity string exactly once before the additional split below. It evaluates every vector on the indicated tuple, including vectors from [bothD](../bothD/) and [mark100](../mark100/), with full prices for 70 and 210 unless shortened explicitly.

### Split in `1010Y`

Use the following split on E in `331T` and on ES in the two D tuples and `330T`, `333T`, `335T`, `553T`, `555T`. Use [the H1 cell](../fine70/README.md#two-tests-for-overlap) in the ninth of 270 in the region of 30 and quarter 1 of the large parity. Consider the four whole digits of 10, 30, 40 and 270 at 5 and the two cylinders of 100 and 150 at 25.

* **H1.** If any two of these six sets intersect, at least $1/25$ is lost to overlap. Use the H1 saving in the tests of the odd half and quarter 1. With $n$ retained ternary rows in this region, at least $n-72$ are in the marked ninth. The gain per unit of test weight with cap $i/1000$ at 5 is at least $40(n-72)/(24\cdot81(1000-i))$. Write $U$ for the sum of these weighted gains.
* **G270.** Otherwise the two cylinders are in the fifth digit. The common digit of 70 and 210 differs from the first three whole digits and [from that of 100](../mark100/README.md). Thus 270 has that common digit. Shorten 70 by the [81-row comparison](../fine70/README.md#when-270-has-digit-g) or, in `330T`, by the [80-row comparison](../fine70/short.md). The weight of the shortened endpoint is $1/6$ or $8/53$, respectively.

Take $U=0$ outside the H1 branch.

## Charging each label separately

For each vector let $W_z$ be the sum of test weights in region $z$ and $W$ their total. Write $d$ for the signed normalized margin, multiplied by $10^{15}$ and rounded down, before adding $U$. It includes both full pure charges. For $m$ equal to 432 or 576 and $r$ modulo 24, let $C_m(r)$ be the sum of the weighted pure prices of $m$ over compatible tests. Both labels are divisible by 24, so their physical addresses can be enumerated directly. The large-region multiplier has binary index 4 and uses the nonaveraged ternary bound because both moduli are divisible by 16 and 9. On the small parity the multiplier is one. The integer prices include the original rounding up at scale $10^{16}$.

The [base comparison](../join210/check.py) maximizes this pure charge independently over all 24 addresses. Omitting its final charge, with all other terms fixed, gives the following lower bound on the unnormalized margin.

```math
B_m = Wd/10^{15}+ U + \max_r C_m(r).
```

In every case $B_m-\max_{r\ {\rm even}} C_m(r)>0$. Thus the class must occur on the transformed odd parity, originally even. Indeed, absence or redundancy could be charged at any even address. Both conclusions concern the same cover, since the argument for each label allows the other its full price.

Now omit the class of $m$ and allow its private points as exceptions. The original cover supplies all the digit and location hypotheses. As in the [comparison with exceptions](../more70/density.md#exceptional-sets), the projection onto the initial binary and ternary coordinates suffices. Each residue modulo $N$ has initial uniform mass $1/N$ and later sieving preserves or decreases its mass. Restricting the grid can only remove points. The exceptions occur in one small region, so their total weighted charge is at most $\max(W_3,W_5)/N$ per represented residue. Consequently the number of such residues is at least

```math
\left\lceil N B_m/\max(W_3,W_5)\right\rceil .
```

## Disjointness

The classes have respectively 144 and 108 possible residues modulo $N$. An intersection with another class of modulus $k$ dividing $N$ costs exactly $N/\operatorname{lcm}(m,k)$ of these residues, none of which can be private. The table gives this cost whenever an intersection occurs.

| $m$ | 96 | 108 | 162 | 192 | Other label of the pair |
|---|---:|---:|---:|---:|---:|
| 432 | 72 | 144 | 48 | 36 | 36 |
| 576 | 108 | 36 | 12 | 108 | 36 |

In the first row of the theorem both classes have at most 35 nonprivate residues. This excludes every intersection in the cost table except that of 576 with 162. In the second row at most 47 residues can fail to be private. Thus 432 is disjoint from 96, 108 and 162, while 576 is disjoint from 96 and 192.

Whenever 108 and 162 lie in region 3, [their residues agree modulo 9](../wide33/README.md). The residues of 108 and 576 are both 2 modulo 4 by their private points and the frame at 4. Thus intersection of 576 with either class implies intersection with both, by the greatest common divisors 36 and 18. Those two classes are disjoint, so the total cost would be $36+12=48$. This is impossible in both rows.

For the D tuples, the [physical enumeration](profiles.md) uses these disjointness conclusions to give six pairs of lower row profiles in `333D` and seven in `555D` after both classes are deleted. The [comparison on narrow rows](narrow.md) then excludes two profiles in `555D`. On the first profile in `333D`, [three simultaneous charges](next.md) restrict the regions of 768, 1152 and 1296 in `1010Y`.

## Reproduction

The 67 comparisons use 41 files and 7,298 tests. The smallest restored margins in units of $10^{-15}$ are 63,588,218,038 for 432 and 1,101,792,297 for 576. On the D tuples alone the observed minima of the two projection bounds are 111 and 75. The theorem uses only the thresholds needed for disjointness.

Use the [two external inputs](../choice389/README.md#replay) and run in this directory. The flags `--fast --paired` enable the [optional integer accelerators](../digit210/README.md#exact-checks). The [replay](replay.txt) reports the initial signed margin, then the restored normalized margin rounded down at scale $10^{15}$ and the private projection bound for each class. A bound exceeding the entire class excludes the corresponding case.

~~~sh
python3 -Bu confirm.py "$NOTE25" "$UPDATE"
~~~
