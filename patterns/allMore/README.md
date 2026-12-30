# Locating 336 and 462 for any two sets of three witnessing quarters

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the three-quarter hypotheses](../allOdd/README.md#conditional-theorem). In particular the geometry is `555T`, orientation `101` or `111`, 150 lies in the progression $R_0$ of 30, 210 lies in the progression $R_1$ of 42 and both sets $A,B$ of witnessing quarters have size three.

**The classes at 336 and 462 lie in $R_1$.**

## Proof

When both sets are `012` the result is [already proved](../powerMore/README.md#conditional-theorem). For the remaining nine pairs up to the exchange of quarters 0 and 2, use [the four further odd classes](../allOdd/README.md#conditional-theorem) and [the location of 270](../thirds270/README.md#conditional-theorem). Each of 336 and 462 lies in one of $R_0,R_1$. Suppose one of these two classes, with modulus $m$, lies in $R_0$.

Use [the same projected address restrictions](../allOdd/README.md#proof) with the following changes. Require residue 0 modulo 6 in transformed coordinates for both 270 and $m$. Put 112 on the large parity. Keep each of 240 and the other label in $\lbrace 336,462\rbrace$ in either large region. The quarter of 280 and the half of 420 remain free. The first and second tests still retain 150 only on $A$ and 210 only on $B$.

Normalize 270 to ninth zero of region 0, independently of the third of 126 in region 1. Use [the same physical lengths and ordinary prices](../allOdd/README.md#proof) adding $1/5$ to $a$ on ninth zero of region 0. Count the individual conditions with multiplicity as before. Mark 70, 210 where retained, and 330 in region 1. Apply the [one-ninth rule](../power270/README.md#proof) with the exceptional ninth in region 0.

Alongside the physical mixed intersection credit include the [singleton excess](../rows180/README.md#the-physical-lengths) above one. The only affected cells occur in `111` at binary eighths 1 and 5 in ninth zero of region 0. The conditions of 10, 30, 40, 60 and 270 total one there. The additional lengths from 100 and 250 total $48/1000$. Also count $40/1000$ from 150 exactly when $1\in A$. This calculation depends only on the types present, including on fibres with a local replacement. Each cell has measure $1/432$. Divide the excess by one minus the cap at 5 and charge it once per test containing the cell. All margins are positive, excluding the proposed positions.

## Verification

The [verifier](check.py) reads [the weights](weights.gz), using 3,634 regional tests and 83 strip averages in 36 comparisons. The [audit](audit.txt) covers 60 relative placements, 1,132,992 projected residues and 1,318 physical profiles. The minimum normalized floors are 20329486613 in [fast](fast.txt) and 20329486615 in [signed](signed.txt) arithmetic, in units of $10^{-15}$ at `111-023-013-462`.

Use the [inputs and price evaluators](../sixQuarters/README.md#verification) and run in this directory.

~~~sh
python3 -B audit.py | diff -u audit.txt -
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
~~~
