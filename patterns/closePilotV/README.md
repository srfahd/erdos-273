# Excluding the refined 420 pilot by locating 352 and 400

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and placements for a proper first witness set](../proper111/README.md#conditional-theorem). In the transformed coordinates take $A$ equal to `013` with 88 in quarter 3. Use case D for 270. **The following positions cannot occur simultaneously.** Each entry is part of the hypothesis, including the relative thirds.

| Region | Labels and positions |
|---|---|
|Both|112 in eighth 2, 280 in quarter 2|
|Region 0 of 30|180 in half 0 and third 1, 240 in eighth 0, 270 in ninth 0, 600 in quarter 0|
|Region 1 of 42|126 in third 0, 198 in third 1, 336 in eighth 0, 396 in half 1 and third 1, 420 in half 0|

Here case D means that 270 uses one of the four distinct digits of 10, 30, 40 and 60 at 5. We allow all locations of 378 in region 1. No placement of 352 or 400 is assumed. The [numerical relaxation](../pilot10V/README.md) left these positions undecided. This result concerns a finer configuration than a tuple in [the fourteen-label product](../proper111/README.md#counting-the-remaining-address-groups).

## Proof

Start with [the case D comparison](../low600V/README.md#physical-comparison) with the common digit of 60. Use the same mixed support of 70 and 150 in region 0, retaining 70 on both even quarters and 150 only on quarter 0 among them. On the odd half omit 70 throughout, since both odd quarters belong to $A$. On whole-region tests charge 70 at full price. Keep 210 throughout region 1 and use the same grouping of 70 and 210. Take 250 on the large parity and 330, 378 and 462 in region 1. Keep no mark at 462.

In the mixed prices impose the regions and binary positions in the table. These mean transformed residues 0 and 4 modulo 6 for the respective regions. A half, quarter or eighth with index $i$ means $2i$ modulo 4, 8 or 16 respectively. Impose no additional ternary digits in these prices.

### Twenty-five comparisons

After `013-3-60` each tag gives two digits. The first is the eighth of 352 if it is on the large parity, or 9 if even in the original coordinates or absent. In the first case exchange the two sixteenths of its eighth if necessary so that its sixteenth has the same index as its eighth. This carries all finer addresses with it and fixes every other prescribed address.

* Unless the first digit is 3 or 7, leave 400 free and use second digit 8.
* Otherwise use the eighth of 400 on the large parity or 9 for original even parity or absence.

This gives $7+2\cdot9=25$ comparisons. Impose the indicated eighths or transformed odd parity in the mixed prices. Absence is covered by a nominal address on that latter parity. Neither 352 nor 400 has any physical contribution when using 9. Also omit 400 from the physical counts for second digit 8.

### Physical calculation

Use the following changes to the earlier physical comparison, before sorting. The binary coordinate $t$ runs over sixteen positions. Eighths, quarters and halves use its reduction modulo 8, 4 and 2. At 5 the nominal lengths, in thousandths, include 200 for 180 and for 240 on their stated supports and 40 for 600 and for 400 on theirs. At 7 include 112 and 336 on their eighths. At 11 include 352 on its sixteenth and 198 and 396 on their stated supports.

On quarter 1 of the ninth of 270 the repeated row still saves 200. The shortened length there is 888 or 928 in thousandths. Keep the singleton credit for this deletion as in [the overlap calculation](../place240V/README.md#overlaps-on-the-ninth-of-270). The selected-mass correction to the pure term for lengths above 800 is used **only** in region 0 with no compulsory singleton or remaining mark at 7. Thus no such correction is used on the half of 28. No new deletion is needed on the omitted quarter.

Use the additional marks at 7 of 280 and 420 on their prescribed supports and retain the mark at 11 of 330 throughout region 1. As in [the additional mark bound](../halves02/README.md#one-pair-and-additional-marks), truncate the compulsory count at 7 to four, then keep at most six less that count in marks, giving priority to 70 and 210. Take separate extrema over the positions of 378. Only thirds otherwise distinguish ninths in region 1, so one ninth per third suffices. For high and pure bounds use [the larger value at the last binary rank](../six/check.py) when the two sixteenths differ. At 5 the two sixteenths inside an eighth have the same discount because 352 acts at 11. Keep separate binary rank strips for the two different eighths in a quarter using [the four-strip calculation](../spot240/four.py).

All 25 margins are positive. The comparison does not use a physical saving from 462 or require that 420 differ from the digit of 60.

## Verification

The [verifier](check.py) uses [integer weights](weights.gz) on 2,877 regional tests, 447 grouped. The minimum floor in units of $10^{-15}$ is 5,037,534,235 at `013-3-6034` in both [fast](fast.txt) and [signed](signed.txt) arithmetic. The [audit](audit.py) checks all pairs of addresses of 352 and 400 including absence, the projections, physical counts, ranks and mixed prices. See [the audit transcript](audit.txt).

Follow [the input and build instructions](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
~~~
