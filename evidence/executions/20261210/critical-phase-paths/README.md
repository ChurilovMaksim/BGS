# Exact finite phase-path geometry controls

The [path theorem](../../../../mathematics/fixed-map/physical_parametric_eigenphase_path_tightness.md)
and [continuity theorem](../../../../mathematics/fixed-map/physical_parametric_eigenphase_continuity_equation.md)
use the actual physical family, but their finite exact replay uses rational
synthetic tracks to check the periodic visitor, current, and chain-rule
identities separately. Lean checks finite summation and variation inequalities.

```sh
python -O computations/verification/replay_critical_path_kinematics.py
cd formalization
lake env lean Bgs/CriticalPhasePathGuard.lean
```
