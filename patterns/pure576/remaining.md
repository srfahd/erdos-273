# Reusing the first 40 vectors across both D tuples

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Scope

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with 88 absent or even. Use orientation `1010Y`. Of the [thirteen physical profiles](profiles.md#the-lower-profiles), discard [the first profile of 333D](first.md) and [the two narrow profiles of 555D](narrow.md). This comparison tests the remaining ten with the [same 40 weight files](first/) in each profile.

The [location of 180](whole180.md) puts 180 in region 0 in both tuples. By the [regional comparisons](../pair330/README.md) and [the comparison at 378](../marks378/README.md), 330, 378 and 396 lie in region 1. In both tuples [336 is in the half of 28 in region 1](../all336/README.md). These facts permit the [same cases at 180 and 336](first.md#the-physical-cases) on every profile. Both large regions retain all 81 rows.

## Calculation

For each profile apply the [physical row and band bounds](profiles.md#bounds-for-a-single-ternary-band) after deleting 432 and 576. Recompute the prices with these grids. Keep the orders, test weights, caps, parity strings, alternatives at 5 and octants of 336 exactly as in the [first verifier](first.py). Each profile has 44 comparisons, since four files are used at two different octants. When a comparison fails, the [transfer script](remaining.py) takes the exact signed margin reported by the common checker. Divide by the total test weight, multiply by $10^{15}$ and round down, as for positive margins.

The transcripts for [333D](remaining333D.txt) and [555D](remaining555D.txt) display the four parity strings side by side. The common row count refers to the original supports of 432 and 576. The following table gives the number of positive comparisons and the two extreme normalized bounds in each profile.

| Tuple | 432 | 576 | Common rows | Positive out of 44 | Minimum | Maximum |
|---|---|---|---:|---:|---:|---:|
| `333D` | 3w | 3n | 0 | 2 | -433,545,794,857 | 19,132,303,783 |
| `333D` | 3w | 5 | 0 | 2 | -390,765,682,815 | 20,219,770,682 |
| `333D` | 5 | 3n | 0 | 3 | -418,347,919,225 | 19,494,792,803 |
| `333D` | 5 | 5 | 0 | 3 | -390,808,795,901 | 20,219,770,750 |
| `333D` | 5 | 5 | 9 | 3 | -390,808,795,903 | 20,219,770,750 |
| `555D` | 3w | 3w | 9 | 0 | -1,980,963,977,459 | -359,192,031,168 |
| `555D` | 3w | 5 | 0 | 0 | -1,943,975,068,991 | -357,502,807,180 |
| `555D` | 5 | 3w | 0 | 0 | -1,963,664,297,129 | -388,565,113,120 |
| `555D` | 5 | 5 | 0 | 0 | -1,928,176,825,559 | -382,008,998,730 |
| `555D` | 5 | 5 | 9 | 0 | -1,933,535,729,897 | -384,504,881,280 |

A positive bound excludes its stated hypothesis. A nonpositive bound leaves that comparison inconclusive. The alternatives at 5 can overlap. The counts measure the performance of these vectors and do not count distinct covers. No entire profile is excluded by this transfer.

## A restriction common to the five profiles in 333D

In `333D-1010Y` with parity string `ESL`, suppose 180 has position `001`. **The five labels 10, 30, 60, 180 and 150 have pairwise distinct digits modulo 5.** Indeed, all five entries for `001-T` in the ESL column are positive, with minimum 19,132,303,783. Hence the overlap on the third of 180 in the even half is less than $1/25$. Repetition among the first four digits would waste $1/5$, and assigning 150 to one of them would waste $1/25$. As the common digit $G$ of 70 and 210 differs from the first three digits, it must belong to exactly one of 180 and 150.

## Reproduction

Use [the external inputs](../choice389/README.md#replay) and run in this directory. The optional flags `--fast --paired` enable the integer accelerators. Add `--cross` to check each virtual price in Python.

~~~sh
for grid in 333D 555D
do
  python3 -Bu remaining.py "$NOTE25" "$UPDATE" "$grid"
done
~~~
