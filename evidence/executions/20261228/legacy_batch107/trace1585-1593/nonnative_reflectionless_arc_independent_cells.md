# Sharpness: a reflectionless hard-arc counterfamily to subquadratic circular-density selection

**Registry:** BGS-TRACE-1592.


**Status.** This is a nonnative probabilistic construction followed by deterministic selection on N=41^n. It satisfies the genuine full-circle canonical resampling residual (C), has unit limiting mean density and uniform p-th microscopic count moments for every 0<p<2, but is not weak Sine-2. Its nonvacuum density has infinite second moment. Thus the finite-second-moment/full-intensity alternative in `circular_beta2_residual_vacuum_tilt_selection.md` is critical on the ordinary L^p moment scale; no p<2 can replace 2, even if all those strict subquadratic moments are separately assumed. This is not a counterexample for the literal fixed BGS unitary. Some labels are absent on hard arcs in the construction; the Gibbs kernels tested in (C) have **no** added wall or external potential. No priority claim or source formalization claim.

## 1. Statement and cell ensemble

Fix 0<α<1/2, let E=[−α,α] in the unit torus T=[−1/2,1/2), and put s₀=sin(πα). Set

    ρ(t) = cos(πt)/sqrt(s₀²−sin²(πt))   for |t|<α,  and zero off E,
    F(t) = int_{−α}^t ρ(v)dv,             t∈E.                         (1)

The probability ρ(t)dt pushes to the ordinary arcsine law on [-1,1] under t↦sin(πt)/s₀, so (1) is normalized and F maps E increasingly onto [0,1]. It is smooth with positive derivative in the open occupied arc. Endpoint values of ρ are immaterial; it belongs to L^p(T) for 1≤p<2 but not to L², since it is comparable to the inverse square root of distance to either endpoint there.

Choose M=41^{floor(n/2)}, q=N/M. Split the circle of length N into q cells of length M centered at jM, j mod q, with local coordinate t∈T. Independently in each cell draw a circular unitary ensemble of M labels in normalized turns z∈[0,1]. Equivalently, **define** its joint density as the squared circle Vandermonde times its normalization. Put one warped point at t=F^{-1}(z) for each of the M labels. Every cell contains exactly M labels, all in jM+ME. For almost every drawing they are distinct. There is a deterministic choice at each N such that

  (i) (C) holds for every fixed rational interval and local Laplace test, in the unmodified circle geometry of circumference N;
  (ii) P_N ⇒ int_T Sine_{2,ρ(t)} dt, with vacuum on E^c;
  (iii) sup_N E_s ξ([0,1])^p<∞ for every fixed 1≤p<2;
  (iv) for all 0<|k|<q, |tr_N U^k|≤2πα |k|/q for any unitary with this spectrum.

For (iv), move each phase to its own cell center; the resulting normalized trace is q^{-1}sum_j exp(2πik j/q)=0. The phase movement is ≤2πα|k|/q. Even strong short-clock suppression on this tower can therefore coexist with the stated failure. No exact native trace or operator data are being claimed. The mixing law has E m=int_T ρ=1 and E m²=∞, and the vacuum probability is 1−2α>0.

## 2. Local limit, elementary count estimates and cell discrepancy

For the explicit unitary ensemble the orthonormal Fourier basis exp(2πikz), 0≤k<M, gives the projection kernel sum_{k=0}^{M−1} exp(2πik(z−w)) in turns: use the Vandermonde determinant formula and integrate determinant minors via orthonormality. Any Borel-set count of mean λ has variance ≤λ by integrating the two-point determinant. An external reference for the explicit finite kernel is G. Ben Arous and P. Bourgade, *Extreme gaps between eigenvalues of random matrices*, [authors' paper](https://courant.nyu.edu/~bourgade/papers/ExtremeGaps.pdf), §2; no result on extremes is used here.

At any fixed interior t, in physical local coordinates x,x' relative to jM+Mt, the warped kernel has the Jacobian factor sqrt(ρ(t+x/M)ρ(t+x'/M))/M and phase difference F(t+x/M)−F(t+x'/M). On each fixed compact this gives, up to a unitary gauge, locally uniform convergence to K_{ρ(t)}(x,x')=sin(πρ(t)(x−x'))/(π(x−x')). Use the geometric-sum formula or the Riemann sum over k/M and differentiability of F. The local diagonal is bounded at this fixed t; Fredholm expansion and Hadamard bound give convergence of local Laplace expectations. At each t in the interior of E^c all fixed local windows are eventually empty, even allowing the neighboring cell because the cell seams have fixed positive forbidden margins. Integrate the bounded expectations in t. The integrated spatial Laplace test in each cell depends only on that cell for all large M (if a finite test straddles the cell seam, both neighboring strips are empty). These cell integrals are independent bounded random variables. Their average concentrates about its expectation since q→∞. This proves (ii) in probability before deterministic selection.

