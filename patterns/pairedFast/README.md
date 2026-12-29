# Optional exact prices for the pair of 70 and 210

This is an integer implementation of [the grouped price](../group420/bundle.py) for the pair `(70,210)`, with the [signed strip discount](../all270/signed.py). The underlying inequality is the [common-digit comparison](../common555D/README.md#joint-bound). Grouping requires both labels throughout the test and $7(1000-d_7)\ge 2000$, where $d_p/1000$ is the cap for prime $p$. These conditions are checked before the grouped calculation. Other groups, including the triple with 420, are outside this routine.

## Reproduction

In this directory run with assertions enabled and a compiler supporting signed 128-bit integers.

~~~sh
clang++ -O3 -ftrapv -std=c++17 -shared -fPIC grouped.cpp -o grouped.so
python3 -B audit.py | diff -u audit.txt -
~~~

The [test](audit.py) compares every output to `group420.bundle.special` with Python integers. Its [transcript](audit.txt) covers 15,510 prices on ten stored requests and twenty deterministic shuffles. The latter include cap boundaries, ternary rows with losses and unequal discounts in the two ternary bands. They are differential tests of the price routine. No exclusion depends on these shuffles.

To enable the implementation in a verifier that already imports `common555D.check` as `first`, add the following after configuring the ordinary method and before computing the prices.

~~~python
from pairedFast import accel
accel.install(first)
~~~

This changes the grouped branch of `first.price`. The ungrouped branch continues to use the previously selected method. The ordinary Python grouped calculation is available by omitting the installation. The direct entry point `accel.task((shape,caps,order,bands))` requires integral caps and exact rational bands. As in the signed routine, the denominator after incorporating multiplicities must be at most 2,000.

## Equivalence

Write $F=5^7$, $G=7^6$, $H=11^5$ and $L=F(1000-d_5)$, $V=G(1000-d_7)$, $W=H(1000-d_{11})$. The marks $u_i,v_i,w_i$ on the three axes are the respective prime powers $F,G,H$ multiplied by 1,000 and divided by $5^i,7^i,11^i$ for positive $i$. Use $L,V,W$ at index zero. The [wrapper](accel.py) checks the three depths, all 517 labels, their low ranks and the nine possible pairs of strictly positive exponents at 7 and 11. Thus on each of the eight 5-ranks the 25 objective values in [the native routine](grouped.cpp) cover the reference grid, including its endpoints. Adding a product of truncated lengths or a single linear term updates exactly these 25 values. With no product terms the maximum is still attained at an endpoint in each coordinate.

The Python reference initializes 70 with the cost of the pair and skips both labels in the order. The wrapper moves them to the first two positions preserving the relative order of every other label. At rank zero the pair has no effect. At ranks two and higher the first step adds the jump for $v_1$ twice. At rank one let $U=u_1-u_2$, let $n$ count the other rank-one targets of the same type and let $b$ denote the singleton length already charged minus $Fd_5$. If $b\ge -U$, the two targets on the common digit have length $U-\max(0,-b)$ each. They are present simultaneously over this length and absent together on the rest. The two grid evaluations therefore use $n+2$ and $n$ targets. If $b<-U$, the pair has vanished. Divide $\max(0,nU+b+U)$ by $U$. The quotient and remainder give the number of full targets and the length of one partial target, exactly the second branch of the Python interpolation. Updating a pure singleton changes the balance and can change this interpolation. The second label 210 has zero marginal charge.

To subtract the discounted term for labels coprime to 5, read rank zero of the full calculation. Only those labels reach it. Their list alone would have the same maximum on every rank, so its integrated cost is the rank-zero maximum times $L$. Multiply each signed discount by its rank multiplicity before clearing denominators. The resulting integer accumulation equals the ordinary charge minus the weighted strip charge. The final division in Python agrees with the reference successive ceilings since for any integer $k>0$ the identity $\lceil\lceil x\rceil/k\rceil=\lceil x/k\rceil$ holds.

## Integer bounds

The [ordinary size estimates](../loss0100/FAST.md#size-bounds) apply with both group members counted among the 517 labels. Put $B=GH\cdot10^6$. Each grid entry starts in $[-2B,0]$ and a label adds at most $B/7$, including either member of the pair. Every grid evaluation counts at most 517 labels, so the absolute value is below $2^{61}$. The rank widths sum to $L$. An integrated grid increment is bounded by $(517/7)LB$ and the separate singleton increment by $LB$. Thus the ordinary and discounted increments are each nonnegative and at most $75LB$ before multiplying by their scaled multiplicities. The absolute value of a running difference is bounded by the larger of the two nonnegative totals. The multiplicities sum to at most $2^{15}3^9$ before scaling, so the resulting bound is

```math
75\cdot78125000\cdot B\cdot644972544\cdot2000<2^{127}.
```

The final multiplication by $10^{16}$ and upward rounding use unbounded integers.
