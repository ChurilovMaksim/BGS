# Dressed native comb controls: finite checks

Exact integer controls cover dressed Weyl slope, phase and parity in nine dimensions. Dense endpoint and Duhamel checks use a separate enlarged finite kick. The Lean guard checks the underlying integer identities only, not the analytic short-clock or Heisenberg argument.

```sh
python computations/verification/replay_native_dressed_comb.py
cd formalization
lake env lean Bgs/NativeDressedCombGuard.lean
```
