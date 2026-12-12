# Replay: one-step original offset hierarchy and unrestricted mask optimum

The two mathematical notes stand on the repository's fixed-map path conventions and its compact fixed-offset theorem (TRACE-478, equation (4)). No mutable remote data or raw third-party inputs enter the computations. From this directory:

    python3 -B replay_offset_leading_rows.py
    python3 -B certify_offset_graded_singulars.py
    python3 -B replay_native_offset_kernel.py
    python3 -B replay_native_rough_mask_cusp.py
    lean NativeOffsetGrading.lean
    sha256sum -c SHA256SUMS

Python 3; NumPy and mpmath are used only for the explicitly numerical controls. The main rational certificate uses the Python standard library. The four JSON files are their respective outputs in this order: offset_leading_rows_receipt.json, graded_singulars_certificate.json, native_offset_kernel_receipt.json and rough_mask_cusp_receipt.json.

* Ordered Poisson words (13,122), then independent forward and backward integer dynamic programming. Rational Schur complements, rational positive LDL pivots, integer square brackets and Machin intervals certify both leading coefficients in **each of five grades**, positivity and explicit literal analytic errors. No rounded Gram diagonalization is used as a proof.
* All 32 exact native Fourier coefficients are independently generated from the trigonometric formula. Replays compare 180 actual dense inverse-adjoint Taylor matrices (41,700 matrix entries over N=7,9,11,15,17,25) to exact-convention finite Moyal transfer, including ordinary half-shift aliases; maximum normalized discrepancy below \(2\cdot10^{-14}\). Four larger odd moduli test the first two Moyal rows against their fixed-index Poisson limits. This is a finite numerical check of the orientation, not a practical literal singular-value simulation.
* A last replay checks the signed first jet of five physical binary phases on four grids N=257…100001 and encloses the optimized continuum cusp coefficient by rational endpoints. The tested discrete slopes are not a finite-\(N\) envelope theorem. The analytic argument optimizes over *all* rough masks.
* Lean 4.33.1/Std proves two inverse incidence relations, two strict extreme separations, the exact first Gram determinant, the native quadratic coefficient reduction and a scaled fifth-grade Cauchy inequality. The three closed arithmetic checks use no axioms; omega's four open integer lemmas print the standard axioms as recorded; no sorry. The analytic semiclassical, kernel and optimization proofs are not formalized.

There are eleven certified nonzero singular channels at the named nonzero pin. Infinite rank is proved only off a countable exceptional set of nearby real parameters, not at every parameter. This packet does not estimate an unmodified Heisenberg-time form factor or provide an eigenphase-only CUE/Sine₂ claim.
