# The digit of 270 when 40 and 150 agree modulo 5

**Fahd AfwAllah** · 31 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame and estimates used to place 270](../right150W/README.md#conditional-theorem). Thus the word is `0100100`, the geometry `555T` and the orientation `101`, with 150 in the progression $R_0$ of 30 modulo 6 and 210 in the progression $R_1$ of 42. Suppose that 40 and 150 agree modulo 5.

**The classes at 70, 210 and 270 have the same residue modulo 5.** This does not require prescribing the residue of 100 modulo 5.

## Proof

Use [the placement and private point of 270](../right150W/README.md) and its cited results. Since 270 is in $R_0$ its digit at 5 differs from those of 10 and 30. The [first test](../liftR1/README.md#private-columns-in-the-progression-of-30) on quarter 0, which belongs to $A$, gives distinct digits at 10, 30, 60 and 150. The [shared digit of 70 and 210](../left60W/README.md) differs from those of 10, 30, 40 and 60, and hence from the digit at 150. These are all five digits.

It suffices to exclude two possibilities for 270. Denote by F agreement modulo 5 with 150 and by W agreement with 60. Use quarters 0, 1 and 3 of 88 as before. Independently normalize the third of 126 in $R_1$ and the ninth of 270 in $R_0$ to zero.

Keep the [physical counts and mixed addresses](../right150W/README.md#coefficients-and-credits) without marking or restricting 336 and without marking 198. Change the address of 270 to $R_0$. Its term in the nominal length $a$ at 5, in thousandths, is now 200 on ninth 0 of $R_0$ and zero elsewhere. Write $Y$ for this ninth. In $R_0$ take the following total reductions $s$.

| Location | F | W |
|---|---:|---:|
| Off $Y$, quarter 1 | 40 | 40 |
| Off $Y$, other quarters | 0 | 0 |
| On $Y$, quarter 1 | 240 | 40 |
| On $Y$, quarters 0 and 2 | 40 | 200 |
| On $Y$, quarter 3 | 40 | 0 |

In F, 40 covers both 150 and 270 in quarter 1 of $Y$. In the rest of $Y$, 270 covers 150. In W, 60 covers 270 on the even quarters of $Y$. In either case 40 covers 150 throughout quarter 1.

Apply the same [singleton saving](../left60W/README.md#physical-counts-and-prices) with these reductions, retaining all nominal mixed inputs. If $a'=a-s>800$, use 800 for the physical bounds and scale only the pure coefficient by $(1000-a')/200$. Indeed $a'$ is then 808 or 848 and we are in $R_0$, with just the mark of 70. Its enlarged event fills the selected measure, as in [the earlier pure-coefficient calculation](../left112T/README.md#a-smaller-pure-coefficient-and-a-zero-measure). In $R_1$ use the same pair and mark of 330 as before, discarding the mixed saving. All six margins are positive, excluding F and W.

## Verification

The [verifier](check.py) uses [five lists](weights.gz) on 761 regional tests per mode, 205 grouped. The least margin at scale $10^{-15}$ occurs at `1W` and equals 23985052950 in [fast mode](fast.txt) and 23985052951 in [signed mode](signed.txt). The [audit](audit.py) checks [216 nominal placements, 188,832 address projections and 20,016 physical cells](audit.txt) with multiplicity. The [price review](review.py) independently integrates the mixed prices of the two large regions. Use [the same external files and evaluators](../same60W/README.md#verification).

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
python3 -B audit.py | diff -u audit.txt -
python3 -B review.py "$NOTE25" "$UPDATE" --signed | diff -u review.txt -
~~~
