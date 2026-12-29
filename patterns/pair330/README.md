# Locating 330, 336 and 396 in 1010Y

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with **88 absent or even**. Use orientation `1010Y`. Thus 40 and 100 lie in the half opposite 28, 60 in the half of 28, 270 in the progression of 30 modulo 6 and 198 in the progression of 42 modulo 6. Write $R_1$ for this last progression. A private point belongs to just one class of the cover.

* In [all nine tuples](../thirds0103/status.md#counting-the-remaining-assignments), **330 belongs to $R_1$ and has a private point**.
* In `333D` and `555D`, **396 also belongs to $R_1$ and has a private point**.
* In `333D`, **336 belongs to $R_1$ in the half of 28 and has a private point**. The class of 112 has a private point in $R_1$ and differs from 42 modulo 7. Moreover, **330 has a private point in each of its three lifts modulo 990**. In particular 330 and 198 differ modulo 11.

These conclusions allow all locations of 180, 240 and 420. There are no assumptions on 432, 576, 768, 1152 or 1296 beyond the frame and the tuple.

## Regional comparisons

Use the [orientations and physical grids](../allT/README.md#reduction-and-comparisons), the [double event](../join210/README.md#suppressing-two-targets-with-a-common-digit) for 70 and 210 in region 1, and the [support bound for unlisted labels](../tail355/README.md). The [restriction on 112](../allT/README.md#conditional-theorem) leaves ELL, ELS, ESL and ESS at 112, 352 and 448. Count an absent 352 or 448 on a nominal parity.

The [first checker](confirm.py) uses the [ordinary price on each address](../m396/README.md#proof). For the claim about a modulus $m$ in the first two bullets, assume that its region differs from 1, allowing absence. Maximize its weighted charge over addresses $r$ modulo $\gcd(24,m)$ such that $3(r\bmod 2)+(r\bmod3)\ne1$. These address moduli are 6 and 12 respectively. Perform the two comparisons separately, leaving the other label unrestricted. The four strings are exhaustive for each. The same vectors used in `333T` also work in `330T` and `335T`. Those in `555T` also work in `553T`. In each such transfer re-evaluate all the prices on the actual grid.

The remaining two comparisons are in `333D` with 330 restricted to region 1. They use independent sets of weights, and each covers both alternatives of [the H1 and G270 split](../pure576/README.md#split-in-1010y). In H1 take the overlap credit in region 0. In G270 shorten the ternary support of 70 in that region. Neither step changes the computation in region 1.

For 336 assume it lies outside the half of 28 in region 1. This allows every address in regions 0, 3 and 5, as well as the opposite half of region 1. The [second checker](locate.py) uses the same four vectors on both branches. Keep the full order in every test. In region 1 tests entirely contained in the half of 28, omit the final charge for 336. This is valid by the [sublist bound](../rederive339/README.md#compression-and-one-hand-calculation). In particular the whole-region test still pays the full price. In transformed coordinates $x=2q$ the omission applies at depth 2 with even $q$ and depth 3 with $q=0,2$ modulo 4. Every admissible address has its ordinary charge in all tests it meets. The contradiction proves the assertion.

More generally, each regional exclusion allows absence because a missing class may receive a nonnegative nominal charge outside region 1. Deleting a redundant class at any of the three moduli preserves every hypothesis used in its exclusion. Hence all the forced classes have private points.

The [exchange at 112](../allT/exchange.md#an-exchange-when-336-is-required) applies here as well. If 112 had no private point in $R_1$, its private points would lie in region 0. Put 336 on the unique lift of 112 there, and put 112 over the former 336. The former classes were disjoint because 112 divides 336 and the latter has a private point. The new cover keeps 112 in the half of 28 and all defining placements of `333D-1010Y` but violates the location of 336. Finally, agreement with 42 modulo 7 would cover the whole lift of 112 in $R_1$ by 42.

## Three private lifts

Within 330 the three lifts modulo 990 correspond to the three residues modulo 9 consistent with its region. Indeed $\operatorname{lcm}(330,9)=990$. Suppose one of these lifts has no private point. The cover still works if 330 is omitted on its entire third of region 1. Keep the two other thirds. Use this omission only in the mixed price calculation. The high and pure bounds and the rank-zero correction at 5 use no restriction from 330.

In a whole, half or quarter test in region 1 the remaining support of 330 occupies the entire tested binary width on 54 rows. Use [binary then ternary compression](../fine70/README.md#when-270-has-digit-g). At each binary position the first 27 compressed rows have 330 active. On the outer 54 rows, exactly 27 have it active. In this outer strip the ternary rank is one. All other compressed indicators at a fixed binary position are therefore constant there. This includes the compulsory event for 70 and 210 when the double-event kernel is used. The rank-zero correction involves only labels prime to 5, so shortening 330 has no effect on it.

Consequently, for every prefix of the order the bound is the mean of the ordinary kernel and the same kernel with the ternary depth of 330 raised from one to two. The latter counts 330 on just 27 compressed rows. In either kernel 330 retains its original requirement at 11 whenever active. Taking consecutive differences gives the same mean for marginal charges. The [third checker](thirds.py) applies this rule to both ordinary and double-event tests. The eight positive comparisons exclude the presumed missing lift.

If 330 and 198 agreed modulo 11, their common progression modulo 6 would give agreement modulo $66=\gcd(330,198)$. Their intersection would then be a full lift of 330 modulo $990=\operatorname{lcm}(330,198)$, contrary to its private point.

## Verification

The following totals use the normalized margins rounded down at scale $10^{15}$. The three audits check 337, 97 and 119 sets of widths respectively.

| Transcript | Comparisons | Tests | Double events | Minimum |
|---|---:|---:|---:|---:|
| [330 and 396](replay.txt) | 44 | 4,051 | 1,358 | 11,555,391,422 |
| [336](locate.txt) | 8 | 746 | 236 | 12,771,710,386 |
| [Lifts of 330](thirds.txt) | 8 | 1,000 | 340 | 29,917,041,729 |

Use [the external inputs](../choice389/README.md#replay) and run in this directory.

~~~sh
python3 -Bu confirm.py "$NOTE25" "$UPDATE"
python3 -Bu locate.py "$NOTE25" "$UPDATE"
python3 -Bu thirds.py "$NOTE25" "$UPDATE"
~~~

The flags `--fast --paired` enable the [optional integer accelerators](../digit210/README.md#exact-checks). In the third checker the Python calculation directly splits the outer strip into equal parts before rounding. The fast version rounds each endpoint up and then rounds the mean up. Append `--cross` together with both flags to compare each of the 107 modified requests against the direct calculation. The two roundings can differ by at most one unit per label at scale $10^{16}$.
