# Natural-scale upgrade for exact identity-decoupled relative escape

The actual coherent self-smoothing theorem 0b2e233e0a3038aaba06a4415d24ccab9f5a0772dfa9499dd86addb0e25a74bd improves the positive Gaussian-envelope long classical occupation bound of b25d8838 from O(log N/N) to O(1/N) in uniform operator norm. Apply it to the absolute envelope of the exact signed relative cell mark φ_N of 9bf4db1fec04aae16200272fbffda2681db70ff0b1033cc46ad361539678ee00. Positivity gives
```
 ||E_{N,H}|| ≤ C/N,  ||Π D_H^φ Π e0|| ≤ C/N,
 ||C_χ v_{m,c}||² ≤ C( N^-1+<v_{m,c},D_H^φ v_{m,c}>+e^-cN ).
```
The second assertion follows from the exact identity ΠDΠ=ΠBΠ−ΠEΠ and B e0=0, including the adjoint off-diagonal row. This is the natural scale for the **classical** term and for the exact identity block; it does not bound the signed actual traceless defect or compute the exceptional positive coherent mode. The full actual Gaussian centered response near ξ=0 also needs a separate majorization, not contained in fixed annulus 9bf4db1f. Independent analytic PASS for exact 0b2e233e (General) and exact 9bf4db1f (Pair, General); both checked this natural-scale upgrade.

Root finite normal and -OO agree byte-for-byte, 69,208 discrete Gaussian convolution controls, 2,004 annular positivity, 4 exactly calibrated identity coordinates, and 40 synthetic compression algebra controls; max convolution error 3.753e-10, exact identity error zero, max defect error 7.125e-15. Three bounded Lean identities standard axioms as in log. Finite tests model Gaussian convolution and operator identities, not actual long-time quantum stationarity.
