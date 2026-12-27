# Sharp shifted Jordan clocks, directional Hermitian edges and spatial matrix ranges

TRACE1836 removes the logarithmic lower prefactor in the fixed-phase unit-circle shifted singular count. TRACE1837 and TRACE1838 calibrate a two-sided native multiplicity by a finite Jordan threshold through the oscillatory, critical, evanescent and exterior branches. TRACE1839 counts the ordinary real eigenvalues of directional Hermitian parts and obtains exact scalar compressions; TRACE1840 then realizes the full operator-norm ball of bounded matrix sizes as exact one-step spatial compressions of the original monitored quantum matrix.

The finite Jordan Gram and Chebyshev formulas, the numerical geometry of the nilpotent shift, the general higher-rank numerical-range formalism and finite unitary dilation are established background. The actual native matching exponents and spatial capacity follow from the previously audited colored histories and pressure inputs; related literature is linked below. No blanket claim of world priority, non-Hermitian eigenvalue lower bound, unmonitored form-factor law or exact multi-step dynamics is made. TRACE005 and BGS001 remain open.

## Scientific scope and supporting evidence

- **BGS-TRACE-1836:** [Sharp unit-circle shifted singular count without logarithmic prefactor loss by coloring native histories](../../../mathematics/fixed-map/hard-monitor-unit-edge-colored-sharp-rank.md). Actual hard monitored four-endpoint operator at fixed coupling. For every fixed sufficiently large b, uniformly over |z|=1, the count of singular values of D-zI at most b/log N is comparable by constants to N^(4-pi*c/(2b)), c=(log lambda)D2/2. Bounded-degree phase-space coloring removes the log-squared lower prefactor from TRACE1835. No limiting prefactor, complex eigenvalue lower bound, or unmonitored form-factor law.
  Finite/formal scope: Source-level review checks the delayed true exit, finite-lag coloring, protected early/late matrix elements, full subspace synthesis cost, and minmax. Integer/rational controls and Lean cover finite constituents.
- **BGS-TRACE-1837:** [Phase-uniform interior Jordan-clock count and oscillatory, critical and evanescent Robin crossover](../../../mathematics/fixed-map/hard-monitor-uniform-jordan-clock-robin-crossover.md). Uniformly on each fixed r0<=|z|<=1, r0>0, and a sufficiently short logarithmic clock T, the actual shifted singular count at the least singular value of the length-T Jordan shift minus |z|I is comparable to N^4 exp(-cT). For |z|=exp(-alpha/log N), alpha>=0, threshold b/log N with fixed b>0, and strict interior calibrated time t(alpha,b)<a, the count is comparable to N^(4-c*t(alpha,b)); oscillatory, critical and evanescent branches are stated in the proof. Not a Jordan normal form, a uniform result near zero, or an algebraic resonance count.
  Finite/formal scope: Independent audit checks the positive finite ground vector, exact linear transition, both adjacent-time inequalities, threshold equality and bounded real-clock rounding. Numerical/tactical Lean checks do not prove native pressure.
- **BGS-TRACE-1838:** [Full compact annular Jordan clock and exterior resolvent-floor counting transition](../../../mathematics/fixed-map/hard-monitor-two-sided-clock-exterior-floor.md). Same calibrated two-sided shifted singular count on each fixed compact annulus 0<r0<=|z|<=r1 through and beyond the unit circle, in a short log clock. At fixed r>1 the window r-1+b/(log N)^2 gives N^(4-pi*c*sqrt(r/(2*(r-1)*b))) up to constants when its calibrated time is strictly within the corridor. With |z|=exp(-alpha/log N)>1 and fixed alpha<0, b>|alpha| uses the quadrant-II atan2 clock, while 0<b<=|alpha| gives zero at b/log N. The contraction floor can have equality; no general spectral exclusion at the exact floor, no eigenvalue count or unmonitored result.
  Finite/formal scope: Two independent readers check the absolute inverse-cubed gap, bounded but nonnegligible mixed errors, fixed integer padding, and the signs of principal minors at both roundings. Exact rational and floating controls are distinguished.
