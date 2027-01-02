# The literal half-clock sector on the entire canonical band is determined by only two pin clocks

This is a consequence of 45f85decb1aa37660399422e488d7684a57a1a2b1c0eafd71b1451ff920d7e07, using the stronger already-maintained **exact** normalization, not merely a small scalar correction. BGS-TRACE-1249, native_exact_quantum_modulus_pressure_zero_bloch_transfer.md, Theorem (1), proves P(p_h)=0 at every sufficiently large fixed odd N for the literal nonzero coupling. Thus exp(mP_N) in both formulas of that source is identically 1; the corresponding nontrivial tilted equilibrium μ_h still cannot be replaced by area. Credit the pre-existing pressure-zero theorem, not this application.

Let U_m be the signed original once-counted existence of a genuine maximal common flight at length ceil(m/2) for distinctly orbiting primitive pairs; any of the stated rooted/reroot radical choices is allowed. At the same dimension N=41^n, choose ANY even and ANY odd representative m_0,m_1 in the original band [5N/4,7N/4]. Then, simultaneously for every band clock and every M,

    U_m/m² = U_{m_{m mod 2}} / m_{m mod 2}² + O_M(N^(−M)).                        (1)

These are the actual unheated signed geometric sums with the real original phase and no mark substitution. In particular at fixed odd level the full band of this particular unmarked sector has at most two independent response values up to every inverse power. The claim does not say the two parities agree, that the two representative values vanish, or that other sectors of the full trace have this rigidity.

Indeed for each desired accuracy choose a common cutoff C_M log(3N) for all clocks. The entire signed reflected sum in (2) of 45f85dec then depends only on N and π_m=2ceil(m/2)−m=m mod 2. Radius, intrinsic signed profiles, reflection indices, and allowed r,s,d are the same within each parity. Subtract the same expression for the representative clock and increase the preliminary exponent if necessary. This argument does not treat the accuracy-dependent cutoffs as a fixed definition of the two physical numbers in (1).

Consequently for any bounded array of deterministic clock weights w_m the original N^−2 canonical statistic on this sector has the following two-clock quadrature with arbitrary inverse-power error:

    N^−2 Σ_m w_m U_m =
       Σ_{ε=0,1} [U_{m_ε}/m_ε²] · Σ_{m≡ε (mod 2)} (m/N)² w_m  + O_M(||w||∞ N^(−M)).    (2)

The weights on the right are the EXACT finite sums, including the native tent-square, so this statement does not require boundedness of the unknown profile times N. In particular every bounded signed filter having zero quadratic moment separately on the two parity grids cancels the entire isolated critical contribution to arbitrary inverse-power accuracy. Equivalently a persisting response nonquadratic on either parity cannot be produced by this precisely defined sector. For scale only, the native tent-square has ∫t²w(t)dt=6+1/60=361/60 (no replacement with that integral in (2) without separate error control). The open issue is the value of the two genuine scalar responses, plus the completely independent generic remainder. No inference of cold Sine₂ or J₂.
