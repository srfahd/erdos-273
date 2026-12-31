# Restrictions on the digit of 270 in orientation 101

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and estimates used to locate 270](../rightDistinctW/README.md#conditional-theorem). Thus the word is `0100100`, the geometry `555T` and the orientation `101`. The class of 150 lies in the progression $R_0$ of 30 modulo 6, the class of 210 in the progression $R_1$ of 42, and 70 and 210 have distinct digits modulo 5. The half $H$ of 28 contains 60. The other half contains 40 and 100.

**The digits of 270 and 40 differ modulo 5. If 270 has the digit of 150, then 70 has a different digit from 150, and 88 and 352 share the quarter opposite that of 40 within its half.**

## The twelve comparisons

Use [the placement of 270](../rightDistinctW/README.md) in $R_0$ and [the four initial comparisons](../support101W/README.md#the-seven-comparisons) with 600 unrestricted. Put 126 on third 0 of $R_1$ and 270 on ninth 0 of $R_0$. Let $q$ denote the quarter of 88 and $i$ the eighth of 112 in the normalized coordinates. The pairs $qi$ are `00`, `02`, `10` and `30`.

* In A suppose 270 has the digit of 40. Use `A00`, `A02` and `A10` directly. For `30` split 352 into absence or outside quarter 3 (`A30o`), and inside that quarter (`A30i`). In the latter case use eighth 0, 2 or 4 for 336, appending its value.
* In D suppose 270 has the digit of 150. Use `D00`, `D02`, `D10` and `D30o` with the same meaning of o.
* In F suppose 70, 150 and 270 have the same digit. After D it suffices to treat `F30`. Here we may leave the positions of 352 and 336 free within their initial domains.

For o exclude transformed residue 6 modulo 8 at 352. In i exchange sibling eighths and sixteenths in quarter 3 to put 352 on sixteenth 3, with transformed address 6 modulo 16. This preserves the quarter of 88 and the eighth of 112. The exchange of eighths 2 and 6 on $H$ remains available for 336. Transport all descendants of exchanged positions. Mark 352 at 11 in both regions on its sixteenth and 336 at 7 in $R_1$ on its eighth. Retain the full mixed prices. In $R_1$ use the same [enlarged union and rectangle](../meetDistinctV/README.md#a-union-and-two-more-compulsory-classes) throughout. The number of individual conditions before the marks of 70, 210 and 330 is at most five at 7 and four at 11.

## The ninth of 270

On a physical cell in $R_0$ let $a$ be the original compulsory length at 5 in thousandths. Before deletion it equals

```math
448+40[t\text{ odd}]+200[t\equiv1\bmod4]+200[t\text{ even}]+200[j=0].
```

Here $x=2t$ and $x\equiv 3j\bmod27$. Remove a length $s$ only on ninth 0.

* In A remove 200 on quarter 1, where 40 already covers 270.
* In D and F remove 40 on all quarters, since 270 covers the lift of 150 on this ninth.

The largest cap $d$ at 5 in these tests of $R_0$ is 448. The retained length $a-s$ is at least 448, so the [singleton saving](../place240V/README.md#overlaps-on-the-ninth-of-270) is $s/(1000-d)$ with the new physical lengths. The verifier integrates this over the cells of each test before compression. Keep the nominal singleton labels in the mixed price orders. There is no pooled overlap correction.

In A and D retain the ordinary marked event for 70. In F the lift at 150 is still covered even where the comparison omits it, by the class at 270. Thus the digit of 70 can use at most four lifts at 5. With $v=200/(1000-d)$, use the [fractional calculation](../n5V/README.md#a-fractional-charge-at-5) with $r=1$ throughout $R_0$. Its upper event length is $4v/5$ on both halves. In the high and pure bounds enlarge the event to the smaller of this length and the selected mass. With $U=1-H_5(\min(800,a-s)/1000)$ for these upper bounds the off-event mass is at most $U-4v/5$, since $U\ge v$. Use the ordinary mixed prices with weight $3/4$ and the prices with exponent two at 5 for 70 with weight $1/4$. The same mixture applies to all positions in every such test.

Each row has positive normalized margin. The seven A rows therefore exclude the digit of 40. The four D rows force `30` with 352 inside quarter 3 whenever 270 has the digit of 150, and F rules out agreement of 70 with that same digit. This proves the theorem.

## Verification

The [verifier](check.py) uses [three new lists](weights.gz) and [three from the support calculation](../support101W/weights.gz). Each mode recomputes 1,636 regional tests. In units of $10^{-15}$ the least sum of the separately rounded base and credit is 3650545874 in [fast mode](fast.txt) and 3650545878 in [signed mode](signed.txt), at `A30i2` and `A30i4`.

The [audit](audit.py) checks [4,096 placements, 377,664 address projections, 33,084 physical cells and 666 endpoints](audit.txt). In the placement count, D inside quarter 3 with `30` is sent to F to test only the additional equality with 70. The [direct integration](review.py) checks [16,544 prices](review.txt) over 32 tests of `F30` using literal rank events. Use [the same external files and evaluators](../batchDistinctV/README.md#verification).

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~

## The common digit of 40 and 60

**Under the same assumptions 40 and 60 agree modulo 5.** The [first witnesses](../allLeft/README.md) in quarters 1 and 0, with the [private rows and lifts](../liftR1/README.md#private-columns-in-the-progression-of-30), show that 10, 30, 40 and 150 have four distinct digits. The same holds with 60 in place of 40.

Suppose 40 and 60 differ. Then 10, 30, 40, 60 and 150 use all five digits. By its [private point](../unionOdd/README.md) in $R_0$, the digit of 270 differs from 10 and 30. It differs from 40 by A and from 60 by [comparison B](../digit60W/README.md). Hence 270 agrees with 150. But then 70 differs from 150 by F, differs from both 60 and 40 by [N and W](../digit60W/README.md) and differs from 10 and 30 by [its private point](../both70/README.md) in $R_0$. This exhausts the five digits, a contradiction.

Write $G$ for the digit of 150 and $J$ for the unique digit outside those of 10, 30, 40 and 150. The digits of 70, 100 and 270 all lie in $\lbrace G,J\rbrace$. For 70 use N and its private point, for 100 use the first witness on quarter 1 and for 270 use A and its private point. The pair 70 and 270 cannot both use $G$ by F.
