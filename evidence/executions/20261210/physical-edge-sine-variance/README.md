# Literal normalized imaginary edge variance

The [proof](../../../../mathematics/fixed-map/physical_edge_sine_variance.md)
uses the exact two-arm coboundary and a fixed-code complex pressure
disk. The independent Python replay is exact, with a Machin rational
enclosure for pi; it may be run under `-O`. The finite Lean module
checks Fourier coefficients, lag-one support, larger-lag exclusion
and cleared rational Cauchy constants. It does not formalize the
analytic pressure perturbation or a quantum eigenphase variance.

```sh
python -O computations/verification/replay_edge_sine_variance.py
cd formalization
lake env lean Bgs/EdgeSineVariance.lean
```
