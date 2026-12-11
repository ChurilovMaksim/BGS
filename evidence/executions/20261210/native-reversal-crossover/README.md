# Numerical, exact, and Lean controls: native weak-kick reversal and Gauss flats

The [reversal theorem](../../../../mathematics/fixed-map/physical_native_equal_occupation_reversal_crossover.md)
computes the actual physical coefficient as an exact rational Fourier mass.
The [modular Gauss-flat theorem](../../../../mathematics/fixed-map/physical_native_weak_kick_signed_gauss_flats.md)
covers arbitrary fixed signed-affine blocks and pins in this bounded quantum-kick scaling.
Finite checks include 101 odd no-alias moduli, 6,818 exact bilinear tests,
480 independent direct integer cyclotomic sums (192 composite cases),
and four small Lean algebraic controls. They do not prove the large-clock limits.
The separate dense matrix check uses the coordinate tridiagonal generator,
not the Fourier-mass method; five prime and composite dimensions recover
0.000100000000 and the finite eigenvalue slopes converge quadratically
under centered step halving. Last reported binary64 digits may differ
across BLAS implementations; the checker uses explicit tolerances.
```sh
python computations/verification/replay_native_reversal_crossover_exact.py
python computations/verification/replay_native_weak_kick_signed_gauss.py
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python computations/verification/replay_native_reverse_crossover_matrix.py
cd formalization
lake env lean Bgs/NativeReverseCrossoverGuard.lean
```
