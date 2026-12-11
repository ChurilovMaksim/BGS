# Actual coherent Dirichlet boundary phases: finite checks

Evidence covers exact Weyl sign conventions, certified harmonic constants, the independent dense native boundary matrix checks and a long relative echo at the literal kick. The finite Lean module checks integer identities and does not formalize Egorov or the angular limit.

```sh
python computations/verification/replay_native_boundary_finite.py
python computations/verification/replay_boundary_lacunary_response.py
python computations/verification/certify_boundary_harmonic_constants.py
python computations/verification/replay_numeric_endpoint_echo.py
cd formalization
lake env lean Bgs/DirichletBoundaryResponseGuard.lean
```
