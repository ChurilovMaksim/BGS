# Integral Gauss controls for TRACE-465

Run the exact finite oracle and the scoped Lean guard:

```sh
python computations/verification/replay_native_prime_power_gaussian_slab.py
cd formalization
lake env lean Bgs/NativeGaussIntegralGuard.lean
```

The integer checks cover all odd-vs-prime-power distinctions, signed neutral parity, two-label native phases, fixed-h generating coefficients and sample cyclotomic tails; they do not prove the full algebraic or asymptotic argument. Lean separately proves the degree and finite divisibility guards and checks five Catalan thresholds.
