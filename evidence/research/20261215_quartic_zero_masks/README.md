# Single-kick fourth moment and exact-zero resonant masks

[Fourth moment](../../../mathematics/fixed-map/physical_native_single_kick_quartic.md)
and [zero masks](../../../mathematics/fixed-map/physical_native_exact_zero_resonant_masks.md).
Both statements keep the original literal physical kick. They address a
single translated kick and fixed selected hybrid schedules, not the
signed Heisenberg-band law.

```sh
python3 -B computations/verification/replay_native_quartic_zero_masks.py
python3 -BOO computations/verification/replay_native_quartic_zero_masks.py
lean formalization/Bgs/NativeQuadraticQuarticGuard.lean
```

Normal and optimized replays reproduce the same JSON. They check
3,200 polynomial fibers, the two integer differential filters and
the finite matching quadruple counts. Lean checks the filters'
coefficients and norms and the cleared power-count identities,
not the analytic trace asymptotic or the transfer of the mask.
Independent audit covered the four-pulse remainder, weighted
translation and coarse-coordinate scope.
