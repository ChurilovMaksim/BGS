# Arithmetic certificates for the literal coherent occupation-charge sectors

The maintained proofs TRACE-461–464 distinguish an exact nonzero certificate, a bare-model bound, and a finite signed literal interval. These are not assertions about an asymptotic physical magnitude. Below are independent integer or rational replays, with no Monte Carlo. The Lean guard proves the nonconsecutive modular step and five finite congruences, not the cyclotomic or analytic arguments.

```sh
python computations/verification/replay_prime_extreme.py
python computations/verification/replay_prime_unit_slices.py
python computations/verification/replay_prime_power_patterns.py
python computations/verification/replay_prime_aggregate.py
python computations/verification/replay_composite_crt.py
python computations/verification/replay_composite_maximal_runs.py
python computations/verification/replay_native_half_filling_intensity.py
cd formalization
lake env lean Bgs/NativePrimeExtremeGuard.lean
```
