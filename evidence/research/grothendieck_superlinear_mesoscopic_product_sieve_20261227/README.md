# Native superlinear winding and same-vector tight-frame separation

TRACE1854 gives a sharp all-phase logarithmic one-body and pure-product scale on a superlinear native loop library, via positive mesoscopic cells and exactly disjoint physical colors in all fixed degrees. The same vectors are strongly moved by a larger genuine near-one-design. The sharp matching lower is on individual products, not arbitrary superpositions.

## Scientific scope and supporting evidence

- **BGS-TRACE-1854:** [Sharp native all-phase pure-product scale on superlinear winding libraries and a same-vector tight-frame separation](../../../mathematics/fixed-map/native_superlinear_winding_mesoscopic_all_phase_sieve.md). For any fixed winding exponent below 1+epsilon_0 from TRACE1313, each prescribed phase has polynomially many native mixed-cell directions with whole-space temporal residual O(1/log N), polynomial winding defect, and true degree-two broad hard transfer. Every fixed balanced degree has a product-basis space of mutually disjoint traceless physical colors, with the prior logarithmic lower only on individual products. The same spaces have mean squared winding defect at least 2-o(1) for the actual larger near-one-design library. No general two-copy or entangled lower, algebraic resonances, flat unitary factors or unmonitored form factor.
  Finite/formal scope: Finite Gaussian positive-mask covariance, Gram polar and exactly disjoint traceless color blocks, correlated tensor Choi occupancy and a one-design-not-two-design counterexample. Eight bundled Lean/Std lemmas check finite disjoint matrix multiplication, energy and exponent accounting only.

## Exact analytic reviews and execution receipts

- [audit_product_scale_and_disjoint_physical_colors.md](audit_product_scale_and_disjoint_physical_colors.md)
- [audit_superlinear_sieve_and_product_sector.md](audit_superlinear_sieve_and_product_sector.md)
- [audit_superlinear_winding_mesoscopic_all_phase_sieve.md](audit_superlinear_winding_mesoscopic_all_phase_sieve.md)
- [superlinear_mesoscopic_verification.md](superlinear_mesoscopic_verification.md)

The [input freeze](frozen-1854.json) records exact original source SHA-256 values and the approved 1853 evidence base. Preflight receipts are not exact integrated-head CI.

## Independent execution commands

- `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 computations/verification/verify_native_superlinear_mesoscopic_sieve.py`

- `lean Bgs/SuperlinearMesoscopicSieveFinite.lean` (from `formalization/`, Lean 4.33.1)

All finite programs fail closed under Python optimization. The finite and Lean kernels cover only their explicitly indicated parts. Neither the semiclassical native construction nor the unmonitored BGS target is formalized by these modules.
