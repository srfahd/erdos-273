# Fixed-phase discrepancy in the review of MZK6SK

The [public review](https://erdosproblemaday.com/submission/mzk6sk) reproduced both complete checks of [the submission](https://github.com/srfahd/erdos-273/tree/ce03aae13a961a3819d562ef0105e81b1eb78b0a). It also reported a different integer for an auxiliary example. The example uses 18 fixed phases at $t=0.184250$. The proof uses all normalized placements at $t=0.184600$.

## Controlled comparison

On arm64 with Apple Clang 21.0.0 (clang-2100.3.34.2), vary the compiler option `-ffp-contract` independently for the first-digit and higher-power payment generators. Keep the integer stage and crossing inputs, reference matrices, threshold and evaluation binary fixed. The resulting [four runs](../checks/cut-review.txt) give the following mode-3 signed deficits in units of $1/(100H)$, $H=16003008000000000$.

| First digits (fitted) | Higher powers (late) | Signed deficit |
|---|---|---:|
| on | on | −103839136604808 |
| on | off | −103839136604808 |
| off | on | −103839136606074 |
| off | off | −103839136606074 |

The first pair matches the recorded value and the second matches the review. The normalized difference is $1266/(100H)$, about $7.91\times10^{-16}$. The control in mode 0, which uses neither replacement table, is identical for all four runs. This isolates a sufficient cause for the difference on this machine. The reviewer's compiler settings are unknown.

## Why the sign is stable in these runs

The [generator](../dozen/tariff.cpp) uses floating-point updates in `water` to propose payments. A fused multiply-add can round once where two operations round twice. Converting the proposals to integers can give different payments. The generator then repairs the payments in integers, checks the capacities and requires zero unpaid balance. See the [rounding argument](../dozen/rows.md). Both sets of proposals close this particular example. The full verifier requires all roots to close and uses no numerical value from the example.

From the repository root, run `python3 -B -m cut.review`. The [diagnostic](review.py) generates four payment tables, crosses each first-digit choice with each higher-power choice, and prints the four modes. The option permits contraction when set to `on`. The target and compiler may still produce identical results for both settings. This experiment reuses the original stage data and does not implement a second independent stage calculation.
