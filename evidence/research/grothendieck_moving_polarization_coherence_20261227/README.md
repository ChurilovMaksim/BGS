# Native pair coherence, moving collision bases and all-phase product capacity

Four scoped results from independent exact-source reviews. TRACE1849 gives a genuine unitary-moment negative control and a separate native primitive polarization gap. TRACE1850 controls intersecting physical dephasing pairs. TRACE1851 and TRACE1852 construct actual moving collision and all-phase product quasimodes, with different exact marginal properties. These are geometric, singular or comparison results, not native algebraic resonances, quantitative all-phase rates or an unmonitored form factor. TRACE-005 and BGS-001 remain OPEN.

## Scientific scope and supporting evidence

- **BGS-TRACE-1849:** [Genuine unitary-moment top-mode obstruction and fixed primitive-polarization native holonomy gap](../../../mathematics/fixed-map/monomial_obstruction_native_polarization_gap.md). A genuine monomial/Haar ensemble has an exact one-copy Haar moment, a rank-three two-copy moment with a unique, highly delocalized, slow complementary mode and no Heisenberg decay. It is not the native map. The actual two winding tests exclude every integral primitive polarization template of size at most N^beta, beta<1, with no arbitrary-basis, full-spectrum, or unmonitored implication. Historical TRACE1290 already noted the equal-index obstruction in isolation.
  Finite/formal scope: Finite orbit classification, Haar/Schmidt/one-leg formulas, Fourier selection and an oversized-direction modular alias. Lean checks finite Gram, no-alias and symplectic parity kernels only.
- **BGS-TRACE-1850:** [Quantitative native coherence obstruction for two intersecting pair translations and partial matching of dephasing-soft edges](../../../mathematics/fixed-map/native_overlapping_pair_twirl_coherence_witness.md). For any four-leg density and any two nontrivial finite physical displacement subgroups, the sum of two true fixed-winding deficits, one-leg loss and the two overlapping pair-twirl trace losses is at least (tau/3000)^2/24 eventually. Soft edges form a matching; all finite stabilizer collision templates, even noncyclic, and incoherent sectors are excluded from jointly vanishing tests. Actual TRACE1812 complementary qualitative modes obstruct a dephasing bridge; no fixed-rate gap follows.
  Finite/formal scope: Finite subgroup character coverage, exact four-corner signs, noncyclic sector ranks, and trace-distance constants. Formal kernel checks selection, scalar energies and matching, not native asymptotics.
- **BGS-TRACE-1851:** [Actual moving monomial bases, all-fixed-degree Haar-subtracted collision quasimodes and a large column subspace](../../../mathematics/fixed-map/native_moving_monomial_collision_quasimodes.md). A single moving one-body basis gives genuine tracial monomial dynamics and diagonal sampling for every fixed continuous observable. Its Haar-subtracted collision template is a qualitative quasimode and in degree two nearly lies in the true broad range; fixed-degree Haar weight N/binom(N+k-1,k). The column-phase family gives nearly linear multiplicity with no explicit decay clock. No four-distinct or same-sign Haar law for the collision template and no monitored eigenvalue asserted.
  Finite/formal scope: Source pre-routing level isometries, occupation Gram and Haar subtraction, terminal weights, nilpotent negative control, and finite trace-zero/rank kernels.
- **BGS-TRACE-1852:** [All-phase commuting product quasimodes with exact flat complete same-sign marginals and almost quadratic hard-complementary capacity](../../../mathematics/fixed-map/native_all_phase_commuting_product_quasimodes.md). At divisible Rokhlin height h tending to infinity arbitrarily slowly, every sampled phase has exactly N^k/h-N^(k-1) orthogonal actual unitary products with exact universal Haar orthogonality and exact flat complete same-sign marginals. They approximate any moving phase and have direct-pair independent area Husimi law. In degree two a positive spectral cutoff transfers almost N^2/b(N) true hard-complementary directions for every prescribed b(N) tending to infinity. Only o(1) defects; projected arbitrary superpositions need not stay products or flat, and no algebraic eigenvalues follow.
  Finite/formal scope: Finite charge counts, all permutation rotations, a tilted rational clock, exact partial traces, and a negative example for converting basis errors to a full-span norm. Lean verifies phase elimination and spectral Markov, not a rate.

## Exact analytic reviews and execution receipts

- [all_phase_commuting_products_verification.md](all_phase_commuting_products_verification.md)
- [audit_four_native_coherence_candidates.md](audit_four_native_coherence_candidates.md)
- [audit_pressure_1849_1852.md](audit_pressure_1849_1852.md)
- [monomial_native_finite_verification.md](monomial_native_finite_verification.md)
- [moving_monomial_collision_verification.md](moving_monomial_collision_verification.md)
- [overlapping_pair_twirl_verification.md](overlapping_pair_twirl_verification.md)
- [prior_credit_and_elementary_monomial_facts.md](prior_credit_and_elementary_monomial_facts.md)

The [input freeze](frozen-1849-1852.json) records exact original source SHA-256 values and the approved 1848 evidence base. Preflight receipts are not exact integrated-head CI.

## Independent execution commands

- `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 computations/verification/verify_monomial_native_polarization.py`
- `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 computations/verification/verify_native_all_phase_commuting_products.py`
- `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 computations/verification/verify_native_moving_monomial_collision.py`
- `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 computations/verification/verify_native_overlapping_pair_twirl.py`

- `lean Bgs/AllPhaseCommutingProductsFinite.lean` (from `formalization/`, Lean 4.33.1)
- `lean Bgs/MonomialNativePolarizationFinite.lean` (from `formalization/`, Lean 4.33.1)
- `lean Bgs/MovingMonomialCollisionFinite.lean` (from `formalization/`, Lean 4.33.1)
- `lean Bgs/OverlappingPairTwirlFinite.lean` (from `formalization/`, Lean 4.33.1)

All finite programs fail closed under Python optimization. The finite and Lean kernels cover only their explicitly indicated parts. Neither the semiclassical native construction nor the unmonitored BGS target is formalized by these modules.

**Priority.** TRACE1290 already identified the equal-index monomial obstruction. TRACE1813/1814 previously used the rectangular Hilbert–Schmidt modulus bound and give bounded-Schmidt and inverse-power obstructions; nothing here credits those facts anew. The moving products above have no asserted inverse-power temporal defects.
