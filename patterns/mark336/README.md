# An octant at 336 and the even half at 180

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with 88 absent or even. **The case `335D-1010Y-ESS` is impossible.** The proof allows all locations of 240 and 420.

The [two pairs](../extend355/pairs.md) place 108 and 162 in region 3 and 96 and 192 in region 5. Remove the twelve widest rows in region 3, retaining 15 of width 48 and 27 of width 16. In region 5 remove one row for 486 and twelve columns per remaining row for 96 and 192, retaining 53 rows of width 36. Charge 256 at one address on the large parity. Both large regions retain all 81 rows of width 128 before the binary tests. Use the [support bound for unlisted moduli](../tail355/README.md#support-before-the-low-primes) throughout.

Write $x=2q$ on the large parity. The [orientation](../third180/README.md#the-nine-positions) puts 112 at $q=0\bmod8$, 28 and 60 at even $q$, 100 at odd $q$, and 40 at $q=1\bmod4$. Both 352 and 448 are on the small parity. In the region of 30, numbered 0, write $Y$ for the ninth of 270. In the region of 42, numbered 1, mark the third of 126. Use the same positions `zht` of 180. The first two digits specify its large region and half, and the last digit is zero if its third contains the mark in that region and one otherwise. Code `300` covers both small regions. The [physical calculation](../oct240/README.md#changes-to-the-comparison) keeps the contribution of 180 at 5 when its large region and half are prescribed. No contribution of 240 is used in the compulsory lengths.

## Partition at 5

The codes `000`, `010`, `100`, `101` and `300` use direct comparisons. In all four other positions 180 misses $Y$. Apply the [three alternatives at 5](../third180/README.md#three-alternatives-at-5).

* In `H0` save $1/25$ from the postulated overlap in the even half of $Y$. The weighted comparison excludes this alternative in each of `001`, `011`, `110` and `111`.
* In the absence of that overlap, 10, 30, 60 and 270 occupy four distinct digits modulo 5 and 150 lies in the fifth. The common digit $G$ of 70 and 210 is the digit of 150 or of 270. The [G150 comparison](G150.gz) excludes the first possibility without any condition on the address of 180. It uses only 150 to shorten the event of 70 on the axis at 5.
* In `G270` use the [shorter support](../fine70/README.md#when-270-has-digit-g) of 70 on 72 of 81 rows of region 0. This suffices directly for `110` and `111`.

## The even half in 001

Here 180 occupies the even half in region 0 on a third $T$ disjoint from $Y$. The following changes concern only that region.

**Case D.** If the digit of 180 differs from $G$, it either repeats one of the three digits of 10, 30 and 60, or coincides with the digit of 150. Thus at least $1/25$ is wasted throughout the even half on $T$. The compulsory sum there is $106/125$, just as on $Y$. The [truncated overlap estimate](../fine70/README.md#two-tests-for-overlap) allows the same saving. Use just nine of the 27 rows of $T$, only in the test on the even half. This gives exactly the demand increment in `H0`, taken now on $T$ instead of $Y$. No ordinary excess is present in that half.

**Case G.** If 180 uses $G$, omit 70 on $Y$ and $T$ in tests contained in the even half. As in the [two-set omission](../odd180/README.md#the-last-address), every point of 70 on these rows is already covered. In this geometry 45 rows can need 70. After compression 27 are in the inner strip and 18 in the outer strip of 54. Use the ordinary price with weight $1/3$ and the kernel with 70 at ternary depth two with weight $2/3$. In both cases the verifier uses the [same vector of test weights](G270-001.gz).

## The octant of 336 in 011

Here 180 occupies the odd half in region 0 on a third disjoint from $Y$. Keep the ordinary `G270` comparison and distinguish four cases for $336=16\cdot3\cdot7$.

* `outside` places 336 anywhere except the even half of $q$ in region 1. This includes absence, for which a nominal address outside the specified half can be used. No new compulsory term is used in this case.
* Otherwise let $r$ be the octant of 336 modulo 8 in $q$. Its possibilities reduce to $0,2,4$. If $r=6$, flip the bit of value 8 in $x$ only where $x\equiv4\bmod8$. This interchanges $q=2,6\bmod8$ while preserving every congruence partition, by the [binary normalization argument](../oct240/README.md#addresses). It fixes the entire small parity, the octant of 112 and the quarter of 40. It preserves all prescribed halves and does not change any odd prime coordinate.

For an assigned octant $r$ in region 1 use the [additional compulsory length argument](../t355/aligned/README.md#additional-compulsory-length). In both large regions the lower bound on the singleton sum at 7 is now

```math
 7b=[q\text{ even}]+[q\equiv0\pmod8]+z(1+[y\equiv0\pmod3]+[q\equiv r\pmod8]),
```

where $z$ is the region and $y$ numbers its ninths. The new term is the individual contribution of 336. This does not require the digits modulo 7 to be distinct. Use $b$ off the common digit and $b+(1+z)/7$ on it before sorting the high and pure bounds. The latter sum can reach 1 on a cell. It suffices to truncate it at $6/7$, which gives exactly the same capped [discount](../third420/README.md#physical-comparison) since $H_7(6/7)=1-\gamma_7/7$.

The mixed prices are unchanged. In the weighted low price, sum over all tests meeting a single address modulo $\gcd(336,24)=24$. In the assigned case the address $a$ satisfies $a\equiv1\bmod3$ and $a\equiv2r\bmod8$. In `outside` exclude precisely the addresses $a\equiv1\bmod3$, $a\equiv0\bmod4$. The three prescribed octants use [one vector of test weights](G270-011.gz) and different physical coefficients. The fourth [comparison](G270-011-outside.gz) allows all other addresses.

## Verification

The [verifier](confirm.py) checks the addresses and the binary permutation. The [replay](replay.txt) consists of 18 comparisons using 12 files, 2,410 tests including 769 double events and 797 sets of widths. The smallest normalized margin, multiplied by $10^{15}$ and rounded down, is 75,954,294.

Use the [two external inputs](../choice389/README.md#replay) and run from this directory. The flags `--fast --paired` enable the optional accelerators. Add `--cross` to compare each modified kernel with the Python computation.

~~~sh
python3 -Bu confirm.py "$NOTE25" "$UPDATE"
~~~