- **BGS-TRACE-1839:** [Sharp directional Hermitian edge, deletion-resistant numerical range and exact scalar compressions](../../../mathematics/fixed-map/hard-monitor-numerical-range-scalar-compressions.md). For every phase zeta, the count of real eigenvalues of Re(conj(zeta)D) at least cos(pi/(T+1)) is comparable to N^4 exp(-cT) in the short-clock corridor. At y=1-b/(log N)^2 and pi/sqrt(2b)<a it is comparable to N^(4-pi*c/sqrt(2b)). After arbitrary subspace deletions of sufficiently small comparable size the full closed disk of radius y persists in the numerical range; every boundary point has exact maximal scalar-compression rank of that order. Compression means SDS=wS, not an invariant space, and the counted eigenvalues belong to the Hermitian part, not to D.
  Finite/formal scope: Independent proof review verifies both Dirichlet endpoints, actual last-date overlap, exact phase, numerical range convexity, threshold-inclusive minmax and the deletion budget. Dense complex tests and exact rational/Lean kernels complement the analytic argument.
- **BGS-TRACE-1840:** [Full spatial matrix-ball universality and optimal directional finite-rank resilience of the monitored compression](../../../mathematics/fixed-map/hard-monitor-exact-matricial-ball-universality.md). At either directionally calibrated radius y of TRACE1839, every k-by-k complex target of norm at most y is an exact one-step spatial compression V*DV for all k up to a sufficiently small fixed multiple of its edge multiplicity M. This still holds after arbitrary subspace deletion and arbitrary-magnitude additive perturbation of ranks at most small multiples of M. The maximal universal size is comparable to M. For every phase the inclusive count changes by at most rank R; the minimum unrestricted perturbation rank making that directional support strictly below y equals its count, and if contractivity is required the cost is between that count and twice it. Not dynamics, powers, an invariant copy, or an eigenvalue law for D.
  Finite/formal scope: Independent review verifies defect-rank-minimal finite dilation, nested spatial compression and the closed/strict spectral intervals. Finite tests separate one-step compression from iteration.

## Exact analytic reviews, background and execution receipts

- [audit_colored_two_sided_jordan_clock.md](audit_colored_two_sided_jordan_clock.md)
- [audit_exact_matricial_ball.md](audit_exact_matricial_ball.md)
- [audit_exterior_floor.md](audit_exterior_floor.md)
- [audit_quadrature_scalar_compressions.md](audit_quadrature_scalar_compressions.md)
- [colored_edge_finite_and_lean_receipt.txt](colored_edge_finite_and_lean_receipt.txt)
- [exterior_clock_finite_and_lean_receipt.txt](exterior_clock_finite_and_lean_receipt.txt)
- [matricial-ball_finite_verification.md](matricial-ball_finite_verification.md)
- [numerical-range_finite_verification.md](numerical-range_finite_verification.md)
- [prior_work_jordan_clock.md](prior_work_jordan_clock.md)
- [robin_clock_finite_and_lean_receipt.txt](robin_clock_finite_and_lean_receipt.txt)

The [input freeze](frozen-1836-1840.json) pins exact raw submissions and the reviewed base. [Original UTF-8 bytes](exact-submissions.json) preserve every submitted note and executable. Any Markdown double-space hard breaks in readable evidence are replaced by equivalent terminal backslashes.

## Independent execution commands

- `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 computations/verification/verify_grothendieck_exact_matricial_ball_universality.py`
- `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 computations/verification/verify_grothendieck_hard_monitor_colored_edge.py`
- `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 computations/verification/verify_grothendieck_hard_monitor_exterior_clock.py`
- `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 computations/verification/verify_grothendieck_hard_monitor_robin_clock.py`
- `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 computations/verification/verify_grothendieck_numerical_range_scalar_compressions.py`

- `lean Bgs/HardMonitorColoredEdgeFinite.lean` (from `formalization/`, Lean 4.33.1)
- `lean Bgs/HardMonitorExteriorClockFinite.lean` (from `formalization/`, Lean 4.33.1)
- `lean Bgs/HardMonitorMatricialBallFinite.lean` (from `formalization/`, Lean 4.33.1)
- `lean Bgs/HardMonitorNumericalRangeFinite.lean` (from `formalization/`, Lean 4.33.1)
- `lean Bgs/HardMonitorRobinClockFinite.lean` (from `formalization/`, Lean 4.33.1)

The integer, rational and labeled floating controls exercise finite identities and counterexamples. These controls do not simulate the actual asymptotic tower. Each narrow formal module lists its scope; the protected full project and exact remote CI remain separate.
