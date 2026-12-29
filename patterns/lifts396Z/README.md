# The two locations at 198 and 330 agree in 0100000

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume the [twelve pairs, frame and estimates](../trim88/README.md#conditional-theorem) and word `0100000`. Write $R_0,R_1$ for the progressions of 30 and 42 modulo 6 respectively.

**The classes at 198 and 330 lie in the same progression modulo 6. If 270 lies in $R_1$, then 396 must occur in $R_0$ and have a private point there.** In this last case the residues at 198 and 396 differ modulo 198.

## Proof

Use the [four candidate triples](../chain270Z/README.md) in the order 198, 270, 330, with first digits 0 or 1 for the corresponding progression. The only possible disagreement between 198 and 330 is `100`. The only possibility with 270 in $R_1$ is `010`.

Retain the same marked rows of 270 and the same discounts. Instead of taking the maximum charge of 396 over four destinations, fix its destination before choosing the weights. This is valid since $6\mid396$. The final character in each filename is 0 for $R_0$, 1 for $R_1$ or `S` for either small region. The maximum over the latter two also bounds zero in the case of absence. No extra length is charged as compulsory for 396.

* For `100` all three comparisons give a contradiction in each of the ten remaining geometries.
* For `010` both `1` and `S` give a contradiction in each of the 21 remaining geometries.

Thus `100` is excluded. In `010`, 396 is necessary. A redundant 396 could be removed without changing the word or the triple, so it has a private point. It therefore cannot be contained in 198.

## Verification

The [destination masks](check.py) call the [same verifier](../chain270Z/check.py) for 72 certificates containing 4,229 regional tests. The [first](replay.txt) and [second](confirm.txt) replays give minimum floors of 1228268132 and 1228268133 at scale $10^{15}$. The [enumeration](audit.txt) leaves 2,974 of 3,305 nominal assignments before adding 396, or 9,694 of 13,220 with the four choices at 396.

Use the [same inputs and helpers](../chain270Z/README.md#verification).

~~~sh
python3 -Bu check.py "$NOTE25" "$UPDATE" 2 --fast
python3 -Bu check.py "$NOTE25" "$UPDATE" 2 --signed
python3 -B audit.py
~~~
