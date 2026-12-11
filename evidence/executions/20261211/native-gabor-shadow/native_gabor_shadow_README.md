# Near-quantum-resolution Gabor shadow replay

* Native analytic scope: odd N, fixed positive 10^-80, m comparable with N.
  The phase-space grid frame is tight and consists of actual positive
  rank-one sections. Tail time profiles are controlled AFTER coherent
  summation inside each; by contrast the variation A_p uses absolute values
  BEFORE any phase cancellation inside the retained shadow of p. Exponential
  statements on repeats require choosing a fixed coarse stride; the full
  trace and the operator do not change. The earlier completed-winding
  estimate and completed double-repeat theorem are separate cited results.
* The Python exact replay checks 320 cyclic sparse-block determinants
  against independent Bareiss elimination, 236 compatible character
  transport paths, 260 subgroup injections for divisor periods up to 60
  and finite character supports of subgroup selectors. It also checks
  det(I+LLᵀ)=40, (2/c_L)^4=160 and the strict repetition entropy margin.
  No fitted constant or simulated asymptotic enters the proof.
* Numerical replay constructs tight rank-one frames in the actual comb
  coordinates, and exhausts all good/bad time profiles at three finite
  clocks. It also integrates the COMPLEX bare metaplectic-Gaussian kernel
  on independently twisted comb fibres, including the honest R_n cocycle,
  correct raw scalar and a character invariant only after two steps.
  The observed residual is 1.39e-14 against the literal native metaplectic
  phase, 1.07e-14/1.51e-14 for the two transported Gram projections and
  4.30e-13 on the two-clock nontrivial return. Truncated Gaussian sums
  and double precision are diagnostics, not interval certificates.
  Separately 110-digit direct exponentiation at N=9,m=3 gives
  |<g0,(U^3−M^3)g0>| = 2.7408104265244224078762133320155e-80.
* Standalone Lean 4.33.1 proves the exact integer matrix geometric-sum
  identity at arbitrary power (for the period-divisor winding map),
  plus the native Gram determinant and hyperbolic/entropy comparison.
  The two concrete guards use no axioms; the general identity reports
  standard propext, Classical.choice and Quot.sound. No sorry or
  extra axioms are declared. Analytic packet transport, contour estimates,
  cubature, Green shadowing and the main asymptotic proof are not formalized.

For the numeric replay use NumPy and mpmath with one BLAS thread. The exact
Python uses the standard library only. Nothing here claims a primitive
signed interference estimate, a fixed-map ramp, or Sine2.
