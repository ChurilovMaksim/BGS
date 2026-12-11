# Native clocks one and two: finite checks

The replay receipts cover exact action jets, Fourier-frequency exclusion constants, bounded short-clock comparison and exact/higher-precision mixed cycle types. They do not prove any limit where spectral clocks grow with the dimension. The Lean guards check selected finite arithmetic.

```sh
python computations/verification/replay_native_two_clock_exact_action_filtration.py
python computations/verification/replay_native_two_clock_action_modular_jets.py
python computations/verification/replay_native_second_clock_literal_quantitative_law.py
python computations/verification/replay_native_protected_mixed_trace_coherence.py
cd formalization
lake env lean Bgs/NativeSecondClockFiltrationGuard.lean
lake env lean Bgs/NativeProtectedMixedTraceGuard.lean
```
