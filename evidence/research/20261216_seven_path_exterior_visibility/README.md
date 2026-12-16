# Seven-divisible exterior and coordinate visibility

**Claim:** `BGS-FM-038`. **Date:** 16 December 2026. **Base:** `75be5ffbd98ff6ed217dca5caf1e485d623ce693`.

The [maintained analytic proof](../../../mathematics/fixed-map/physical_native_seven_path_exterior_visibility.md) establishes a separated, linear-size positive outer-chain spectral edge. Its exterior flags yield nonzero powered physical minors and coordinate Krylov rank proportional to dimension in the stated odd seven-divisible family, and give the site-diagonal lower-rank bound. The original quantization and fixed coupling are unchanged. The October one-component one-step result and the October seven-free results are prior. The earlier rank-one negative edge and the established algebraic-time transfer are also credited in the proof.

Independent internal mathematical review checked the physical path centers and row-sum limit, the strict reflected maximum comparison, the separated test-vector lower bound, uniqueness of the mixed 5-adic corner valuations and both Gaussian orientations, the leading exterior-power coefficients, the signed-clock Vandermonde argument and the oblique-projection diagonal rank transfer. This is not external peer review or a formalization.

Exact finite regression:
```sh
python computations/verification/verify_bgs_seven_path_exterior_visibility.py
python -OO computations/verification/verify_bgs_seven_path_exterior_visibility.py
```

Both commands give the same output: 2,800 path and cut checks, 1,152 Fourier-unit corner checks, 3 deliberately singular mixed corners, 150 signed-clock rearrangement checks and 9 rational edge guards. The tested dimensions are 7, 49, 343 and 2401 and the Fourier corners have orders at most 5. The script does not compute minors or spectra at the literal coupling, estimate conditioning, or certify an asymptotic by numerical tests.

**Exclusions:** no lower bound for a physical minor, eigenphase spacing or conditioning; no full spectral simplicity in the seven-divisible family; no conclusion for the signed canonical band or the BGS limit.
