# Third-order partial-turn replay

[Canonical proof](../../../mathematics/fixed-map/physical_native_7power_partial_cubic.md).
The analytic result is an extension to the six selected partial turns of
the original map, through n=59 at the literal strength. It does not bound
any full plateau or assert exact cubic cancellation.

```sh
python3 -B computations/verification/replay_native_partial_7power_cubic.py
python3 -BOO computations/verification/replay_native_partial_7power_cubic.py
lean formalization/Bgs/NativePartialCubicGuard.lean
```

The Python runs agree byte for byte. The replay uses the exact companion
TRACE-743 source; it checks 85,796 split-pair substitutions, 65,536 labeled
triangle instances, 671,034 candidates for the two-root-class bound, and
10,000 binary-split sizes. It also checks the real rational sign margin and
outward error budgets. It does not instantiate a full evolved operator or
certify the analytic Schatten recurrence. The weighted energy error at
the endpoint is below .008957559494 times kappa squared.

Replay SHA-256:
`e661bc1660d537adcef5f656287e5d45ee0774ddda1255efc7ce4f690d369840`.
Companion SHA-256:
`c87edca95e11a77f1f634665933227bd3e7f5e53f687218989950dcab49446af`.

The independent proof audit checked the normalized Schatten joins, the
mixed-content output polynomial, the per-clock rather than full-period
multiplicities, the cubic coefficient normalization, and the finite
endpoint. Lean checks only the cleared integer endpoint and arithmetic
error budgets, not the analytic proof or the spectral statistics.

Standalone Lean 4.33.1 passed. Guard SHA-256:
`0f2b35da31cd91c05e0bbb046ff897915d62e751d8f4a6db0bf36d4ba61945cb`.
This is not a local full Lake build.
