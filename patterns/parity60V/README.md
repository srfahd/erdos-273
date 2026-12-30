# Locating 112 and 240 in case X with a large 250

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the hypotheses of the exterior comparison](../exterior60V/README.md#conditional-theorem) and suppose 250 is odd. Thus in word `0100100`, geometry `555T` and orientation `111`, 150 is in the progression $R_0$ of 30 modulo 6, 210 is in the progression $R_1$ of 42 and 70 and 210 agree with 60 modulo 5. The class at 270 is absent, even or already covered by 6, 10 and 30.

**The class at 112 agrees with 28 modulo 4 and 240 is odd. Both have private points.**

## Proof

Use [step B of the exterior comparison](../exterior60V/README.md#two-steps), with its conclusion that 330 and 378 both lie in $R_1$. Thus for 378 the cumulative price now uses transformed residue 4 modulo 6. Keep the 330 mark.

On the ternary axis in $R_1$, write the transformed coordinate as $1+3j$ modulo 27, with 126 on the third $j\equiv0\pmod3$. Place 378 on ninth $p$, meaning $j=p$ modulo 9. There are two possibilities up to symmetry. The third of 126 is fixed, the two other thirds can interchange and ninths within each third can permute. Transport all finer placements as well. This gives $p=0$ on the third of 126 and $p=1$ elsewhere.

On this ninth of $R_1$ increase the individual count $b$ at 7 by one for 378. Its class occupies the whole indicated binary parity. Now $b\le4$ even with 28, 42 and 126, so $b+2\le6$ including the pair 70 and 210. This changes only the physical coefficients. The mixed calculation already charges 378, and the bound on its projected address needs only its region. All clipping and mark conventions remain unchanged.

For each quarter of 88 up to symmetry and each choice of $p$, perform two separate tests.

* H allows 112 every transformed address except 0 modulo 4. Leave 240 free.
* P restricts 240 to odd transformed parity. Leave 112 free.

Each includes absence of its target via a nominal small address. Neither 112 nor 240 contributes to the prescribed individual counts. The twelve positive margins rule out both violations. The hypotheses permit removing either redundant label, proving privacy too.

## Verification

The [verifier](check.py) uses [four integer lists](weights.gz) with 1,422 tests counted with multiplicity. The smallest normalized floor is 2003252462 in units of $10^{-15}$ in [fast mode](fast.txt) and [signed mode](signed.txt), at `3XLB1H`. The [audit](audit.py) checks [the ninth normalization, 377,664 projections and 31,896 physical cells](audit.txt) with multiplicity. The [direct integration](review.py) checks [25,850 prices on 50 clipped tests](review.txt).

Use [the external inputs and evaluators](../grouped40V/README.md#verification) in this directory with assertions enabled.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
