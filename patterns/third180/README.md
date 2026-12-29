# Locating 180 in 551D

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with 88 absent or even. Use the [orientation codes](../extend355/README.md#proof-of-the-comparison). **In `551D` with orientation `1010Y`, 112 cannot occupy the half of 28 on the large parity.** This includes all four choices `ELL`, `ELS`, `ESL` and `ESS`, with the last two letters fixing the parities of 352 and 448. The proof leaves 240 and 420 unrestricted. It uses no assumption on the digit of 270 modulo 5.

The tuple is $(5,5,1,3,3,0)$ in the order 108, 162, 486, 96, 192, 256. Apply [the two pairs theorem](../extend355/pairs.md) and the [same geometry](../fine70/short.md#one-row-removed) as in `550D`, transferring the one row deletion for 486 from the region of 30 to that of 42. Hence regions 0 and 1 retain 81 and 80 complete rows respectively. The [class at 180](../thirds0103/status.md#restrictions-throughout-f1) has a private point.

## The nine positions

Normalize [112](../t355/aligned/README.md#address-of-112) at $q=0\bmod8$ on the large parity $x=2q$. The labels 28 and 60 have even $q$, 100 has odd $q$, and 40 has $q=1\bmod4$. In the [octant comparison](../oct240/README.md#addresses), omit the term for 240 and allow **all** its addresses. Write $y$ for a ninth of a large region. Normalize the ninth of 270 in region 0 to $y=0$ and the third of 126 in region 1 to $y=0\bmod3$.

Use code `300` for 180 in either small region. Otherwise write `zht` for the region $z$ of 180, the half $h$ modulo 2 in $q$, and the third $t$ in $y$. Use $t=0$ for the third containing the mark and $t=1$ for either other third. Exchanging the two unmarked thirds preserves every physical length used here. In particular 198 enters only through its low price for region 1. Its third is free, and the deleted row for 486 may lie anywhere. Both comparisons of the thirds of 180 and 126 in region 1 therefore apply for every position of 198.

In a large region $r$, add to the mandatory singleton length at 5 the individual length

```math
  \frac15[r=z][q\equiv h\bmod2][y\equiv t\bmod3].
```

This term is zero for `300`. Keep the high and pure bounds and the mixed discount of the [physical calculation](../oct240/README.md#changes-to-the-comparison), using the 80 retained rows in region 1. For the low charge of 180 sum over tests meeting the chosen address modulo 12. This records the region and the half, which exhausts the information distinguishable by these tests. The third is used in the physical lengths, before sorting. The proof uses the original [double event](../join210/README.md#suppressing-two-targets-with-a-common-digit) for 70 and 210. In particular 420 is an ordinary optional label with one common address across all tests.

## Three alternatives at 5

The codes `000`, `010`, `100` and `101` use these bounds directly. Codes `110` and `111` in `ELL` and `ELS` also use the direct bounds. In every remaining case 180 is absent from the ninth of 270 in region 0. For these cases apply the [three comparisons for 70](../extend355/vertical.md#the-last-four-cells).

* `H0` supposes a loss to overlap of at least $1/25$ among the compulsory singleton labels in the even half of that ninth. The sum of lengths there is $106/125$. For a test on the even half in region 0 with cap $i/1000$ at 5, use [the truncated saving](../fine70/README.md#two-tests-for-overlap) and add $40/(9(1000-i))$ times the test area to demand. Its area is $1/12$. The ordinary excess on this half is zero even where 180 occurs, since the total compulsory length is at most $106/125$ there. Thus the credit is taken only once.
* If this overlap is smaller, 10, 30, 60 and 270 occupy four distinct digits at 5 and 150 is in the fifth. The common digit $G$ of 70 and 210 differs from the digits of 10, 30 and 60 by the [private point of 70](../more70/README.md) in this half. Thus $G$ belongs to 150 or 270.
* `G150` uses the [two endpoint estimate](../fine70/README.md#when-100-and-150-have-digit-g) with $k=1$ throughout and only for $i\le448$. The supporting length $448/1000$ from 10, 30, 150 and 250 still holds. No digit of 100 is prescribed.
* `G270` uses the [shorter support for 70](../fine70/README.md#when-270-has-digit-g) on 72 of 81 rows. Adding the physical term for 180 can change the sorted discount, which applies only to labels prime to 5. The compressed lists of those labels are the same in both kernels of the mixture, so this discount is subtracted once.

All comparisons retain a single address for every low label when maximizing the total charge. Different codes or alternatives can reuse the same weights, with prices recomputed under their own hypotheses.

## Verification

The [verifier](verify.py) checks coverage of the positions, recomputes the signed comparison using exact prices, and independently expands the physical widths before deletion. The [replay](replay.txt) uses 46 stored weight vectors for 68 comparisons, with 7,031 regional tests counting each use, including 2,508 double events. The minimum normalized margin, multiplied by $10^{15}$ and rounded down, is **954,681,754** in `ESL-010`. All margins are positive. This covers in particular the earlier [failed comparison](../trials355/README.md) with `ESS`, digit $G$ at 270 and 180 in region 1.

Use the [two external inputs](../choice389/README.md#replay). In this directory run

~~~sh
python3 -Bu verify.py "$NOTE25" "$UPDATE"
~~~

The [optional integer accelerators](../digit210/README.md#exact-checks) are selected by adding `--fast --paired`. Add `--cross` as well to compare every virtual price against the Python implementation.

The [normalization audit](normal.py) checks all 128 relevant binary choices for 28, 40, 112 and 240 and 162 ternary choices for 270, 126 and 180. It also checks preservation of congruences at every depth up to 256 and 243 on the respective axes. Run `python3 -Bu normal.py` and compare with [its output](normal.txt).
