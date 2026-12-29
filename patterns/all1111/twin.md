# Exclusion of the orientation 1111 in 555D

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with 88 absent or even. **Orientation `1111` is impossible in `555D`.** The conclusion allows every destination of 198 and every address of 240 and 420.

Use the [first two comparisons for this assignment](README.md#the-first-letter) to exclude F and S at 112. With the same retained rows and support bound, assume E, so that 112 is at $q=0\bmod8$. Consider all four choices of large or small parity for 352 and 448. For each string use the [eight positions of 180](../double1111/README.md#partition).

## Digit comparisons

For `010`, `100`, `101`, `SN` and `SY`, the ordinary comparisons give strictly positive margins. In `000`, `110` and `111`, both 180 and 270 miss quarter 1 of region 0. On all 81 rows of this quarter the nominal low sum at 5 is $888/1000$. This is precisely the hypothesis of [the three alternatives H, G and J](../g333/README.md#three-alternatives). All changes of shape from `333D` are outside the large regions. Recompute the prices including the new small regions in every comparison.

* H and J are excluded for each of the three positions. Thus 60 has the common digit $G$ of 70 and 210. This gives distinct digits at 5 for 10, 30, 40 and 60, and distinct lifts modulo 25 of the remaining digit for 100 and 150.
* The G comparisons exclude `110` and `111` in all four strings and `000` in ELS and ESS.
* In `000` for ELL and ESL apply [the two omissions of 70](../g333/README.md#the-digit-of-180-in-000) to exclude 180 on $G$. A private point of 180 rules out the digits of 10 and 30. This leaves only the digit of 40 or that of 150.

These last two strings in `000` now satisfy all hypotheses for [the count modulo 25 in 555D](../case555/README.md). Its seven comparisons per string exhaust the addresses of 198, 330 and 336 and exclude both strings.

## Verification

The [verifier](twin.py) uses six earlier vectors from [551D](../double1111/551D/) and nineteen [new vectors](twin/). For the earlier vectors it uses the source ELL or ESL according to the parity of 352. The H and J comparisons use the same vector for a fixed string and first two bits of 180. The column `same` checks 180 on $G$ using the J vector. Only the orders and multipliers are reused.

The [56 comparisons](twin/replay.txt) use 6,294 regional tests, including 2,678 double events, and 975 sets of widths. The smallest normalized margin multiplied by $10^{15}$ and rounded down is 3,778,086,825. This count excludes the initial F and S comparisons and the final [14 comparisons](../case555/replay.txt).

Use [the two external inputs](../choice389/README.md#replay) and run here. Append `--fast --paired` for the optional accelerators. Add `--cross` to recompute the altered mixed prices in Python.

~~~sh
python3 -Bu confirm.py "$NOTE25" "$UPDATE"
python3 -Bu twin.py "$NOTE25" "$UPDATE"
python3 -Bu ../case555/confirm.py "$NOTE25" "$UPDATE"
~~~
