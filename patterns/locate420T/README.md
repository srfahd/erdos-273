# Locating 420 by shortening its support in three different coordinates

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with **88 absent or even**. In `333T-1010Y` and `555T-1010Y` suppose 180 lies in region 0, the progression of 30 modulo 6. Then **420 lies in region 1, the progression of 42, and has a private point**. If 420 is in the half opposite 28, [its digit modulo 5 is the common digit of 70 and 210](../third420/README.md#conditional-theorem).

## Locations and lengths

Apply [the comparison at 240](../last240T/README.md#conditional-theorem). On the large parity use $x=2q$ with 28 at even $q$, 112 at $q=0\bmod8$ and 40 at $q=1\bmod4$. The whole digits $A,B,H,G$ modulo 5 of 10, 30, 40 and 70 are distinct. The labels 60 and 240 use $H$, while 180 and 270 use $G$. Write $F$ for the remaining digit, which contains the child of 150 modulo 25. The class of 240 occupies a single octant of region 0 in quarter 3. Take it at octant 3. Exchanging octants 3 and 7 preserves every tested quarter, the critical half of 28 and each other fixed physical address. The octant of 400 ranges over all eight possibilities after this exchange. All sorted bands are unchanged on permuting these two columns together in both regions.

Use [the 81-row comparison](../common180T/README.md#domains-and-the-price-of-70). Add the following singleton lengths at 5 in units of $1/1000$. In region 0 add 200 for 180 on its third $T$ at odd $q$, 8 for [750](../force750T/README.md) everywhere, and 200 for 240 in octant 3. In both large regions add 40 in the chosen octant of 400. The largest sum is 936. Take no overlap credit. Use the same physical addresses in the low charges, which see 240 by its region and quarter, since $\gcd(240,24)=24$. In region 1 use the [widths with 378 and 336](../pure576/oct400.md#one-octant-across-both-large-regions). Allow the four even octants at 336 by taking the maximum of each high and pure coefficient after sorting and the maximum of its summed low charges. When indicated below, use separate comparisons with a fixed octant of 336 instead.

## The four comparisons

Every test in region 0 allows [omission of 70](../pure576/G180.md#shortening-70) on the ninth $Y$ of 270. In tests entirely in the odd half omit 70 also on $T$, disjoint from $Y$. The omitted sets contain 9 and 36 rows respectively. A shortened support in the ternary direction uses at most 72 or 45 rows, containing the first 27 after compression. On the outer 54 rows the other ordinary indicators are constant at each compressed binary position. The weights on the kernel of ternary depth two are therefore $1/6$ and $4/6$. Keep this rule for 70 throughout.

For 420 use a single address modulo $\gcd(420,24)=12$ when summing low charges. Branch S gives it the largest charge at an odd transformed residue, allowing absence and all addresses in small regions. No additional shortening is used in S. It remains to exclude region 0, where 420 occupies a whole half of $q$. Its digit cannot be $A$ or $B$ since 10 and 30 divide 420 and [420 has a private point](../third420/README.md#conditional-theorem). For each remaining digit maximize over both halves in region 0.

* **G, ternary.** Omit 420 on exactly the same rows as 70. After binary compression, at each binary position where either label is allowed, its ternary length bound is 72 or 45 as above. If both are allowed there, use the same initial interval for both. Thus use **one joint mixture**, with both labels at ordinary depth or both at ternary depth two. All other compressed indicators have their ordinary bounds.
* **F, at 5.** The child of 150 lies in the digit of 420 throughout the region. Use the [single-child bound](../fine70/README.md#when-100-and-150-have-digit-g) at caps $1000\delta_5\le456$ on the whole region, at most 656 on tests contained in the even half and at most 496 on tests contained in the odd half. Indeed 10, 30, 150, 250 and 750 give nominal sum 456 throughout, 60 adds 200 in the even half and 100 adds 40 in the odd half. Thus the full physical list uses no spare capacity adjustment. The event of 420 has mass at most $4\gamma_5/25$. Its initial interval endpoint is the convex combination of $\gamma_5/5$ and $\gamma_5/25$ with weights $3/4$ and $1/4$. The other indicators at 5 are constant between those endpoints. Apply this bound before binary and ternary compression. Each endpoint uses its own ordinary rule on shorter lists and permits the same ternary omission of 70. Hence take the product of the two mixtures. At higher caps retain only the omission of 70.
* **H, binary.** All points of 420 in the even half are already covered by 60. In the odd half 40 covers quarter 1 and 240 covers octant 3. The only possible contribution is in octant 7. Use binary depth four for 420, the length of one octant, and keep the ternary omission of 70.

These replacements affect only the mixed prices in region 0. No removed contribution is needed for the rank-zero correction since 70 and 420 are both divisible by 5. The kernels use the same orders in each test, with upward rounding of the mixed prices and of the weighted means. None of the three changes to 420 alters the physical singleton sums or the high and pure estimates.

## Verification

The [verifier](verify.py) checks four parity strings at 112, 352 and 448, eight octants of 400 and four cases for 420. The weights of octants 1 and 2 at 400 are reused for 5 and 6 respectively. Every physical position is recalculated. In `333T` with ESS and octant 1 or 5 at 400 the G comparison uses all four even octants for 336 separately. Each row gives the tuple, parity string, octant of 400, tests and double events per comparison, then margins in order G, F, H, S. Where G has four entries they are for octants 0, 2, 4 and 6 respectively. Margins are normalized, multiplied by $10^{15}$ and rounded down.

| Tuple | Files | Comparisons | Tests | Double events | Minimum |
|---|---:|---:|---:|---:|---:|
| [333T](333T/replay.txt) | 24 | 134 | 12,384 | 4,482 | 14,829,434 |
| [555T](555T/replay.txt) | 24 | 128 | 12,200 | 4,088 | 24,988,168,331 |

These positive margins exclude every position outside region 1. Run from this directory with [the two external inputs](../choice389/README.md#replay). Optional flags `--fast --paired` enable the integer accelerators. Use `--cross` with these flags to check each virtual-price computation against the direct Python calculation.

~~~sh
for grid in 333T 555T
do
  python3 -Bu verify.py "$NOTE25" "$UPDATE" "$grid"
done
~~~
