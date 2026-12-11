# Mixed Dirichlet sewing and principal reset: finite checks

The replay receipts cover integer Dirichlet arithmetic, exact cyclotomic first response, literal high-precision matrix products and the finite Green reset. These and the scoped Lean results do not prove the analytic channel estimates or the original BGS limit.

```sh
python computations/verification/replay_dirichlet_bare_seams.py
python computations/verification/replay_literal_dirichlet_arc_echo.py
python computations/verification/replay_exact_arc_linear_response.py
python computations/verification/replay_principal_arc_split.py
python computations/verification/replay_principal_arc_green_reset.py
cd formalization
lake env lean Bgs/DirichletArcEchoGuard.lean
lake env lean Bgs/NativePrincipalArcResetGuard.lean
```
