# A single relative binary orientation in 555T for 0101100

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem), word `0101100` and [geometry `555T`](../loss0100/README.md#geometry). Use the original coordinates and write $a_m$ for the residue at modulus $m$. Let $G$ denote the [common digit of 70 and 210 modulo 5](../unionR1L/README.md).

**The digit $G$ differs from that of 40. The residues at 40, 60 and 100 agree modulo 4 and differ from that of 28.** In particular `111` is the only relative binary orientation left by these comparisons. This is a necessary condition, with no assertion of existence.

## Two comparisons

Use the [placements and coordinates](../unionR1L/README.md#locations) from the common digit proof. Recall that $R_0$ contains 30 and 150, and $R_1$ contains 42, 60, 66 and 210. With 28 on even $q$, let $s$ be the quarter of 40, normalized to 0 or 1. Let $h,p$ be the halves of 60 and 100. The [private half theorem](../twins555T/README.md) gives $G\ne a_{60}\bmod 5$. Also $G$ differs from the digits of 10 and 30 by [the private points of 70](../trace70allL/README.md). Each of [30 and 60](../routes389/README.md) and [40](../trim108/README.md) differs from 10 modulo 5 by its private point, since 10 divides all three moduli.

### Q files

Suppose 40 uses $G$. On its entire quarter, 40 covers 70 in both large regions and 210 in region 1. Indeed these points agree modulo 8 by the quarter condition, and modulo 5 by assumption. In each test confined to this quarter set both corresponding mixed prices to zero. This uses [the sublist bound](../rederive339/README.md#compression-and-one-hand-calculation). For other tests keep the ordinary mixed comparison. We keep the original price of 40 in every test where it can be active. This treatment does not assume the presence of 210 in region 0.

The number of available digits at 5 outside $G$ is at most

$$
d_*=2+[z=1][q\bmod2\ne h].
$$

Use 10 and 30 in region 0. In region 1 use 10 and also 60 in its half.

### S files

After the Q comparisons have excluded agreement with 40, we can count a second deletion in region 1 also on the quarter of 40. Use

$$
d_*=2+[z=1][q\bmod2\ne h][q\bmod4\ne s].
$$

No digit difference between 40 and 60 is assumed. Use every mixed label in the original price comparison.

## Files and physical bounds

Use the [physical lengths](../unionR1L/README.md#physical-bounds) with suffixes A to E as defined there. Suffix F assumes odd 250 and 126 in region 1 but leaves 198 unrestricted. Thus F uses the length of C at all three primes. In cases D and E further split by the placement of 270. A final `0` puts 270 in region 0. Give the additional length $1/5$ at 5 in its ninth there, normalized to ninth zero independently of the placements of 126 and 198 in the other region. A final `7` means outside region 0, including absence, and gives no extra discount. A missing label may be assigned a small destination. The mixed prices retain just the indicated regional restrictions and binary positions.

| Files | Orientations | Suffixes for each orientation |
|---|---|---|
| Q | `000` to `110` | None |
| Q | `111` | A, B, F |
| S | `000` to `101` | None |
| S | `110` | A, B, C, D0, D7, E0, E7 |

For high and pure terms use [the common digit argument](../more198Z/README.md#the-common-digit-at-five). If $U$ is the upper mass at 5 and $b$ the physical length at 7, the joint rank-zero correction is

$$
J=(U-d_*v_5)_+\big(H_7(b+(1+z)/7)-H_7(b)\big).
$$

On $G$ use one additional condition at 7 from 70 in both regions and another from 210 in region 1. In Q tests the correction vanishes throughout the quarter of 40. Indeed the compulsory length at 5 is at least $1-d_*/5$ there, using 10 and 40, also 30 in region 0 and 60 when active in region 1. The bound $U\le d_*v_5$ follows, including when the cap exceeds that length. This verifies consistency with omission on that quarter. Use the original mixed prices away from the omissions, without a mixed intersection credit.

The [verifier](check.py) uses the [ninth comparison](../ninth555T/README.md#compression-and-verification) with the actual physical lengths and binary positions. In Q and S together there are 23 files with 2,567 regional tests. Their normalized floors are all positive, with minima **3299502080** and **3299502081** in units of $10^{-15}$ in the [fast](fast.txt) and [signed](signed.txt) runs. This proves both exclusions by contradiction.

The [audit](audit.txt) enumerates 663,552 nominal assignments, including irrelevant thirds and ninths. Among them 622,080 lead to Q or S exclusions. The remaining 41,472 are covered only by the trials below. These counts give no estimate of the fraction of the full problem solved.

## Unsuccessful trials on 111

Files `T111A`, `T111B` and `T111F` use the S rule on `111`. These trials use 405 regional tests. With these particular multipliers all three floors are negative in both implementations. They neither exclude these branches nor certify feasibility. In particular no restriction on 250 or 126 in `111` follows from the Q files once agreement at 40 has been excluded.

## Reproduction

Use the [external inputs](../choice389/README.md#replay) and [accelerators](../more198Z/README.md#replay), then run here.

~~~sh
python3 -B audit.py | diff -u audit.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
~~~
