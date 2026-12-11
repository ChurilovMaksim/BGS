# Original Gabor shadow finite controls

Exact cyclic determinants, integer character transport and divisor-period masks are tested independently. The complex finite twisted-frame diagnostics and literal finite high-precision trace change are separate from the asymptotic proof. Lean verifies selected exact winding and arithmetic identities, not analytic Gabor shadowing.

```sh
python computations/verification/physical_native_gabor_shadow_exact.py
python computations/verification/physical_native_gabor_shadow_numeric.py
cd formalization
lake env lean Bgs/NativeGaborShadowGuard.lean
```
