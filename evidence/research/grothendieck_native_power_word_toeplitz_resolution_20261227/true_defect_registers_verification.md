# Independent mechanical execution: the true native defect-register companion

Article `hard_monitor_true_defect_registers.md` SHA-256 `1cf64e869e3b42bc3c192c88e64d7060130fae3671f2dbbd7a307e055ef8cc2a`; independent analytic review `audit_true_native_defect_registers.md` SHA-256 `3d0571a582cbc853926f80c791bdff0da524a12fd8b358969ada4fd3e59cac92`. Independent finite checker `check_true_native_defect_registers.py` SHA-256 `985c192830934379ecf31d296007b483aed0b5325fa98dab78159393b17a2666`; author's narrow formal kernel `HardMonitorDefectRegistersFinite.lean` SHA-256 `2bf35f0a63cb3b97583ee385a9e155d0752deafcd5706a254ce37ea122b7b399`, independently run for this receipt.

## Exact and numerical fixtures

Two ordinary Python executions produced identical complete stdout (SHA-256 `a5dd81c9422b6af86b1cdd04d24a588e8f1ba843fd0e5261d10ea26beac243d7`) with exit 0:

```text
PASS: independent actual defect-register algebra and finite counterexamples
exact_foreground_escape_covariances=39; exact_full_column_register_identities=12; exact_nonnormal_targets=2; exact_unbounded_constrained_trajectory=51; exact_unequal_time_gram=261; floating_overlapping_foreground_exact=63; global_polar_correction_bound=12; negative_start_only_perturbation=9; truly_nondiagonal_escape_grams=9
Rational complete trajectory/delay identities and dense complex polar tests only, not a proof of native asymptotic orbit estimates.
```

Exact rational finite Schaeffer segments have prescribed nonsymmetric left/right singular bases, true unequal-time trajectory Grams and outgoing covariances. Arbitrary-size perturbations that annihilate the whole tested column span leave these trajectories unchanged. The negative control that kills only the starting range fails at the second step. Separate floating-point strict contractions have genuinely overlapping escaping registers, making the polar correction necessary; these are not simulations of the semiclassical tower. `-O`, `-OO`, and `PYTHONOPTIMIZE=1` each refused with exit 1 and identical final diagnostic:

```text
RuntimeError: Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.
```

## Formal scope

`Lean (version 4.33.1, x86_64-unknown-linux-gnu, commit 819816b2e0a3bf405af45ae5c7af2491d8f5bee6, Release)`. Exit 0, four named axiom reports, no `sorryAx`; complete compiler stdout SHA-256 `5f6b53aee3bf6a2604941eeca2561c5dcf586a706ecc30bd7a58b38996455b31`:

```text
'HardMonitorDefectRegistersFinite.offDiag' depends on axioms: [propext, Quot.sound]
'HardMonitorDefectRegistersFinite.diagEntry' depends on axioms: [propext, Quot.sound]
'HardMonitorDefectRegistersFinite.escapeEntry' depends on axioms: [propext, Quot.sound]
'HardMonitorDefectRegistersFinite.nonnormalWitness' does not depend on any axioms
```

These are finite ordered Gram-cancellation, residual and elementary nonnormality kernels, not a Lean proof of the analytic native theorem.
