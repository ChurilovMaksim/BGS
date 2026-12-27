# Subcubic monitored rank and shifted pseudospectral counts

Four scoped mathematical results and a separate Parry-word application. TRACE1832 gives a strictly subcubic upper count in a shrinking algebraic annulus. TRACE1833 obtains a subcubic fixed-threshold singular rank at a squared-logarithmic time, mirrored at the correctly shifted clock in the word transfer. TRACE1834 and TRACE1835 quantify small singular values of a shifted monitor, not its algebraic eigenvalues. The unit-circle result retains its logarithmic-squared loss in the lower count.

This extends results for the monitored physical and word maps. It does not settle the unmonitored pinned observable, TRACE005 or BGS001. Prior TRACE1813/1814 already contain the rectangular matrix-modulus inequality; TRACE1316 supplies the genuine one-copy logarithmic gap applied via TRACE1318. The new conclusions concern their application together with the repeated-escape and pressure estimates, not a new general matrix inequality.

## Scientific scope and supporting evidence

- **BGS-TRACE-1832:** [Strictly subcubic algebraic count in an inverse-log-squared annulus of the actual hard Green monitor](../../../mathematics/fixed-map/hard-monitor-strict-subcubic-inverse-log-squared.md). Actual hard four-endpoint monitor D=PQP at N=41^n, tau=10^-80, full retained space or rank-two permutation complement. The algebraic count in |z|>=1-c0/(log N)^2 is O(N^d*) with d*=4-(1/2+10^-160)D2<3-10^-161. For t>=1 the monitored trace is bounded in absolute value by C N^(3-10^-161)+N^4 exp(-c0 t/(log N)^2); the strictly subcubic regime begins by sufficiently large constant times (log N)^3. This is not a fixed-radius count, a matching lower bound, a resonance-free gap or an unmonitored pinned law. The older rectangular matrix-modulus inequality and sharp one-copy gap are inputs, not new results.
  Finite/formal scope: Independent review checks common-column escape classes, anchor and time marginal defects, and the actual one-copy gap. Numerical/finite and Lean kernels test only constituent assertions.
- **BGS-TRACE-1833:** [Strictly subcubic singular-rank approximation after a squared-logarithmic time, with a Parry-word transfer application](../../../mathematics/fixed-map/hard-monitor-time-tapered-strict-subcubic-singular-rank.md). Actual hard monitor, m*=ceil(C*(log N)^2), fixed singular threshold 1/2: at most O(N^d*) singular values above threshold, d*=4-(1/2+10^-160)D2<3-10^-161. A rank R=O(N^d*) cutoff gives sigma_R(D^t)<=2^(-floor(t/m*)/2), hence arbitrary fixed inverse-power nuclear accuracy after C_A(log N)^3. The Parry companion transfers a one-time bound to a fixed selected logarithmic memory with the additional 2b_N burn, then takes exterior powers and pays its actual polynomial Hilbert dimension. No lower algebraic count, norm gap or unmonitored trace cancellation.
  Finite/formal scope: Independent review of tent taper, genuine purifications, pre-existing rectangular modulus estimate, one-copy gap and exterior powers. The companion retains its own conditional expectation contraction and shifted-clock hypothesis.
  Fully typeset companion: [parry-word-time-tapered-strict-subcubic-corollary.md](../../../mathematics/fixed-map/parry-word-time-tapered-strict-subcubic-corollary.md). Fixed chosen logarithmic-memory Parry word transfer; the upper singular comparison uses a one-time +2b_N burn. The optional lower pressure count uses the other comparison direction at the unshifted clock. No separate claim ID and no matching eigenvalue law.
- **BGS-TRACE-1834:** [Two-sided polynomial-resolution pseudospectral count at fixed interior radius for the literal hard monitor](../../../mathematics/fixed-map/hard-monitor-interior-polynomial-pseudospectral-count.md). For each fixed 0<r<1 there exists s*(r)>0, and for fixed 0<s<s*(r) the number of singular values of D-zI <=N^-s is comparable to N^(4-s c/|log r|), c=(log lambda)D2/2, uniformly over phases |z|=r on the genuine fixed-coupling tower. Uses a fixed aperture, two-sided short-clock survivor bounds, separated actual packets and a positive covariance rank extraction. No exact prefactor, r=0 or r=1 endpoint, N-dependent radius, algebraic resonance count or unmonitored result.
  Finite/formal scope: The finite control checks shifted identities and count constants; a separate dense-complex nonnormal stress test and independent source audit check proof mechanisms. No numerical simulation of native collision pressure.
