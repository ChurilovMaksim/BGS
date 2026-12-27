# Pell separation and monitored pressure, radial bulk, stopped rank and entropy

Five scoped results from exact source reviews. TRACE1822 preserves the prior independent checkpoint. TRACE1823–1826 concern the literal hard monitored map in the fixed-coupling tower, not the unmonitored pinned trace. The analytic source, independent reader's review, finite counterexample/identity fixture, and partial formalization serve different purposes. TRACE005 and BGS001 remain OPEN.

## Scientific scope and supporting evidence

- **BGS-TRACE-1822:** [Actual effective operator-Schmidt delocalization with sharp exponential assigned Pell-cycle spacing](../../../mathematics/fixed-map/native-shadowed-schmidt-Pell-separation-refinement.md). Literal physical tau=10^-80, N=41^n, actual traceless one-copy Q and fixed anchors. Uniform explicit dimension K subspace leakage η+N^{-κ/2}≥c K^{-3} λ^{-K/2}/logN, absorbing inverse power when K≤κlogN/(2logλ). Arbitrary finite spectator effective cutoff K=ceil(4/||sqrtρ||_op²) yields K^{3/2}D+N^{-κ/2}≥same lower bound; true finite rank K₀ gives D≥c K₀^{-9/2} λ^{-K₀/2}/logN in its range, substantial traceless factor by normalized projection. Refines TRACE1814 quadratic compression and uniform periodic shadowing: assigned same-cycle p/different p,q with p+q≤K Pell integer determinant×anisotropic norm gives gap cλ^{-K/2}, exact block polar; nonzero informative visit + true modulus norm drift yields δ≥c/(logN+K) without phase denominator or √K loss. Inverse-power D gives max Schmidt weight O(1/logN), o(log^-1) forces vanishing for substantial traceless weight. No exclusion of diffuse high-rank native modes or general higher-copy gap/pin.
  Finite/formal scope: Two pinned analytic receipts, an exact finite fixture and a narrow Lean module; no gap law for diffuse high-rank modes.
- **BGS-TRACE-1823:** [Capped expansion clocks and a super-half-Ehrenfest pressure law for near-unit singular ranks of the actual hard monitor](../../../mathematics/fixed-map/hard-monitor-capped-pressure-rank.md). Actual N=41^n, tau=10^-80, complementary hard two-copy monitor; for each fixed 0<alpha<1/D2 and gamma>0, 0<=h<=alpha log_lambda N, N^-gamma<=epsilon<=1/[8(1+2h)], the count with squared singular value >=1-epsilon is of order N^4 lambda^(-h D2). Since D2<2 this covers some strictly super-half-Ehrenfest centered clocks, without an effective width or the endpoint. Exterior powers give only an upper algebraic count O_eta(N^(3+eta)) at radius exp(-c/log^2 N) and a long-time low-rank nuclear tail, not a fixed-radius matching count, a spectral gap or unmonitored pinned law.
  Finite/formal scope: Analytic common-column first exit, capped/stopped graph pressure and exterior powers; independent finite rotation, frame and stopping fixtures; scoped Lean arithmetic.
- **BGS-TRACE-1824:** [Algebraic radial bulk collapse, fixed-time Bernoulli singular law and nonnormality of the literal hard Green monitor](../../../mathematics/fixed-map/hard-monitor-radial-bulk.md). Literal zero-padded hard four-endpoint monitor D=PQP on dimension N^4, with fixed coupling. For each fixed T>=1 the empirical law of the singular values of D^T tends to a Bernoulli law with survivor mass p_T; on the retained space normalize the nonzero atom by area(G). Normalized Hilbert-Schmidt nonnormality has positive liminf. For fixed r>0 the algebraic count outside radius r has a power saving; for each fixed s>0 the count outside radius N^-s is only o(N^4), with no asserted rate. Removing the two exact permutation invariants changes counts by at most two. Not a fixed-time statement for growing T or an unmonitored BGS result.
  Finite/formal scope: Independent shrinking-collar, covariance/rank and nonnormality audit; finite frame and compression fixtures, plus partial finite Lean.
