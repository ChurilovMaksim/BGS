# Compatible fourth moments and wrapped strip controls

Independent finite checks cover modular endpoints, circuit trace normalization, signed orbit collapse, irrational wrapping and the single midpoint additive cover. Dense and small-kick diagnostics are explicitly labeled. Lean verifies selected exact inequalities rather than the analytic perturbation and microscopic conclusions.

```sh
python computations/verification/replay_hyperbolic_weyl_general_routing.py
python computations/verification/replay_modular_weyl_compatible_fourth.py
python computations/verification/replay_modular_weyl_orbit_sum_damping.py
python computations/verification/replay_weyl_subheisenberg_escape.py
python computations/verification/replay_weyl_wrapped_strip_polylog_escape.py
cd formalization
lake env lean Bgs/HyperbolicWeylGeneralRoutingGuard.lean
lake env lean Bgs/HyperbolicWeylSubHeisenbergEscapeGuard.lean
lake env lean Bgs/HyperbolicWeylWrappedStripGuard.lean
```
