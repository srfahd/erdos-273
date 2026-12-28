# Both lifts of 40 in both large regions

**Fahd AfwAllah** · 28 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with 88 absent or even in geometry `333T` or `555T`. Let $R_0,R_1$ be the progressions of 30 and 42 modulo 6 respectively. Write $G$ for the [common residue of 70 and 210 modulo 5](../more210/README.md).

**The residue of 40 modulo 5 differs from $G$. In each large region the private points of 40 meet both lifts of its residue modulo 8 to residues modulo 16. Thus they occupy four distinct residues modulo 240, and 240 is necessary with a private point.**

## An improvement at 7

Use the [fourteen cases](../join210/README.md#omission-in-one-region), the [physical lengths](../digit210/README.md#the-physical-lengths) $a,b,c$ and the [double event](../join210/README.md#suppressing-two-targets-with-a-common-digit) in region 1. Keep the price of 70 in both regions. In region 0 the digits modulo 5 of 10 and 30 are distinct since [30 has private points](../routes389/README.md). Both differ from $G$. Outside $G$ the surviving measure at 5 has mass at most $2\gamma_5/5$. Hence in the [high and pure calculation](../join210/README.md#high-and-pure-bounds) the additional discount in region 0 is

```math
 B=\big(H_7(b+1/7)-H_7(b)\big)
      \big(1-H_5(a)-2\gamma_5/5\big)_+ .
```

The single target is 70. This follows by assigning as much of the available mass as possible outside $G$, as in the [split-measure argument](../digit210/README.md#using-the-digits-in-the-high-and-pure-bounds). Use the ordinary mixed prices in region 0.

## Excluding a shared digit

Suppose 40 has digit $G$. On tests restricted to its quarter, 40 covers both targets 70 and 210 wherever they occur. Drop their charges on those tests and use the ordinary mixed order with the [sublist rule](../rederive339/README.md#compression-and-one-hand-calculation). The extra high and pure discount is zero there. Indeed $1000a$ is at least 648 in region 0 and 408 in region 1, so $1-H_5(a)$ is at most $2\gamma_5/5$ and $3\gamma_5/5$ respectively. All other tests retain the usual charges. The `shared` margins in the [first](333T/replay.txt) and [second](555T/replay.txt) replays are positive, a contradiction.

## Restricting 40 to one octant

Fix one of the two regions. Suppose that all private points of 40 there have the same residue modulo 16, allowing also the empty set. In that region retain only this lift of 40. Every previously covered point stays covered. Leave 40 unchanged on the other region. This is a local restriction used to bound a covering inequality. It does not have to be a permissible new modulus.

In the chosen region omit the compulsory $1/5$ of 40 from the physical lengths, hence also any excess correction using it. In the mixed calculation charge the other labels at their full prices with that change in the discount. Indeed the lift occupies an arbitrary binary subset of half the original size, with unchanged low restriction. Compressing it to an initial interval is allowed by the [increasing differences argument](../rederive339/README.md#compression-and-one-hand-calculation). Restoring the larger interval for 40 only increases, or preserves, each later marginal cost. The term for the order restricted to labels prime to 5 ignores 40.

For `without0` and `without1` the [first pass](check.py) provisionally omits the charge of 40 in that region. On every test there meeting its quarter, the lift occupies 16 columns of the binary grid. Its exact compressed marginal thus uses the same order and the innermost 16 columns on each of 81 rows. All other labels have the same preceding activity on this restricted grid. The [second pass](octaves.py) checks this histogram against the part of binary rank at least four, and checks the intersection condition by enumerating the test positions.

Let $m$ be the provisional normalized margin rounded down in units of $10^{-15}$. Write $C$ for the sum of the restored integer prices times their test weights, $S$ for the integer price scale and $W$ for the sum of all test weights. A lower bound in the same units is

```math
 m-\left\lceil\frac{10^{15}C}{SW}\right\rceil .
```

The second pass reads the provisional floors from the replay, which must be regenerated or checked first. All 56 resulting bounds are positive. This excludes every proposed restriction.

## Consequences

The digit of 40 differs from those of 10 and 30, and also from that of 60 if it lies in the same half modulo 4 as 60. Each agreement would cover all of 40 in at least one of the two regions. Together with the first comparison this gives four distinct digits at 10, 30, 40 and 70.

Each region and lift specifies a class modulo $\operatorname{lcm}(40,6,16)=240$. If 240 were absent, inserting it at one such class would destroy every private point of 40 there. This is allowed since 241 is prime and the frame, 88 and all six placements defining the geometry stay fixed. Removing a redundant 240 likewise gives a contradiction. In particular 240 cannot lie inside 40.

## Reproduction

Use the [two external paths](../choice389/README.md#replay) and run in this directory. The [optional accelerators](../digit210/README.md#exact-checks) allow `--fast --paired` on both commands.

~~~sh
for flag in '' --555T; do
    python3 -Bu check.py "$NOTE25" "$UPDATE" 2 $flag
    python3 -Bu octaves.py $flag
done
~~~

| Geometry | Tests | Minimum for a shared digit | Minimum after restoring the lift |
|---|---:|---:|---:|
| [333T](333T/replay.txt) | 3,737 | 51,805,945,205 | [89,479,075,338](333T/octaves.txt) |
| [555T](555T/replay.txt) | 3,445 | 74,691,832,871 | [123,772,336,317](555T/octaves.txt) |

Both minima for a shared digit occur in `1110Y`. Both minima for the lift occur in `0112` in region 1.
