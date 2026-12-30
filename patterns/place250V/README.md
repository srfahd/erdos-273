# An odd class at 250 for the remaining proper sets of 150

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and placements of the comparison at 280](../place280V/README.md#conditional-theorem). Thus the geometry is `555T` with orientation `111`, 150 in the progression $R_0$ of 30 and 210 in the progression $R_1$ of 42. The first witness set $A$ is proper.

**The class at 250 occurs with odd residue.**

## Proof

Suppose 250 is absent or even, taking an even nominal address in the former case. Use the [pair restrictions](../batch111/README.md#nine-exclusions) to put 270 in the union of the two regions and [the new comparisons](../joint111/README.md#conditional-theorem) to put 378 in region 1. Use [odd 280](../place280V/README.md) and [420 in the union of the regions](../full420/README.md). In transformed coordinates use odd parity at 250, even parity at 280, residue 4 modulo 6 at 378 and either 0 or 4 modulo 6 at 420. The proof uses no restriction on 240, 330, 336 or 600.

Use the same [seven simultaneous choices and physical comparison](../place280V/README.md#proof). The tags are $A$, the quarter $r$ of 88 and a third field $p$ separated by hyphens. When $r=1$, use the symbol `x` and let 270 have either residue 0 or 4 modulo 6. Otherwise use $p=0,1$ to prescribe region $p$ for 270, imposing residue $4p$ modulo 6. No ternary digit within a region is prescribed in the mixed prices.

Keep the same lengths at 7 and 11 and the same marks. In $1000a$ at 5 drop the 8 contributed by 250. For $p=0,1$ add $200[z=p][j=y]$ on the actual ninth $y$ of 270. There is no physical term at 270 for `x`. For $p=0$ on quarter 1 of ninth $y$ the nominal length is now 1080 thousandths. Count the [singleton excess](../rows180/README.md#the-physical-lengths) of 80 before sorting, with multiplicity even when two rows coincide. The discount at 5 uses the truncated individual sum. We have made no digit assumptions on 270.

### Simultaneous ninths

Write $w$ for the ninth of 378 in region 1, with 126 on third zero. The [one-ninth rule](../row270/README.md#one-ternary-row-in-nine) makes the sorted bands at 5 independent of the ninth choices. Take the separate upper bounds for high and pure terms and the lower bound for credit over the following positions.

* For `x` or $p=0$, take $w=0,1,2$ as before. In region 0 fix $y=0$ when 270 occurs there. No other contributing length or mark varies with the ninth in region 0.
* For $p=1$, choose $y=0,1$ according as its third agrees with that of 126 or not. Use $w=0,1,2,y+3$ in each case. The first three choices represent the three thirds and include exact coincidence with $y$. The last represents a different ninth inside the third of $y$. These possibilities follow by permuting thirds and then ninths within each third, keeping 126 on third zero. The [audit](audit.txt) checks the extrema over all 81 ordered pairs.

The twelve positive margins prove the assertion. The five comparisons with $p=0$ use the additional credit. We make no assertion about private points of 250.

## Verification

The [verifier](check.py) uses [integer weights](weights.gz) on 1186 regional tests, 404 grouped. The minimum normalized floor in units of $10^{-15}$ occurs at `013-3-0` and equals 1002618039 [fast](fast.txt) and 1002618040 [signed](signed.txt). The [audit](audit.py) checks 377664 projected residues, 243 physical profiles, 392 rank profiles, 25 averaged requests and the grouped prices.

Use the [external inputs and compiled evaluators](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
~~~
