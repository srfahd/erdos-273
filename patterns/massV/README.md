# Simultaneous bounds on missing moduli for the twelve pairs

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame for the twelve pairs and the external estimates of Sergio Pérez](../finish1100/README.md#conditional-theorem). In particular we are considering a cover of the integers by single residue classes at distinct moduli $m=p-1$ with $p\ge5$ prime. The result below holds for **all 35 geometries and all eight orientations**. It imposes no further condition on the placement of 126, 150 or 210, on their digits or on the witness sets.

Form the set of [517 mixed moduli](../rederive339/README.md) at most one million. These are the even $m$ with $m+1$ prime, all prime factors at most 11 and at least one factor among 5, 7 and 11. Exclude from the count the eleven moduli
```math
10,22,28,30,40,42,60,66,70,88,100.
```
Call the remaining set $U$. It has 506 elements. Let $S$ be the following choice of seventeen members of $U$, each dividing 25200.
```math
112,180,280,336,400,420,630,700,1008,1050,1200,1800,2520,2800,4200,6300,12600.
```

**At least 126 members of $U$ occur. At least nine members of $S$ occur.** More precisely, the [prefix table](limits.txt) gives the following simultaneous lower bounds. The row at $d$ counts moduli in $U$ at most $d$.

| $d$ | Candidates | Required |
|---:|---:|---:|
| 240 | 8 | 6 |
| 420 | 18 | 14 |
| 600 | 23 | 19 |
| 1000 | 36 | 29 |
| 2500 | 56 | 43 |
| 10000 | 111 | 74 |
| 30000 | 171 | 95 |
| 1000000 | 506 | 126 |

The two conclusions overlap since $S$ is a subset of $U$. They apply after any deletions of members of $U$ preserving coverage. The hypotheses on the frame and the twelve pairs do not involve these moduli. Thus in a subcover minimal with respect to such deletions the bounds count classes having private points there. A private point belongs to just one class of the subcover and may have been covered more than once in the initial system.

## One inequality per geometry and orientation

Use [the necessary word](../finish1100/README.md), [the 35 geometries](../loss0100/README.md#geometry) and the [single marked event at 70](../even210/README.md#physical-lengths) in each large region. As in [the proof for 180](../all180V/README.md#proof), the supports of [150](../odd150all/README.md) and [210](../even210/README.md) allow both large regions. The other members of $U$ are unrestricted. Keep **all 517 labels in their original stored orders**, including 180. No mark, compulsory physical length, pure fee, high-stage budget or tail estimate relies on any member of $U$.

Fix the geometry, orientation and integer multipliers. Let $W>0$ be the sum of the regional weights. Write $D$ for weighted demand less all the upper charges of the comparison, including the contribution $P_m$ of every $m\in U$. To form $P_m$, sum its weighted prices at each permitted address, then maximize over that address. The division by the price scale $10^{16}$ is included in $P_m$.

For **any** set $J$ of absent labels in $U$, the necessary inequality is
```math
D+\sum_{m\in J}P_m\le0 .
```
Indeed the [sublist bound](../rederive339/README.md#compression-and-one-hand-calculation) applies to each of the full orders. To see the direction, denote the discounted loss at a fixed rank by $f$. If $A$ is the prefix preceding a surviving label $m$ and $B\subseteq A$ is its active sublist, then
```math
 f(B\cup\lbrace m\rbrace)-f(B)
 \le f(A\cup\lbrace m\rbrace)-f(A).
```
This is [increasing differences for the discounted function](../loss0100/README.md#constant-term-at-rank-zero), including prefixes without compulsory labels. Use [the same compression with sorted discounts](../loss0100/README.md#sorting-the-discount). Thus the stored increments still bound the costs of survivors after any simultaneous omissions. The absent labels have zero contribution. This justifies subtracting their full maximum charges from the upper bound without recognizing any further savings on survivors.

The [verifier](check.py) rounds each quantity down separately,
```math
 b=\left\lfloor10^{15}D/W\right\rfloor,\qquad
 g_m=\left\lfloor10^{15}P_m/W\right\rfloor .
```
Consequently $\sum_{m\in J}g_m\le-b$ is necessary. A strict violation is a contradiction even with the downward rounding. Every $g_m$ is nonnegative.

## Counting absences

For any given subset of $U$ the largest number of absent labels allowed by this inequality is found by taking the smallest charges first until the next would exceed $-b$. This is an upper bound on the number actually absent. For each prefix of $U$ sorted by modulus, subtract that maximum from the prefix size and take the minimum over the 280 rows.

The [counting program](limits.py) maintains a heap of the cheapest charges that fit. Adding the next label can increase the affordable cardinality by at most one. If the total goes over budget, discarding the largest entry leaves the old cardinality with the cheapest possible charges. This proves the update rule by induction. Direct sorting at the eight indicated cutoffs gives the same values. The [fast](fast.gz) and [signed](signed.gz) tables agree on all prefix bounds.

Apply the same procedure to $S$. Of the 280 rows, 34 already require ten labels, 240 require nine, and six require eight. For these six, enumerate all sets of nine absent labels. There are just [thirteen surviving choices](limits.txt), counting the geometry and orientation. Any larger absent set would have to contain such a choice, because the charges are nonnegative.

## Closing the six rows

Use the [supplementary integer weights](weights.gz) with the full orders and the same bounds. The [verification](extra.py) uses 300 regional tests and recomputes $b$ and the seventeen charges. In each row the nine smallest charges plus $b$ give a strictly positive integer. The least value is 22,901,531,041 in [fast mode](extra-fast.txt) and 22,901,531,042 in [signed mode](extra-signed.txt), both at `53X-111`. This proves the second assertion. The [search note](generation.md) explains how the weights were obtained. The proof uses only their integer values.

An alternative [check](finish.py) uses the original weights throughout. For each of the thirteen choices, split into the two possible regions of 150. If it is in region $i$, restrict its transformed residue to $4i$ modulo 6 and add $40[z=i]$ to $1000a$ in the [physical lengths](../even210/README.md#physical-lengths). The factor at 5 of 150 is 25. On that entire region its individual length is $1/25$, counted with multiplicity even if some lifts coincide. Keep the single mark at 70. Move the nine absent moduli to the end of each order, setting their prices to zero. The first 508 increments are exactly those for the list without these nine labels. The 26 comparisons use 1,628 regional tests with minimum positive margin 6,885,838,298 in [fast](finish-fast.txt) and [signed](finish-signed.txt) arithmetic.

These results constrain a covering. They do not prove that the twelve-pair family is impossible or resolve [Erdős problem 273](https://www.erdosproblems.com/273).

## Reproduction

Use the [external inputs and ordinary evaluators](../all180V/README.md#verification) and keep Python assertions enabled. From this directory run the following in Bash. The two compressed files contain the full base and integer charges in increasing modulus order.

~~~sh
set -eo pipefail
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u <(gzip -dc "$mode.gz") -
    python3 -Bu extra.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "extra-$mode.txt" -
    python3 -Bu finish.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "finish-$mode.txt" -
done
python3 -B limits.py | diff -u limits.txt -
python3 -B origins.py | diff -u origins.txt -
~~~

The [support and order review](reviewMass.py) rebuilds the mixed list and samples the effect of postponing 504 moduli. The [charge audit](charges.py) accumulates all 141,680 signed charges independently from the projected addresses. The [six-row audit](reviewExtra.py) checks 145,860 sets of nine. For the other proof, [the short-order check](auditFinish.py) computes 13,208 prices in pure Python, and [the regional review](reviewFinish.py) reverses the order of the excluded labels and reconstructs the physical profiles. The reviews share some code with the verifiers.

~~~sh
python3 -B reviewMass.py --signed | diff -u reviewMass.txt -
python3 -Bu charges.py "$NOTE25" "$UPDATE" --signed | diff -u charges.txt -
python3 -Bu reviewExtra.py "$NOTE25" "$UPDATE" --signed | diff -u reviewExtra.txt -
python3 -B auditFinish.py --signed | diff -u auditFinish.txt -
python3 -Bu reviewFinish.py "$NOTE25" "$UPDATE" --signed | diff -u reviewFinish.txt -
~~~

## Batch check

Each of the seventeen moduli can be marked present or absent. The [exporter](export.py) creates one such binary grid for each of the 280 original comparisons, with no external input or solver. These are formal choices before any extra pruning. Among $280\cdot2^{17}=36700160$ assignments the original inequalities give 36,133,522 contradictions and leave 566,638 unclassified, [with no loss to the narrower representation](screen.txt). These counts precede the refinement of the six rows. They do not measure progress toward the full problem.

Use [the CPU and device requirements](../batch111/computing.md#quick-start) and any one of the following commands. All three of the CPU, Metal and CUDA host tests agree on the classifications. On an M2 Max the sums of per-grid median times over three repeats were 0.075 s with CPU bitsets and 0.095 s with Metal. The CPU is preferable here. These times cover only the evaluation of the supplied charges. The [larger placement calculation](../fullA111V/README.md#batch-check) benefits from Metal. CUDA targets the RTX 4090 by default and has not been tested on a device.

~~~sh
sh run.sh cpu --repeat 3
sh run.sh metal --repeat 3
sh run.sh host --repeat 3
sh run.sh cuda --repeat 3
~~~