Let D_j be the largest discrepancy over subintervals of cell j between its empirical counts and M times the probability ρ(t)dt. Then E[D_j/M]→0 uniformly in j. At finitely many fixed normalized interval endpoints the claim follows from variance ≤M after transformation by F; use a fixed finite grid of small ρ-mass mesh and monotonicity between grid endpoints. The random discrepancy divided by M is bounded, so convergence in probability implies the mean bound. The normalized empirical measure also converges weakly in probability to ρ(t)dt inside one cell. This uses a positive count bound, not independence within a CUE sample.

For a unit physical length and uniformly sampled center t within a cell, the expected window count is the periodic box smoothing λ(t)=M int_{t}^{t+1/M} ρ(v)dv. For M large the only case of crossing a cell seam is an empty window, so the count is of one CUE Borel set with variance ≤λ. For 1≤p<2, conditional on t only, E C^p≤(λ²+λ)^{p/2}≤C_p(λ^p+λ^{p/2}). Jensen gives int_T λ^p≤int_T ρ^p. The spatially averaged p-th moment has uniformly bounded expectation at each such p, before selection.

## 3. Reflectionless cancellation and the true conditional law within one cell

For each t in the open E the circular Hilbert transform of ρ vanishes:

    pv int_E cot(π(t−v)) ρ(v)dv=0.                                   (2)

The circular potential int_E log|2 sin π(t−v)|ρ(v)dv is constant there: pair v and −v, use sin π(t−v)sin π(t+v)=sin²(πt)−sin²(πv), and push to the arcsine law using (1). The resulting potential is log(2s₀) plus the arcsine potential at sin(πt)/s₀, constant on [-1,1]. Equivalently for t≠0 the paired cotangent reduces after the same substitution to the Cauchy principal value of a multiple of 1/(y²−x²), y=sin(πt)/s₀, against the arcsine law. Its two simple-fraction terms have zero PV in the interior. This follows directly from the arcsine Cauchy transform int_{−1}^1 (z−x)^{-1}dx/(πsqrt(1−x²))=1/sqrt(z²−1) (substitute x=cos θ and then tan(θ/2)); at interior real y its boundary real part is zero and equals the PV by smoothness near the singularity. Symmetric physical cutoffs vs smoothly changed coordinates give the same PV since their one-sided exclusion widths have ratio tending to 1. At t=0 use oddness.

