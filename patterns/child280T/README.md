# The digit of 280

**Fahd AfwAllah** · 29 December 2026 · [Attribution and review status](../../README.md#attribution-and-review-status)

## Conditional theorem

Assume [the frame, twelve pairs and estimates](../trim88/README.md#conditional-theorem) with **88 absent or even**. In `333T-1010Y` and `555T-1010Y` with 180 in region 0, **280 agrees with 70 and 210 modulo 5**.

Use [the position and digits at 240](../last240T/README.md) with $x=2q$ on the large parity, 112 at octant zero and 40 at quarter 1. Put 240 at octant 3 by the [interchange of octants 3 and 7](../locate420T/README.md). Mark 750 throughout region 0 and allow 400 freely in `555T`. In `333T` mark each of the eight possible large octants of 400. Take the four even octants at 336 by maximizing each coefficient after sorting. The low charges use one common address per label, with [420 in region 1](../locate420T/README.md) and [280 in the half of 28](../locate280T/README.md). Thus for 420 use $x=4,10\bmod12$ and for 280 use $x=0,4\bmod8$.

## Seven leaves at 5

The private point of 280 in region 0 leaves only the digit $G$ of 70 or the digit $F$ of 150. Suppose it is $F$. Throughout region 0 the child of 150 covers five leaves modulo 125. By [the placement of 250 and 750](../p240T/README.md) there are two more distinct leaves of $F$ outside this child, covered by 250 and 750. These seven leaves are forbidden everywhere in the region.

Use the [shortening rule at 5](../locate420T/README.md#the-four-comparisons) at caps $1000\delta_5\le456$ in whole tests, at most 656 in tests in the even half and at most 496 in tests in the odd half. These bounds come from the physical singleton sums of 10, 30, 150, 250 and 750, with 60 on the even half and 100 on the odd half. Thus no spare capacity is needed for the full list. With $\gamma=1/(1-\delta_5)$ the interval for 280 has length at most
```math
 \gamma\left(\frac15-\frac7{125}\right)
   =\frac{13}{20}\frac{\gamma}{5}+\frac7{20}\frac{\gamma}{25}.
```
All other ordinary indicators at 5 are constant between the two endpoints. Hence average the ordinary kernel and the kernel with 280 at depth two on this axis with weights $13/20$ and $7/20$. At higher caps keep its ordinary price. At each endpoint shorten 70 as in [the common-digit comparison](../common180T/README.md#domains-and-the-price-of-70). Give weight $4/6$ to its deeper ternary kernel on tests in the odd half and $1/6$ elsewhere. Apply the two averages successively, retaining the same orders. The rank-zero correction omits 70 and 280.

## Verification

The [verifier](verify.py) checks four parity strings and recalculates every marked octant, including when a file is reused. Its [36 comparisons](replay.txt) use 24 files, 3,174 tests and 1,236 double events. The minimum normalized lower bound, multiplied by $10^{15}$ and rounded down, is **13,436,640,886**. Thus $F$ is impossible.

For subsequent comparisons with 280 on $G$, the same code also implements the [joint ternary shortening](../odd180T/end.md#the-ninth-of-270) of both labels. In tests confined to the odd half, 280 has no compatible charge, so only 70 needs the removal of both $T$ and $Y$ there.

Run from this directory with [the two external inputs](../choice389/README.md#replay). Optional flags `--fast --paired` enable the integer accelerators. Use `--cross` with these flags to check each virtual price in Python.

~~~sh
python3 -Bu verify.py "$NOTE25" "$UPDATE"
~~~
