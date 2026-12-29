# Large destinations of 270 when 60 and 100 agree with 28 modulo 4

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with 88 absent or even. Suppose the classes at 60 and 100 agree with 28 modulo 4 and 40 differs from 28 modulo 4. Write $R_0,R_1$ for the progressions of 30 and 42 modulo 6 respectively. If 270 is present in one of these two progressions, **270 lies in $R_0$ and 198 has a private point in $R_1$**.

This comparison makes no claim about absence of 270 or either small destination for 270. It leaves 352 and 448 unrestricted.

## Proof

Use the [seven T tuples](../allT/README.md) and [two D tuples](../bothD/README.md). Their conclusions put 112 in the half of 28, with a private point. The [binary normalization](../t355/aligned/README.md#address-of-112) therefore gives the code E. In the transformed large parity $2q$, take 28, 60 and 100 on even $q$, 112 on $q=0\bmod8$, and 40 on $q=1\bmod4$.

For each tuple check two cases by the [weighted comparison](../join210/check.py).

* In `1001` place 270 in $R_1$. Allow 198 anywhere.
* In `1000N` place 270 in $R_0$ and charge 198 outside $R_1$, including absence.

Use the [physical lengths](../digit210/README.md#the-physical-lengths) with $s=1$, $h=p=0$ and the fourth digit $j=1,0$ respectively. In particular at 5 the nominal length in thousandths at a binary address $q$ and ternary ninth $y$ of region $z$ is

```math
208+240[z=0]+200[q\equiv1\pmod4]+200[z=0,\ q\text{ even}]
+40[q\text{ even}]+200[z=j,\ y=X].
```

Here $X$ is the ninth of 270. In $R_1$ both alignments with the third of 126 are allowed. The sum is at most 888. No overlap credit is needed. Include the [additional length of 112](../t355/aligned/README.md#additional-compulsory-length) and the [discount off the shared digit](../full331/README.md#an-additional-discount-off-the-common-digit). Keep the full mixed price of 70 in $R_0$. On $R_1$ use the [double event](../join210/README.md#suppressing-two-targets-with-a-common-digit) when $1000\delta_7\le714$. This condition permits the joint charge even when placing 270 in $R_1$, since it allows the spare capacity at 5 to vary with the individual lists. Other tests use ordinary mixed prices. Use the same [tail bound](../tail355/README.md) as in the two tuple comparisons.

The [positive margins](replay.txt) exclude both cases on every tuple. Thus 270 must lie in $R_0$ under the stated hypothesis, and 198 lies in $R_1$. Deleting a redundant 198 would preserve 270 and all the hypotheses while allowing the N case. Hence 198 has a private point.

## Verification

The [verifier](verify.py) checks 18 vectors with 1,309 tests, including 489 double events. The minimum normalized margin multiplied by $10^{15}$ and rounded down is 13,605,666,394. The [independent expansion](../full331/audit.py) verifies 249 sets of widths, including all possible ninths of 270 and the row deletions.

Use [the external inputs](../choice389/README.md#replay) and run from this directory. The [optional accelerators](../digit210/README.md#exact-checks) are selected by adding `--fast --paired`.

~~~sh
python3 -Bu verify.py "$NOTE25" "$UPDATE"
~~~
