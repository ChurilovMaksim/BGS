# Long-clock complex coupling estimate: verification scope

Python normal and optimized runs produced byte-identical output. Output SHA-256: 027eca9de6eee3f773cf0c936feb85ddea300dfe8b747cb89d4bc18e7058fc8a. Replay summary:

```text
long-clock Gaussian: 33308 exact block comparisons; 23760 exact interpolation comparisons
```

Independent review checked the exact pressure and short commutator dependencies, relative Duhamel errors, normalized Schatten exponents, and the interpolation constants. An independent dense-matrix replay checked 1,632 relative Duhamel comparisons and 144 normalized Schatten products with remainders. The Lean guard certifies only explicit finite arithmetic, not pressure, analytic operator inequalities or the original BGS limit.

[Proof](../../../mathematics/fixed-map/physical_native_long_clock_gaussian_trace.md) · [Python replay](../../../computations/verification/verify_long_clock_gaussian.py) · [Lean guards](../../../formalization/Bgs/NativeLongClockGaussianGuard.lean).
