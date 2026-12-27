# Sharp all-phase orbit-packed native product quasimodes

TRACE1853 constructs almost N^k-dimensional physically localized product-basis spaces at all prescribed phases for subcritical genuine winding libraries. A separate companion matches the logarithmic upper with the prior TRACE1811 lower on individual Haar-complementary products. No uniform lower on arbitrary entangled superpositions or hard eigenvalue count follows.

## Scientific scope and supporting evidence

- **BGS-TRACE-1853:** [Sharp native all-phase logarithmic one-body and pure-product quasimode scale with almost maximal diagonal-product capacity](../../../mathematics/fixed-map/native_all_phase_logarithmic_orbit_packed_product_quasimodes.md). For fixed k, every phase, epsilon>0 and winding exponent alpha below b_tau minus one half, an at least N^(k-epsilon)-dimensional Haar-complementary space has a basis of k traceless products, whole-space temporal residual O(1/log N), and polynomially small uniform winding defect. The sharp matching lower at each phase is known on individual products, not arbitrary superpositions. True broad-aperture transfer only for k=2, with no eigenvalue count, flat or unitary factors, unrestricted two-copy lower or unmonitored law.
  Finite/formal scope: Exact rational row/column and product deficits, sharp factor-four and false phase-wrap control; finite linear-cat all-date packing and a cyclic Gaussian diagnostic. Nine bundled Lean/Std lemmas check finite quadratic and exponent identities. The analytic cap propagation and nonlinear native system are not formally verified by the finite fixtures.

## Exact analytic reviews and execution receipts

- [audit_logarithmic_orbit_packed_product_quasimodes.md](audit_logarithmic_orbit_packed_product_quasimodes.md)
- [audit_native_logarithmic_orbit_packing_checkpoint.md](audit_native_logarithmic_orbit_packing_checkpoint.md)
- [audit_product_scale_and_disjoint_physical_colors.md](audit_product_scale_and_disjoint_physical_colors.md)
- [orbit_packed_logarithmic_verification.md](orbit_packed_logarithmic_verification.md)

The [input freeze](frozen-1853.json) records exact original source SHA-256 values and the approved 1852 evidence base. Preflight receipts are not exact integrated-head CI.

## Independent execution commands

- `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 computations/verification/verify_native_logarithmic_orbit_packing.py`

- `lean Bgs/OrbitPackedProductQuasimodesFinite.lean` (from `formalization/`, Lean 4.33.1)

All finite programs fail closed under Python optimization. The finite and Lean kernels cover only their explicitly indicated parts. Neither the semiclassical native construction nor the unmonitored BGS target is formalized by these modules.
