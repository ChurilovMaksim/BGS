# Independent audit of paraorthogonal exact-prefix exponential band extremizer

Analytic PASS on author source 0ed6e4b4707b7fabdc12f9585b8bc925bf45c6948638e91e188fe7ac22a713fe.

* Geometric domination at R+ is uniform even at fixed J: BR+ >=B exp(lambda);
  all coefficients obey the actual TRACE113 bound, and (BR+)^J=N/log^3 N.
  The Cauchy majorant for the Taylor remainder after multiplication by exp(-P)
  is exp(2M) times exp[-lambda(L+1)/2] divided by a fixed positive number.
  Thus A is zero-free beyond the unit circle, including the asserted whole
  closed R-disk; log A-P has small *analytic* norm with the branch fixed at
  zero, not just small boundary real part. L>>J follows from the hypotheses.
* A# pads to exactly L, so the numerator z^(N-L)A# has N inner zeros including
  padding at zero. A has no common zero there. The inner phase derivative is
  N-L plus L positive Poisson kernels each <=(1+1/R)/(1-1/R). This yields
  N+O_lambda(L), N simple cyclic solutions, and uniform near-clock gaps.
  Q has constant one and leading -gamma (N odd); reciprocal unit roots, not
  the direct roots, are the eigenvalues with the stated determinant and traces.
* Zero Taylor matching gives every actual p_j for j<=J exactly. For high
  clocks 5N/4 through 7N/4, two reflected factors cannot enter, since
  L/N tends to zero. On the R circle, A# costs R^L exp(M), while the
  denominator costs exp(M). The lookup index m-(N-L) cancels the entire
  apparent R^L loss. The direct logarithm term is smaller. Multiplication by
  m, summing O(N) terms and normalization N^-2 give the printed complete
  positive energy. For other compact clock ranges separated from integers,
  every active reflected index r is <=floor(m/N) for all sufficiently large N,
  so m-rN is a positive fixed fraction of N. The source correctly does not
  extend the bound through integer harmonics. For J=o(log N), log R is
  asymptotic to log N/J, and M is negligible on the claimed exponent scale.
* For forward cyclic j<=N/2 the actual unfolded displacement is
  j+O(j L/N); the denominator sine stays bounded below by a uniform
  constant times j/N, and the numerator's sine sees only the deviation
  from integer. Summing min((L/N)^2,j^-2) gives O(L/N) complete frame
  defect. The TRACE1784 protected first trace is uniformly nonzero for
  sufficiently large odd N, supplying the nonzero polynomial lower frame
  bound. This proves no matching of the unknown native frame or dynamics.
* At fixed complex determinant and exact complex Newton prefix, remaining
  odd-N self-inversive coefficient pairs form truly free real affine
  coordinates. Simplicity and the unit circle root condition persist in
  a relative open cell by disjoint inversion-invariant neighborhoods of
  the actual unit roots and allocation of one root per neighborhood,
  not by mere continuity of moduli without using self-inversiveness.
  Nonvanishing of a finite-level polynomial at the native point forces its
  restriction to the full product of these exact affine spaces to be a
  nonzero polynomial; generic coordinates in arbitrary open subboxes over
  the enlarged countable field avoid all of these. This only preserves
  authentic inequalities/nonvanishings, never equations other than the
  explicitly constrained ones. The explicit algebraic completion and the
  stronger generic qualitative choice are correctly separated.
* Novelty correctly credits TRACE1219, including its longer pressure-prefix
  option, vanishing energy, O(log^8 N) high clock and nonclock void examples.
  The new theorem supplies exponential suppression on its own stated
  prefix range. No unconditional upper/lower estimate for the actual
  fixed BGS spectral form factor follows.

The independent rational control in this directory verifies complete Newton
traces and the one-reflection law on the whole discrete high band for 18
synthetic paraorthogonal fixtures. At twice the integer clock the missing
second reflection is explicitly nonzero in all 18 fixtures. Phase monotonicity
gives independent solutions of every circle root with the correct reciprocal
prefix. These synthetic checks do not certify the physical asymptotic input.
