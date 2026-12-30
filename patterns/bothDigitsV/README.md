# The two digits of 180 and 270 in the region of 42

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and placements for a proper first witness set](../proper111/README.md#conditional-theorem). In particular we are in `0100100`, `555T`, orientation `111`, with 150 in the region of 30 and 210 in the region of 42. Write $a_m$ for the residue of the class at modulus $m$.

**If 180 and 270 both lie in the region of 42, then**
```math
a_{180}\equiv a_{270}\equiv a_{30}\pmod5,\qquad
a_{180}\not\equiv a_{270}\pmod9 .
```

## Proof

Use [the comparison on the opposite half](../both180V/README.md#proof). Since 180 has to lie on the half of 60, in the mixed prices replace the transformed residue of 180 by 10 modulo 12. Keep all other mixed positions unchanged. Use the same seven domains, the same choices of ternary representatives for `S` (same third) and `D` (different thirds), and the same extrema over those choices.

The labels 180 and 270 have private points by [the omission argument](../absent180V/README.md#conditional-theorem) and [the location of 270](../proper270T/README.md#conditional-theorem). Hence both avoid the digit of 10 modulo 5, since 10 divides both moduli and they have the same parity as the class at 10. The five digits of 10, 30, 40, 60 and 100 are [all distinct](../other100T/README.md). Write $G$ for the digit of 60 shared with 70 and 210.

For region $z$, binary eighth $t$ and ternary ninth $j$, let $X$ indicate $z=1$, $t$ odd and $j\equiv h\pmod3$, and let $Y$ indicate $z=1$ and $j=y$. Use the physical counts from the previous comparison with $I_{180}=X$ and $I_{270}=Y$. Keep 126 on third 0. Only in `T` below, add the contribution of 198 to $11c$ on its third in region 1, taking extrema as before over all three choices. Its position does not change the discount bands at 5.

Use the following comparisons separately. Each letter is followed by `S` or `D`, except that `C` is needed only with `S`.

| Test | Agreement modulo 5 | Fibres | Change |
|---|---|---|---|
| `F` | 180 with 100 | $X$ | Drop the lift of 100 |
| `T` | 270 with 100 | $Y$ with odd $t$ | Drop the lift of 100 |
| `Q` | 180 with 40 | $X$ in quarter 1 | Drop one copy of the row |
| `U` | 270 with 40 | $Y$ in quarter 1 | Drop one copy of the row |
| `G` | 180 with 60 | $X$ | Empty grouped event |
| `B` | 270 with 60 | $Y$ | Empty grouped event |
| `C` | 180 with 270 | $X$ and $Y$ simultaneously | Drop one copy of the row |

### Bounds on the physical list

Use [the singleton savings and the empty group argument](../digit180T/README.md#proof) with the supports above. These two rules apply on the complete physical list before compression. The mixed prices retain the nominal positions and lengths.

In `F` and `T` a whole row covers the lift of 100. In `Q`, `U` and `C` a row is repeated. For the shortened length $`a'`$ at 5 use the original length $a$ less $1/25$ for a lift or $1/5$ for a row on the indicated fibres. Recalculate the bounds, including the mixed discount bands, with $`a'`$. Add the singleton credit
```math
\gamma_5\big((a-\delta_5)_+-(a'-\delta_5)_+\big).
```
Indeed restoring this length on the comparison intervals only increases the suppressed widths, and the difference of the two losses cannot decrease with additional compulsory length. The deletion is confined to the region of 42, disjoint from any reassignment used to omit 150.

In `G` and `B` the active row forbids the entire digit of 70 and 210. In grouped tests only, on the indicated fibres omit both marks at 7 for the physical high and pure terms and for the intersection credit. Keep 330 marked at 11. Add $w_1(a)(B_2-B_0)$ to the resulting credit by [restoring the empty group on its comparison interval](../meet270T/README.md#a-completely-forbidden-row). Leave ungrouped tests unchanged. No additional marked labels at 7 are used.

On quarter 1 of region 0 keep the factor $112/200$ on the pure term. In region 1 use only the ordinary capped discount at 5 even if the physical length exceeds 800 thousandths. Each physical discount profile at 5 depends up to permutation of the ninths only on `S` or `D` within its test. The marks and the positions of 126, 198 and 378 do not affect that profile.

All these comparisons have positive lower bounds. The first six exclude every digit except that of 30 for both 180 and 270. The last excludes a shared third now that both digits coincide. This proves the theorem.

## Verification

The [verifier](check.py) uses [eight lists of integer weights](weights.gz). Each domain has one list except `013-3` which uses a separate list for `T`. Across 91 comparisons there are 8,693 tests counting repetitions, including 2,043 grouped tests. The smallest lower bound is 820,116,764 in units of $10^{-15}$ in `012-1-TD` in [both](fast.txt) [modes](signed.txt).

The [audit](audit.py) checks the projected addresses, the coverage of the ternary positions, the physical counts, both expressions for the empty event credit, the rank profiles and the grouped and averaged prices. See [the audit transcript](audit.txt).

Follow [the input and build instructions](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
~~~
