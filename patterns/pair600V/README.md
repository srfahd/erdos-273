# Locating 330 when 600 is outside the two regions

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and placements for a proper first witness set](../batch111/README.md#conditional-theorem) in `0100100`, `555T`, orientation `111`. Suppose 600 is absent or outside both regions.

**330 occurs in the region of 42 and has a private point there.**

## Proof

Assume 330 is absent or outside region 1. This test permits both region 0 and the exterior. Assign missing classes at 330 or 600 nominal exterior addresses. Neither is used as a physical mark. By [the pair restrictions](../joint111/README.md) both 250 and 280 are odd and 270 lies in one of the two regions. The proofs for [240](../place240V/README.md), [336](../place336V/README.md) and [378](../place378V/README.md) allow an exterior 600. Thus 240 and 336 lie in the union of the regions and 378 is in region 1. Use [the same restriction on 420](../full420/README.md) as before.

Use the [seven choices and physical comparison for 280](../place280V/README.md#proof) with the following changes to the mixed prices. In transformed coordinates use even parity at 280, residue 0 or 4 modulo 6 at 336, any residue except 4 modulo 6 at 330 and any residue except 0 or 4 modulo 6 at 600. In particular there is no physical mark at 280. No region is fixed for 270 or 420.

All seven comparisons are strict. Thus 330 lies in region 1. Removing a redundant class there would leave the proper first set unchanged, and the same exclusion applies to absence. This proves the private point assertion.

## Verification

The [verifier](check.py) uses [integer weights](weights.gz) on 583 regional tests, 198 grouped. The minimum floor in units of $10^{-15}$ is 4,612,356,269 at `013-2` in both [fast](fast.txt) and [signed](signed.txt) arithmetic. The [audit](audit.txt) checks 220,304 projected residues, 149 physical profiles, 239 rank profiles, 23 averaged requests and the grouped prices.

Follow [the input and build instructions](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
~~~
