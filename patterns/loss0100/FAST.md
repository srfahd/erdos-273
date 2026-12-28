# Optional exact mixed cost calculation

The default `confirm.py` commands use [occupancy.task](occupancy.py) with Python integers. The `--fast` option for [joint0003](../joint0003/README.md), [force66](../force66/README.md) and [quarter66](../quarter66/README.md) replaces just this function by [fast.py](fast.py) and [fast.cpp](fast.cpp). This is separate from the Note 25 helper for `check.py`. From this directory use

~~~sh
clang++ -O3 -ftrapv -std=c++17 -shared -fPIC fast.cpp -o prices5.so
python3 -Bu test_fast.py 4
~~~

The [test](test_fast.txt) compares every mixed price on twenty stored orders and twenty-four shuffled orders, including extreme caps. On the full set of 2,174 requests in `joint0003` both implementations give identical output in `confirm.txt`.

## Equality of the formulas

In the [independent kernel](../rederive339/kernel.py) take singleton 5 and target 7. When both pair exponents are positive, the possible pairs are exactly the Cartesian square of 1, 2 and 3. Thus there are five choices on either axis including zero and the endpoint. Store the scaled objective at all 25 pairs of breakpoints for each of the eight 5-ranks. Adding a requirement updates those values by the corresponding linear term or the product of truncated lengths in [the flow bound](../rederive339/README.md#pair-loss). For targets in rank one, the quotient and remainder of the surviving length by the rank width give the two evaluations in the linear interpolation. A pure singleton term updates the balance and can also change the interpolation.

The list prime to 5 acts identically at every 5-rank when evaluated alone. The values of this list can be read directly in rank zero of the full calculation. Multiply the increment there by the sum of all the rank widths to obtain the undiscounted strip increment. Accumulate the ordinary price minus the strip increment times its discount, clearing all discount denominators by a common factor. The final rounding in Python agrees with the two successive ceilings in `occupancy.task` since the common factor is a positive integer.

## Size bounds

Write $B=117649\cdot161051\cdot10^6$ and $L=78125(1000-d)$ where $d/1000$ is the cap at 5. The initial objective lies between $-2B$ and zero. Each pair label adds at most $B/7$, including the targets incorporated by interpolation. The larger target count with positive weight is at most the number of such labels. Thus each grid entry has absolute value at most $(2+517/7)B<2^{61}$ and its maximum is between zero and $(517/7)B$. All balance and width calculations fit in signed 64 bits as well.

The rank widths sum to $L$. A marginal increase of the integrated pair maximum is at most $(517/7)LB$ and the separate singleton increment is at most $LB$. Thus the gross and strip increments are both nonnegative and at most $75LB$. The discount lies in the unit interval. The absolute value of any partial sum of the signed contributions is bounded by the larger bound on the two nonnegative sums. The code checks that the common denominator is at most 2,000 and the total multiplicity at most $2^{15}3^9$. Hence the bound for the signed 128-bit accumulator is

```math
75\cdot78125000\cdot B\cdot644972544\cdot2000<2^{127}.
```

The final multiplication by $10^{16}$ and the ceiling use unbounded integers.