- **BGS-TRACE-1825:** [Simultaneous all-order rank approximation and a stopped fractal Weyl upper bound for the actual hard monitor](../../../mathematics/fixed-map/hard-monitor-smooth-stopped-fractal-weyl.md). For every fixed epsilon>0 a logarithmic block of the actual hard monitor has one accuracy-independent approximant of rank q=O_epsilon(N^(3+epsilon)), with operator error O_A(N^-A) for all fixed A>0. For each fixed 0<r<1 there are at most 2q algebraic eigenvalues outside radius r at large tower levels. For t>=cN a rank <2q truncated SVD has nuclear remainder O_C(exp(-Ct)) for every fixed C>0. Upper counts only, not a matching algebraic lower bound, largest gap, same bound for inverse-polynomial radii or unmonitored signed trace.
  Finite/formal scope: Independent stopped-microlocal proof and separate smooth-bridge audit. Shared finite bridge/cutoff and Lean kernels with TRACE1826 do not formalize analytical propagation.
- **BGS-TRACE-1826:** [Complete positive polynomial singular plateau and Renyi pressure slope for the hard monitored map](../../../mathematics/fixed-map/hard-monitor-polynomial-singular-plateau-entropy.md). Actual complementary hard monitor A, fixed alpha<1/D2, L,gamma>0 and 0<=h<=alpha log_lambda N. Uniformly for N^-L<=s<=sqrt(1-N^-gamma), the singular count of A^(2h) is of order R_h=N^4 lambda^(-h D2). For C_h=(A^(2h))*A^(2h), positive fixed Schatten moments are of order R_h. The normalized covariance has Renyi entropy log R_h+O_q(1) for every fixed 0<q<=infinity, including von Neumann at q=1; the entropy slope recovers D2 when h tends to infinity. Not order-zero entropy, exact rank, an algebraic-eigenvalue lower bound, endpoint alpha=1/D2 or unmonitored universality.
  Finite/formal scope: Independent finite bridge, stopping, thickening and moment controls; analytic endpoint and Schatten split checked separately, Lean kernels narrow.

## Exact analytic reviews and execution receipts

- [audit-native-shadowed-schmidt-Pell-separation-arithmetic.md](audit-native-shadowed-schmidt-Pell-separation-arithmetic.md)
- [audit-native-shadowed-schmidt-Pell-separation-neumann.md](audit-native-shadowed-schmidt-Pell-separation-neumann.md)
- [capped-finite-verification.md](capped-finite-verification.md)
- [independent-capped-plateau-spectral-review.md](independent-capped-plateau-spectral-review.md)
- [independent-capped-pressure-audit.md](independent-capped-pressure-audit.md)
- [independent-four-source-review.md](independent-four-source-review.md)
- [independent-smooth-stopped-audit.md](independent-smooth-stopped-audit.md)
- [plateau-finite-verification.md](plateau-finite-verification.md)
- [radial-finite-and-lean-receipt.txt](radial-finite-and-lean-receipt.txt)

The [input freeze](frozen-1822-1826.json) lists SHA-256 for each original source and review. For TRACE1822 see its [unmodified predecessor fragment](native-schmidt-Pell-1822-frozen-fragment.json). The source notes retain their submitted wording, including their original candidate labels. The active registry states the outcome of the reviewed scoped admission.

## Independent execution commands

- `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 computations/verification/verify_grothendieck_capped_pressure_rank.py`
- `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 computations/verification/verify_grothendieck_hard_monitor_radial_bulk.py`
- `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 computations/verification/verify_grothendieck_polynomial_singular_plateau.py`
- `OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python3 computations/verification/verify_neumann_native_shadowed_schmidt_pell_separation.py`

- `lean Bgs/CappedPressureRankFinite.lean` (from `formalization/`, Lean 4.33.1)
- `lean Bgs/HardMonitorRadialBulkFinite.lean` (from `formalization/`, Lean 4.33.1)
- `lean Bgs/NativeShadowedSchmidtPellFinite.lean` (from `formalization/`, Lean 4.33.1)
- `lean Bgs/PolynomialSingularPlateauFinite.lean` (from `formalization/`, Lean 4.33.1)

The smooth-stopped and plateau/entropy claims share a finite bridge/cutoff control. No full formalization of semiclassical propagation, graph pressure, Bernoulli limiting law or analytic entropy is claimed.

Two submitted execution receipts use Markdown two-space hard breaks. Their readable copies use equivalent terminal backslashes; [exact original UTF-8 bytes and SHA-256](submitted-markdown-hardbreak-receipts.json) are preserved separately. Scientific proof bytes are not affected.
