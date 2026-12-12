# Mixed-lag signed ribbon controls (12 December 2026)

Reproduce from repository root with

```sh
python computations/verification/replay_native_mixed_lag_signed_kernel.py
```

Compare the JSON standard output with `rational.json`. The executable uses
only Python standard-library exact integers and fractions. It checks all four
ribbon wedges against the reduced phase at 59,049 combinations, 14,400 coarea
Jacobian identities for integer area-preserving hyperbolic linear matrices
(including the equal-lag zero control), and 150 Gaussian determinant identities.
The linear test maps are **not** substitutions for the fixed nonlinear map in
the theorem. These checks certify finite algebraic interfaces only; they do not
simulate physical long orbits, prove the asymptotics, or compile a Lean proof.
