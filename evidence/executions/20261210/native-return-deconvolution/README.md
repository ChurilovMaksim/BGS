# Native return-noise and short–long closure controls

[Gaussian deconvolution](../../../../mathematics/fixed-map/physical_single_state_gaussian_return_noise.md)
and [connected closure](../../../../mathematics/fixed-map/physical_short_long_covariance_closure.md)
concern the exact original native unitary at arbitrary starts. The replays
check the finite signed cumulants, raw native closures, and simple Bessel
characteristics. Scoped Lean arithmetic is not an asymptotic proof.

```sh
OPENBLAS_NUM_THREADS=1 python -O computations/verification/replay_native_return_deconvolution.py
cd formalization
lake env lean Bgs/NativeReturnConvolutionGuard.lean
```
