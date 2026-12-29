# Counting forbidden residues modulo 25 in 333D-1111

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with 88 absent or even. **In `333D-1111` with 112 in the half of 28, the class of 180 cannot occupy the even half of region 0.** This is position `000` in the [eight-position partition](../double1111/README.md#partition). All four parity strings `ELL`, `ELS`, `ESL` and `ESS` are included. The proof leaves 240 and 420 unrestricted.

Suppose otherwise. Write $G$ for the common digit modulo 5 of 70 and 210. Use [the digit comparisons](../g333/README.md) for `ELL`, `ESL` and `ESS`, and [the transfer to ELS](../all1111/README.md#the-parity-string-els) for the other parity choice. Thus 10, 30, 40 and 60 have distinct digits, with 60 on $G$. Both 100 and 150 occupy the remaining digit, with different residues modulo 25. By [the last comparison at 180](../g333/README.md#the-digit-of-180-in-000) and its transfer, the digit of 180 is that of 40 or of 150.

## A sharper upper bound off the common digit

On the transformed large parity write $x=2q$ and denote the region by $z=0,1$. Use the [normalization of 112](../t355/aligned/README.md). Write $T$ for the ternary third of 180 in region 0. Both large regions keep all 81 rows. In a physical cell, at least $k$ of the 20 residues modulo 25 outside $G$ are forbidden at the singleton stage. Away from the support of 180, take

```math
k=5(2-z+[q\equiv1\pmod4])+[q\text{ odd}]+[z=0].
```

Indeed 10 forbids a whole digit, as do 30 in region 0 and 40 on the indicated quarter. Further, 100 forbids one residue modulo 25 for odd $q$, and 150 forbids another in region 0. These contributions are mutually disjoint and avoid $G$. Ignore 250 in this count.

On $T$ with even $q$ take $k=15$. The classes of 10, 30 and 180 then occupy three different digits outside $G$. Ignore 150 here, since it can be contained in 180.

Put $v=\gamma_5/5$. The singleton measure has density at most $\gamma_5$. Its mass outside $G$ is at most $(20-k)\gamma_5/25$. In [the two layers of the high and pure bounds](../full331/README.md#an-additional-discount-off-the-common-digit) use the width

```math
\min\left(1-H_5(a),\ \max\left(v,\frac{(20-k)\gamma_5}{25}\right)\right)
```

off $G$, where $a$ is the usual compulsory sum at 5. This width is at least $v$, so only the rank-zero term of 5 changes. As in that argument each layer is bounded before sorting the binary and ternary bands. No overlap is charged as an additional gain in the demand.

## Addresses and comparisons

Retain the [physical lengths for 180 and 270](../double1111/README.md#widths-for-the-two-ternary-marks), the [support bound for unlisted labels](../tail355/README.md) and [the omission of 70 on the odd half in region 0](../g333/README.md#three-alternatives). The latter uses 60 on $G$. The four parities use the same [split for 198, 330 and 336](../odd333/README.md#positions).

* `N` puts 198 outside region 1.
* `YN` puts 198 in region 1 and 330 outside region 1.
* Otherwise both lie in region 1. In `outside` the class of 336 is anywhere except the even half of region 1. In `even` it lies there at $q=r\bmod8$, with $r=0,2,4,6$ checked separately. For `even` use the [individual length of 336 at 7](../mark336/README.md#the-octant-of-336-in-011) in the physical bounds.

Assign any absent label among 198, 330 and 336 a nominal address outside region 1. Keep one address per label across all tests. The four choices of $r$ use the same weights and different physical coefficients.

## Verification

The [verifier](confirm.py) checks 768 address choices and 640 assignments for the count modulo 25. Its [28 comparisons](replay.txt) use 16 vectors with 2,937 regional tests counting each use, including 1,041 double events. The [width audit](../double1111/form.py) checks 752 sets of widths, expanding every third of 180 and every ninth of 270. The minimum normalized margin times $10^{15}$ rounded down is **1,241,065,228** in `ESL` with $r=2,4,6$.

Use [the two external inputs](../choice389/README.md#replay) and run from this directory. The optional flags `--fast --paired` enable the integer accelerators. Add `--cross` to recompute the altered mixed prices in Python.

~~~sh
python3 -Bu confirm.py "$NOTE25" "$UPDATE"
~~~

## Effect of the new count

The [controlled comparison](contrast.py) fixes the vector `ESL-even` and $r=2$, with the same orders, prices and addresses. The [margin](contrast.txt) on the preceding scale changes from $-29{,}837{,}898{,}323$ to $1{,}241{,}065{,}228$ when the count outside $G$ is enabled. The first sign concerns this vector only.

~~~sh
python3 -Bu contrast.py "$NOTE25" "$UPDATE"
~~~
