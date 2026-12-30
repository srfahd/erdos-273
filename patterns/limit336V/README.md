# Two negative comparisons in 013-3

These are diagnostic calculations for the case where 270 lies with 30. A positive lower bound would exclude the indicated positions. A negative value from a particular list leaves the case unresolved.

Adopt [the placement of 336](../force336V/README.md#conditional-theorem) and [the notation for the physical comparison](../low88V/README.md#positions). Work in `013-3`. Put 270 on ninth zero of region 0 in digit case `D`, 180 on third 0 of region 0 and 112 on binary eighth 2. In region 1 put 126 on third 0, 198 on third 1 and 396 on half 1 in third 2. These are the positions in `D021C`. Take the usual extrema over the ninths of 378.

| Added condition | Physical comparison | Regional tests | Margin in units of $10^{-15}$ |
|---|---|---:|---:|
| `4`, 420 in region 1 on half 0 | Add one mark at 7 there when the count including the preceding two marks stays at most six | 151 | −5,521,200,382 |
| `6`, 600 in region 1 on half 1 | No extra physical contribution | 183 | −15,403,412,508 |

Each condition is tested separately. The [verifier](check.py) uses [two proposed lists](weights.gz), computing the demand less charges and the physical credit independently. The [fast](fast.txt) and [signed](signed.txt) floors agree in both cases. This says nothing about optimality over other lists or about the existence of a cover.

Use the [external inputs and compiled evaluators](../oneFull/README.md#running-the-22-tables-together) with assertions enabled in this directory.

~~~sh
for mode in fast signed
do
    python3 -Bu check.py "$NOTE25" "$UPDATE" "--$mode" | diff -u "$mode.txt" -
done
~~~
