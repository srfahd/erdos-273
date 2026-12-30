# Two more half restrictions when 270 lies with 42

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the same conditions as for the five joint restrictions](../rightHalfV/README.md#conditional-theorem). In particular $A$ is proper, with 150 in the region of 30 and both 210 and 270 in the region of 42.

**336 agrees with 28 modulo 4. If 600 lies in the region of 42, it agrees with 40 modulo 4.**

## Proof

Use [the same seven domains and physical comparison](../rightHalfV/README.md#proof). The tags retain `6089` followed by the modulus under test. By the five restrictions, impose even transformed half at 112 and 280, residue 0, 4 or 10 modulo 12 at 420 and residue 4 modulo 6 at 396 and 462. Keep 198 in region 1. Both 336 and 600 already occur in the union of the two regions by [the placement of 336](../place336V/README.md), [the common digit](../finish100V/README.md) and [the placement of 600](../right600V/README.md). In transformed addresses each therefore has residue 0 or 4 modulo 6.

For each of the seven domains use one list of multipliers against two separate restrictions.

* At 336 test residue 2 modulo 4 within either region, so 6 or 10 modulo 12.
* At 600 test region 1 and residue 0 modulo 4, so 4 modulo 12.

The other label remains in the union with its half unrestricted. Neither is used in the physical counts. In the search, one can require at least one unit of total weight in the two prohibited sets. In the proof each set is checked by itself using the same list. All fourteen margins are positive. Since 28 is on the even half and 40 on the odd half in the transformed addresses, this proves both assertions.

## Verification

The [verifier](check.py) uses seven [lists](weights.gz), giving 1,318 regional tests counting each list twice, 262 grouped. In units of $10^{-15}$ the minimum floor occurs at `012-3-6089336` and is 3,569,972,043 in both [fast](fast.txt) and [signed](signed.txt) arithmetic. The [audit](audit.py) constructs both restricted domains independently and applies [the same support and physical checks](../right600V/audit.py). See [the audit transcript](audit.txt).

Follow [the input and build instructions](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
~~~
