# A half restriction at 420 when 270 lies with 30

**Fahd AfwAllah** · 30 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, estimates and placements of the digit comparison](../finish100V/README.md#conditional-theorem). Thus the geometry is `555T` with orientation `111`, 150 in the progression $R_0$ of 30 and 210 in the progression $R_1$ of 42. The first witness set $A$ is proper. Suppose 270 lies in $R_0$.

**If 420 also lies in $R_0$, it must agree with 28 modulo 4.**

## Proof

Suppose 420 lies in $R_0$ on the opposite half from 28. In transformed addresses this means residue 0 modulo 6 and residue 2 modulo 4, together residue 6 modulo 12. Impose this condition in the mixed prices.

By [the common digit result](../finish100V/README.md), 70 and 60 agree modulo 5. Take [the seven domains](../batch111/README.md#seven-domains) of $A$ and the quarter of 88. In each domain use D and F from [the comparison at 600](../low600V/README.md#proof) with suffix `89`. Drop its restriction at 600. Keep the region restrictions at 240, 270, 330, 336 and 378, and the parities at 250 and 280.

The [physical comparison](../low600V/README.md#physical-comparison) is unchanged. In particular 420 contributes no mark. Neither 112 nor 198 nor 600 is used in the physical counts. The two cases account for every digit of 270 modulo 5, and the three representatives for the ninth of 378 still suffice. Every comparison gives a positive margin, excluding the assumed address.

## Verification

The [verifier](check.py) uses [integer weights](weights.gz) on 953 regional tests, 263 grouped. The minimum normalized floor in units of $10^{-15}$ occurs at `012-0-F` and equals 203,145,339,456 in [fast](fast.txt) and 203,145,339,457 in [signed](signed.txt) arithmetic. The [audit](audit.txt) checks 440,608 projected residues, physical profiles over all nine positions of 378, mixed support lengths and grouped prefixes.

Use the [external inputs and compiled evaluators](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py "$NOTE25" "$UPDATE" --signed | diff -u audit.txt -
~~~
