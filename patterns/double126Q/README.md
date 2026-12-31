# Two nested conditions overlapping 270 in the progression of 42

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and hypotheses used to separate the two pairs in the progression of 42](../common0Q/README.md#conditional-theorem). In word `0100100`, geometry `555T` and orientation `111`, write $R_0,R_1$ for the progressions of 30 and 42 modulo 6 respectively. Thus 180 lies in $R_0$ on the half of 28.

**If 270 lies in $R_1$, its residue differs from that of 126 modulo 18.**

## The remaining six positions

Suppose 270 is in $R_1$ on the third of 126. By the calculations in [quarter 0](../discount126Q/README.md) and [quarter 3](../discount3126Q/README.md), 270 and 378 agree modulo 54. Normalize their ninth to 0. The tags are `qBLi101h` with $(q,i)=(0,0),(0,2),(3,0)$ and $h=0,1$. Use [the same domains, physical counts and prices](../discount126Q/README.md#the-four-positions) with suffix `90` at the actual quarter and eighth. No positions of 336, 400 or 352 beyond those in that comparison are required.

## Nested indicators in the rank-zero loss

Use [the notation for the increment before sorting](../discount126Q/README.md#an-increment-before-sorting). In $R_1$ the indicator of 126 is $I=[j\equiv0\bmod3]$ and that of 378 is $J=[j=0]$. These are indicators of the presence of the labels after fixing the binary and ternary coordinates. Both conditions count in the length at 7 where both are present. Put

```math
\tau_1=P(b+1,c)-P(b,c),\qquad \tau_2=P(b+2,c)-P(b+1,c).
```

Here $b\le3$ since 336 is unmarked.

Condition on the fixed labels and on $J\le I$ in the complete physical lists. The resulting family is closed under coordinatewise minimum and maximum. On this family

```math
C'=C-\tau_1 I-\tau_2 J
```

is increasing. Indeed, between two comparable lists, insert 126 before 378 if both must be added. Inserting 126 increases $C$ by at least $\tau_1$. When 378 is inserted, 126 is already present, so the increase is at least $\tau_2$ by increasing differences. Other insertions cannot decrease $C$. Starting with the fixed list gives nonnegativity. The subtracted terms are modular, so $C'$ remains supermodular.

Apply [the modular comparison](../discount126Q/README.md#keeping-the-modular-contribution) to $(D_{\max}-D)C'$. Binary and ternary compression preserve $J\le I$, since maxima and minima preserve the relation. In the sorted comparison $I$ occupies the first three ninths and $J$ the first ninth. Both thus see ordinary discounts. In the physical comparison both indicators cover the exceptional ninth 0, each over its full binary width. The combined deduction is therefore

```math
\frac{\tau_1+\tau_2}{864}\sum_{t\in T}\big(D(t,0)-D(t,1)\big).
```

As before, this deduction is made before telescoping the original sorted expression. No restriction is imposed on the order of the labels in the price calculation.

The six margins are positive, excluding the common third.

## Verification

The [verifier](check.py) uses [six integer lists](weights.gz) and 800 regional tests in each mode. Normalize the base, intersection saving, additional deductions and combined overlap as in [the single increment calculation](../discount126Q/README.md#verification). The least floor at `3BL0101190` is 12256998401 in both [fast](fast.txt) and [signed](signed.txt) arithmetic.

The [audit](audit.py) checks [193 overlap deductions](audit.txt) by integrating both indicators separately, as well as the domains, coefficients and interval deductions. The [price review](review.py) checks [6,204 clipped prices](review.txt) by direct integration. From this directory use [the external inputs and evaluators](../even420V/README.md#verification).

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
