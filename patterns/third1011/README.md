# Locating 180 when both 198 and 270 lie with 42

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with **88 absent or even**. Suppose 40 and 100 differ from 28 modulo 4 and 60 agrees with 28 modulo 4. In `333T` and `555T` the following conditions are necessary, in original coordinates.

* **330 lies in the progression of 42 modulo 6 and has a private point.**
* **180 lies in the progression of 30 modulo 6, differs from 28 modulo 4 and agrees with 70 modulo 5.**
* Of the five digits modulo 5, four belong to 10, 30, 40 and 70. **100 and 150 are in the fifth digit and differ modulo 25.**

The [other seven tuples](../one1011/README.md) have already been excluded under these hypotheses.

## The physical addresses

By [the previous exclusion](../common180T/conclusion.md), 270 lies in the progression of 42, giving `1011`. So does [198](../zero1011/README.md), denoted by the additional suffix Y here. Use [the T grids](../allT/README.md#reduction-and-comparisons) with 81 rows in each large region. In the transformed coordinate $x=2q$ the half of 28 is even $q$, 112 is at $q=0\bmod8$, 40 is at $q=1\bmod4$, and 100 has odd $q$. The regions of 30 and 42 are 0 and 1. Retain the [support bound](../tail355/README.md) and [double event at 70 and 210](../join210/README.md#suppressing-two-targets-with-a-common-digit). Do not yet add any physical length for 198.

In `out` leave 180 unrestricted and price 330 outside region 1, using the maximum over its compatible addresses modulo 6 after summing all weighted charges. This permits absence. The positive margins force 330 into region 1. Deleting a redundant 330 would preserve the hypotheses, proving the private point assertion. In all subsequent comparisons use this location.

By the [private points of 60](../private60/more/README.md), 180 is required. Use the [partition relative to 270](../double1111/README.md#partition). Code `300` allows both small regions. Otherwise the first digit is the region of 180, the second is the parity of $q$ and the third is zero unless 180 is in region 1 and its ternary third misses the ninth of 270. This gives `000`, `010`, `100`, `101`, `110` and `111`. The weighted price of 180 uses just its region and half, maximizing over compatible residues modulo 12. Leave 240 unrestricted throughout.

With $y$ indexing ninths in each large region, take 126 on $y=0\bmod3$ in region 1. Write $X$ for the ninth of 270 there. Use [the widths for two marks](../double1111/README.md#widths-for-the-two-ternary-marks) with 60 on **even** $q$. Specifically the singleton sum at 5 in thousandths before marking 180 is

```math
208+240[z=0]+200[z=0,\ q\text{ even}]+40[q\text{ odd}]+200[q\equiv1\pmod4]+200[z=1,\ y=X].
```

Add 200 on the half and third of 180 when it is in a large region. For mixed discounts moving both marks together permutes the rows. For high and pure bounds keep every position relative to 126. With 270 fixed, the two thirds missing its ninth can be interchanged if the third of 126 moves too. Thus one may take the marked third of 180 relative to $X$ to be 0 or 1 and run over the three choices for $X$ modulo 3. The [audit](../double1111/form.py) checks all nine ninths and all compatible thirds directly. In region 0, with no mark at 270, just put the third of 180 at zero. Use the [outside bound](../full331/README.md#an-additional-discount-off-the-common-digit) for this orientation.

This excludes `300` and all four positions in region 1 with 352 and 448 unrestricted. For the two region 0 positions check all four parity strings at 352 and 448 separately.

## The marked third in region 0

Write $G$ for the common digit of 70 and 210 modulo 5. It differs from those of 10, 30, 40 and 60 by [the restrictions on the four classes](../full331/README.md#an-additional-discount-off-the-common-digit). On the third of 180 take the following binary cells.

| Code | Binary cell | Whole digits | Residues modulo 25 |
|---|---|---|---|
| `000` | even $q$ | 10, 30, 60, 180 | 150 |
| `010` | $q=1\bmod4$ | 10, 30, 40, 180 | 100, 150 |

**H.** If the listed restrictions overlap, they lose at least $1/25$ relative to the sum of their lengths. Including 250 the nominal sum is $106/125$ or $111/125$. Even after subtracting $1/25$ the sum is at least $4/5$. Hence the [truncated overlap estimate](../t355/joint.md#recovering-the-overlap-at-5) applies with the ordinary discounts unchanged. In a region 0 test on a set of octants $B$ of which $k$ lie in the stated binary cell, add to demand per unit area

```math
\frac{40 k}{3\lvert B\rvert(1000-i)},\qquad i=1000\delta_5.
```

This uses [partial intersections](../pure576/first.md#credits-and-prices) and the exact fraction $1/3$ of rows. The nominal sum never exceeds one, so no other excess credit is involved.

**G150.** Without overlap, four whole digits are used. The child of 150 must occupy the remaining digit, which is also the digit of 100 in `010`. Thus either 150 or 180 has digit $G$. In the first alternative shorten the event of 70 by the child of 150 on every region 0 test with

```math
i\le\min_{q\in B}\big(448+200[q\text{ even}]+40[q\text{ odd}]+200[q\equiv1\pmod4]\big).
```

The right side is a lower bound for the full nominal singleton sum in thousandths at every physical point of the test. This permits the [two endpoint bound](../fine70/README.md#when-100-and-150-have-digit-g) with one forbidden child. The weights on ordinary and depth-two prices at 5 are $3/4$ and $1/4$. Each endpoint retains its own spare capacity rule. Above this threshold use the full price.

**G180.** In `000` when 180 uses $G$, omit 70 on the marked third in region 0 tests contained in the even half. All its points there are covered by 180. After compression 54 rows remain active, comprising the 27 inner rows and half the 54 outer rows. The [same mixture](../pure576/first.md#credits-and-prices) gives weights $1/2$ each to the ordinary price and the price with 70 at ternary depth two. Keep all other tests unchanged.

These comparisons take only one saving per branch. They exclude every case of `000`. In `010` the H and G150 exclusions leave 180 with digit $G$ and the two children in distinct positions in the fifth digit. This proves the theorem.

## Verification

The [verifier](verify.py) checks the partition and each exact inequality. Each line gives the tuple, code, parity string, method, test count, double-event count and normalized margin multiplied by $10^{15}$ and rounded down.

| Transcript | Files | Comparisons | Tests | Double events | Width checks | Minimum |
|---|---:|---:|---:|---:|---:|---:|
| [333T](333T/replay.txt) | 14 | 26 | 2,735 | 1,086 | 428 | 10,346,506,519 |
| [555T](555T/replay.txt) | 14 | 26 | 2,738 | 1,011 | 405 | 21,672,939,577 |

Use [the external inputs](../choice389/README.md#replay) and run here. The optional flags `--fast --paired` enable the integer accelerators. Add `--cross` with these flags to check each virtual price in Python.

~~~sh
for g in 333T 555T
do
    python3 -Bu verify.py "$NOTE25" "$UPDATE" "$g"
done
~~~