For an interior compact E_δ=[−α+δ,α−δ], define for t∈E_δ, v∈E

    D(t,v)=π[F'(t)cot(π(F(t)−F(v))) − cot(π(t−v))].                (3)

This extends continuously and boundedly across t=v by Taylor (finite limit F''(t)/(2F'(t))). Away from the diagonal F(t) stays away from 0,1; endpoints of v therefore cause no singularity. Uniformly in t, int D(t,v)ρ(v)dv=0: the first PV transforms by z=F(v) to F'(t) times a complete uniform-circle cotangent integral, which vanishes; the second is (2). The possible asymmetric cutoff discrepancy tends to zero as above. Combined with §2 and a finite uniform approximation net in t, (3) yields for cell j

    η_j := sup_{t∈E_δ} |M^{-1}sum_{v in cell j} D(t,v)| →0

in probability and in mean, uniformly over j. This is why the **unweighted physical** circle resampler, not only the warped ensemble's own conditional, will agree locally.

Fix a bounded replacement interval I relative to a uniform origin and a compact local test, keeping these physical lengths fixed. For an origin at distance ≥2δ from the edges inside E, the whole replacement interval eventually lies within E_δ. Work first on the periodic single-cell circle. Conditional on the original exterior within that cell and the count n_I in the test interval, its *warped CUE* points have joint density with Jacobian F' for each point and chord factors |sin π(F(t)−F(v))|². Change variables in the joint density and disintegrate in the fixed fibre. The physical single-cell Gibbs law instead uses |sin π(t−v)|² and unfolded Lebesgue measure. Additive constants independent of trial positions can be ignored in their log-density ratio.

The log Jacobian varies by O_δ(n_I |I|/M). An interior pair contributes log|sin π(F(t)−F(v))/sin π(t−v)| to the nonsquared comparison; both first derivatives in turns are bounded by C_δ by the removable diagonal in (3) and symmetry. Over the physical fibre all interior pair contributions vary by O_δ(n_I² |I|/M). For each trial inside point the derivative in its unfolded coordinate of the **exterior** log-ratio is M^{-1} times the exterior sum of (3), up to a factor 2 from squares. Adding then removing the original n_I inside labels bounds it by C_δ(η_j+n_I/M), uniformly on trials. Thus the entire log-ratio oscillation on the fibre is at most

    C_{δ,I} [n_I η_j+(n_I+n_I²)/M].                                 (4)

Here n_I is tight in the joint draw of cell and origin; its mean averaged in all origins equals |I|. At truncation n_I≤K, (4) tends to zero in mean/probability; the tails can be discarded for bounded tests. An oscillation ≤ε of a log-ratio on a normalized fibre gives TV distance ≤min(1,e^ε−1); common Vandermonde zeros cause no issue because their ratio has the stated continuous extension. Outside the occupied arc at distance ≥2δ, n_I=0 for large M so both replacements agree. Origins in the width-O(δ) boundary layers have bounded total contribution O(δ). This verifies equality of the two single-cell resampling responses on average in the limit M→∞ then δ↓0.

## 4. Sewing distinct cells into the genuine large circle

We must handle all other cells' actual charges; independence of cells is not a Gibbs law for the full circle. Put w_L(u)=(π/L)cot(πu/L). First compare the actual exterior outside cell j to q−1 exact periodic copies of the realization in cell j. In a different cell k the difference of the two empirical measures has total zero, and every partial interval discrepancy is ≤D_j+D_k since the two deterministic reference profiles are translates. Write d(k,j)=min(|j−k|,q−|j−k|). Between a trial point in ME of cell j and the entire occupied support in cell k the circle distance is ≥c_α M d(k,j) (the empty cell margins are positive). Therefore the variation of w_N on that occupied interval is ≤C_α/(M d(k,j)²), by the derivative bound C/dist(u,NZ)². Integrating by parts against the zero-mass signed measure, the error in the summed exterior force, uniformly in such trial points, is ≤

    B_j=C_α sum_{k≠j} (D_j+D_k)/(M d(k,j)²).

Its expectation tends to zero by §2 and the summable distance weights; no independence is needed for this estimate. The log-density oscillation of this replacement is ≤C_I n_I B_j by integrating the force in each trial coordinate; truncate n_I as before.

For the ideal exactly repeated exterior, the circular product identity for roots of unity yields sum_{l=0}^{q−1}w_N(u−x+lM)=w_M(u−x) off the poles. For each original single-cell exterior label all q images are present, giving the single-cell force exactly. For each original inside label the noncentral q−1 images are still outside the large-circle replacement. On |u−x|≤|I| their summed force is w_M(u−x)−w_N(u−x), with removable continuous value and sup O_I(M^{-2}) by the cotangent Taylor expansion. This contributes O_I(n_I²/M²) in total log oscillation. The inside chord ratios between the N-circle and the M-circle likewise have log oscillation O_I(n_I²/M²) after constants are dropped, by the sinc expansion. This verifies the actual global-to-single-cell comparison for bounded tests even though exterior cells are independent, not periodic copies. At unoccupied centers with n_I=0 no comparison is needed.

For each j let R_j be the single-cell spatial average over its centers of F_φ minus its **warped CUE true conditional** replacement, using single-cell periodic local observations if required. Each is a bounded function of one cell alone, independent over j, and E R_j=0 by exact conditional disintegration; the test may include exterior points. At centers within a fixed physical distance of a seam all such windows and test supports see only empty forbidden margin, so single-cell periodic and global observations agree for all large M. Combining (4) with the sewing argument, the mean absolute difference of the full-circle empirical residual and q^{-1}sum_j R_j tends to zero, after first excluding boundary layers, then shrinking δ. The latter average tends to zero in probability by independence. This proves (i) in probability before deterministic selection. The estimates work for every fixed bounded rational I, not just intervals occupying an entire cell or centered intervals.

## 5. Deterministic simultaneous selection and separation

Choose a countable dense list of compactly supported nonnegative continuous tests on growing compact intervals and a countable list of rational replacement intervals. At any finite list of tests/residuals the desired weak-limit values and zero residuals hold simultaneously in probability, so choose a slowly increasing diagonal number and accuracy with probability of their joint satisfaction tending to 1. To retain all the strict subquadratic bounds simultaneously, take p_l↑2. For the preselection unit-window spatial moments X_{l,N}=E_s[C_1^{p_l}], choose finite constants C_l≥1 bounding their draw expectations uniformly in N by §2 (absorbing finite initial sizes). Then E sum_l 2^{-l} X_{l,N}/C_l≤1, l≥1. With probability at least 1/2 the sum is ≤2, giving simultaneous deterministic bounds X_{l,N}≤2^{l+1}C_l. Intersect this event, almost-sure simplicity, and the preceding high-probability good event; at each sufficiently large N there is a deterministic choice. Smaller levels are irrelevant. Lower powers follow by Hölder.

Laplace convergence extends by uniform approximation: E_s counts on compact supports are fixed by stationarity; after K^circ_{N,I} the expected count seen by any given compact is at most its old expected count plus the expected old count of the whole resampling interval, ≤|compact interval hull|+|I|. Thus Laplace residuals for approximating compact tests differ by a controlled sup-norm error, even on the selected deterministic arrays. The stated weak mixture shows D and (V) both fail, despite exact unit limiting intensity and all 0<p<2 bounds. In particular bounded first moments without loss do not suffice to select unit density from the true circular resampling residual.

**Checks and scope.** The short-trace bound (iv) is deterministic for every selected or unselected drawing. All parent-cell particles are drawn from a Vandermonde measure only to prove existence, and selection leaves a deterministic simple sequence. No random data from these fixtures are substituted for native eigenphases. One can independently check reflectionless cancellation (3), the exact cotangent tower identity, finite log density derivative, and borderline moment ∫ρ²=∞; these are finite guards, not replacements for the limiting proof.