- **BGS-TRACE-1835:** [Unit-circle logarithmic-resolution pseudospectral exponent for the actual hard monitor](../../../mathematics/fixed-map/hard-monitor-unit-edge-logarithmic-resolution.md). For every fixed b>b0 and all phases |z|=1 the count of singular values of D-zI <= b/log N has upper bound C_b N^(4-pi c/(2b)) and lower bound c_b N^(4-pi c/(2b))/(log N)^2, with c=(log lambda)D2/2. This is a matching logarithmic exponent, NOT constant-factor matching or removal of the logarithmic lower loss. The defect observation map, mixed Dirichlet-Neumann constant and actual short-time separation are required. No claim for all b, a specified resonant eigenvalue, all radii uniformly, unmonitored cancellation, or effective b0.
  Finite/formal scope: Independent analytic and numerical controls check endpoint orientation, mixed-boundary clock constants, trace/rank extraction and nonorthogonal delayed tails; Lean checks finite identities rather than the analytical tower result.

## Exact analytic reviews and execution receipts

- [audit_strict_subcubic_inverse_log_squared.md](audit_strict_subcubic_inverse_log_squared.md)
- [audit_time_tapered_strict_subcubic_singular_rank.md](audit_time_tapered_strict_subcubic_singular_rank.md)
- [audit_unit_edge_log_resolution.md](audit_unit_edge_log_resolution.md)
- [independent-four-claim-logic-review.md](independent-four-claim-logic-review.md)
- [independent-shift-controls.txt](independent-shift-controls.txt)
- [independent_interior_and_unit_edge_audit.md](independent_interior_and_unit_edge_audit.md)
- [interior_polynomial_finite_and_lean_receipt.txt](interior_polynomial_finite_and_lean_receipt.txt)
- [parry_word_finite_verification.md](parry_word_finite_verification.md)
- [strict_subcubic_finite_verification.md](strict_subcubic_finite_verification.md)
- [time_tapered_finite_verification.md](time_tapered_finite_verification.md)
- [unit_edge_finite_and_lean_receipt.txt](unit_edge_finite_and_lean_receipt.txt)

The [input freeze](frozen-1832-1835.json) pins exact raw submissions and the reviewed base. [Original UTF-8 bytes](exact-submissions.json) preserve every submitted note and executable, including original line endings and Markdown hard breaks. Human-readable receipt copies replace Markdown double-space hard breaks with equivalent terminal backslashes.

## Independent execution commands

- `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 computations/verification/verify_grothendieck_hard_monitor_interior_polynomial.py`
- `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 computations/verification/verify_grothendieck_hard_monitor_unit_edge.py`
- `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 computations/verification/verify_grothendieck_independent_shifted_pseudospectral_controls.py`
- `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 computations/verification/verify_grothendieck_parry_word_tapered.py`
- `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 computations/verification/verify_grothendieck_strict_subcubic_inverse_log_squared.py`
- `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 computations/verification/verify_grothendieck_time_tapered_singular_rank.py`

- `lean Bgs/HardMonitorInteriorResolutionFinite.lean` (from `formalization/`, Lean 4.33.1)
- `lean Bgs/HardMonitorUnitEdgeFinite.lean` (from `formalization/`, Lean 4.33.1)
- `lean Bgs/ParryWordTaperedFinite.lean` (from `formalization/`, Lean 4.33.1)
- `lean Bgs/StrictSubcubicInverseLogSquaredFinite.lean` (from `formalization/`, Lean 4.33.1)
- `lean Bgs/TimeTaperedSingularRankFinite.lean` (from `formalization/`, Lean 4.33.1)

The finite and floating controls check stated identities, thresholds, clock rounding and explicit finite counterexamples. They do not sample the actual large tower or formalize the full analytic developments. Automated exact-head repository checks and the protected-branch process are separate.
