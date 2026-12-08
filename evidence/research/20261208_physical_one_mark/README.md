# Finite Hessian certificate for the physical one-mark estimate

The [proof](../../../mathematics/fixed-map/physical_one_mark_ridge_collective_20261208.md)
uses this exact check for a uniform curvature margin of the actual
kick symbol. It combines the margin with independent analytic
arguments; this replay is not a trace-law simulation.

```sh
node computations/verification/physical_one_mark_hessian_replay.cjs
```

**PASS, 8 December 2026.** The two rational half-angle charts test
80,002 grid points with exact BigInt arithmetic: 79,804 curvature cases
and 198 mixed cases. The derivative margins and the transfer from the
symbol to the action are in the proof. No asymptotic or Lean check is
claimed for the rest of the proof by this finite replay.

Replay-source SHA-256: `00b360e9f13e7f9a63dee4d5e99fe1de54627f02cfc00ab30bdfff3fc3e3d3cd`.
