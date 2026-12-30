# Locating 352 in quarter 3

Use [the hypotheses of the comparison at 88](README.md#conditional-theorem). In particular 270 is in $R_0$ with the digit of 40 or 60 at 5. **The class at 352 occurs in quarter 3 and has a private point.** Thus it agrees with 88 modulo 8 and differs from it modulo 11. Agreement at 11 as well would give containment.

Indeed 88 is now in quarter 3. Suppose 352 is absent or outside this quarter. Put 112 in eighth 0 by transporting the even quarters and their respective sibling eighths. Keep 336 anywhere on the half of 28 in $R_1$. With the same ninth for 270 and third for 126 as before, repeat the [physical comparison](README.md#prices-and-physical-cells). This time count 88 in quarter 3, not quarter 0, and exclude transformed residues 6 and 14 modulo 16 from the price of 352. An absent class may be assigned nominally outside the quarter. Take no physical contribution from 352 or 336.

The [extra comparison](three.py) with [one list](three.gz) and 101 tests gives positive normalized floors 1031754637 in [fast mode](three-fast.txt) and 1031754640 in [signed mode](three-signed.txt), in units of $10^{-15}$. Deleting a redundant 352 would give the excluded case of absence without changing any hypothesis.

With the [same inputs](README.md#verification), run

~~~sh
for mode in fast signed
do
    python3 -Bu three.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "three-$mode.txt" -
done
~~~
