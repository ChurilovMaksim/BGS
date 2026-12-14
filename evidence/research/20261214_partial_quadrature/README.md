# Six native partial turns: exact replay and audit

[Canonical proof](../../../mathematics/fixed-map/physical_native_7power_partial_quadrature.md).
The correction at nonzero coupling concerns the six clocks in the indicated
arithmetic class only, not the full Heisenberg band or a spectral limit.

Run from the repository root:

```sh
python computations/verification/replay_native_partial_7power_quadrature.py
python -OO computations/verification/replay_native_partial_7power_quadrature.py
lean formalization/Bgs/NativePartialQuadratureGuard.lean
```

The two Python modes gave byte-identical JSON output. The exact replay
covers 324 physical clock cases, 1,135,680 direct ket actions,
109,536 exact phase representatives, 111,132 dominant and 367,500
primitive lag instances, and 4,096 pair tests. The primitive incomplete
lags are kept separately; substituting the complete Gauss sum there gives
incorrect energy coefficients. The all-degree bound is proved using one
marked date; the replay separately checks 192 marked orbits and 254,524
dates in finite fixtures. The trigonometric enclosures use rational
arithmetic for the real seventh-root values. No time evolution of a
large finite matrix is simulated. Five deliberate errors in the
ket convention, Gauss sign, lag multiplicity, pair weights and endpoint
were rejected in both Python modes by the independent replay check.

Source SHA-256:
`c87edca95e11a77f1f634665933227bd3e7f5e53f687218989950dcab49446af`.
Identical stdout SHA-256:
`1184608d7adfc4461bf5ad6e42d70e47cfc0c76a4fa805c0885b57199ce3e684`.

The independent proof check identified and corrected the physical
Weyl ket sign before the final replay and checked the partial-clock
trace-norm remainder and finite arithmetic margins. Lean checks the integer
endpoint and the rational inequalities in the final error budget only.
It does not formalize the Weyl trace calculation or the norm lemma.

Standalone Lean 4.33.1 guard compiled successfully; source SHA-256:
`fdd5e521001e3cb77310c134733cbfbca4fc36ff2f71754b7ff4235129c2956a`.
This was a direct file check, not a claim that the entire Lake build has
been run locally.
