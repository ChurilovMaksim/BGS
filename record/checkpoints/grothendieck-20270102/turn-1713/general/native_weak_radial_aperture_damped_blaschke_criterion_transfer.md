# Weak radial hard-aperture damped Blaschke criterion transfers to original common-origin process

**Native bridge candidate.** Combine actual hard orthogonal aperture of caf44741 (with strengthened relative norm as below), exact open winding source c39439a3, and the project's existing positive integer Blaschke--Schur bounded criterion. For fixed s>0 set u_N=e^{-s/r}, K_u=(Q+uP)U_N. At the SAME single uniform original Θ, the local complex eigenvalues of K_u match original unitary eigenangles shifted to radial depth s/N, with multiplicities and vague weak coupling. Therefore its whole bounded Blaschke phase autocorrelation tests at physical shifts t/N converge together with those of the original standard radius e^{-s/N} spectrum. Via the exact bounded rank reflection F_u=z^N W G_u, the induced ratio's pure phase G_u gives precisely these original weak-law tests with deterministic Fourier shift −N. This is a legitimate bounded signed target representation retaining original only common origin. It is not an evaluation of the ratio phase law or claim of UI/J₂.

## 1. Strong relative aperture Gram and actual damped eigenvalue match
For the true thin spectral-threshold aperture P of caf44741, strengthen the coarse comparison by taking coarse transition width R_ball^B for any fixed B>8 instead of R_ball^4. All coarse derivative costs remain δ^-C=(logN)^o(1); its squared L² boundary error O(δ^{B+1}) is o(a³), a=r/N≈δ². Thin spectral threshold error inverse-polylog is likewise o(a³) in squared normalized HS. Same actual classical mixing and logarithmic Egorov then give stronger relative QE

 σ²/a→0,  σ²=a^-2 ||T^-1 Σ_{j<T} U^-j P U^j−aI||²₂,
 T=c logN, T/r→0.

Thus the hard P enjoys the same stronger Gram condition as the general soft induction theorem. Choose R=R_N→∞ slowly with Rσ²/a→0 and TR/r→0. For uniform Θ take the near original eigenphase list |θ_j−Θ|≤2πR/r. The actual unnormalized HS local Gram calculation of 08984e0f applies verbatim:

 E_Θ ||a^-1 Ψ*PΨ−I||²_HS ≤ C Rσ²/a→0,

because the time-average multiplier between the listed phases is uniformly 1+o1 and each pair is included by origin on an arc of normalized length O(R/r). Here Ψ is their orthonormal eigenbasis column matrix. Write U in its eigenbasis and near/far decomposition for this Θ, with P_NN the compressed block. On a probability→1 event ||a^-1 P_NN−I||op=o1, so ||P_NN||≤Ca. PROJECTION identity gives P_NF P_FN=P_NN−P_NN², hence ||P_NF||,||P_FN||≤C sqrt a. This gain is essential; using only ||P||≤1 would make Schur correction too weak.

Let u=e^{-s/r}, fixed s>0, and test a compact complex coordinate ω corresponding to λ=e^{iΘ}(1+ω/N). Scale the physical damped characteristic equation N e^{-iΘ}(λI−K_u). In U eigenbasis put D=diag N(e^{i(θ_j−Θ)}−1). Then equation is

  ω I−D + N(1−u) P e^{-iΘ} U.

On the far block, |D_j|≥c R/a, so for ω in fixed compact its diagonal inverse has norm≤Ca/R. Since N(1−u)=s/a+O(1/(Na²)), the perturbation times that inverse is O(s/R), and the actual far block is invertible there, inverse O(a/R). On near block e^{-iΘ}U_NN differs from I by O(R/r)=o1, and relative Gram gives N(1−u)P_NN e^{-iΘ}U_NN=sI+o_P(1). The Schur complement correction through the far block has norm at most C (s/a)^2(a/R)(sqrt a)^2=C s²/R. Thus the exact analytic near Schur determinant reduces uniformly in compact ω to

  det(ω I+sI−D_NN+o_P(1))=0,

where perturbation is an analytic matrix family, not a claimed normal matrix. The far determinant has no zeros there. The diagonal D_NN list has tight count on any fixed compact since uniform-origin first intensity exact. Use finitely many disjoint fixed-small contours around clusters of the diagonal roots D_j−s, choosing a small radius perturbation or merging overlapping discs so each boundary has fixed positive distance from all roots. On a good bounded-count event inverse of diagonal matrix there is uniformly bounded (dimension irrelevant); the small op perturbation gives analytic homotopy preserving algebraic zeros on each contour and excluding all others in a smaller compact. Shrink radius afterward, then exceptional probability. This matches all actual local complex eigenvalues counting algebraic multiplicity. For original microscopic x_j=N(θ_j−Θ)/(2π) bounded, D_j=2πi x_j+o(1). Thus the complex coordinate of each matched K_u eigenvalue is

  ω_j= −s+2π i x_j+o_P(1).

No eigenangle gap assumption, individual QUE, or replacement of nonnormal eigenvalues by singular values. The same enlarged compact matching can be used simultaneously for all bounded shifts of the origin.

## 2. Bounded Poisson phase test coupling with actual standard radial spectrum
The genuine bounded analytic ratio F_u of c39439a3 is a finite Blaschke product with zeros conjugate λ_j(K_u), up to a unit constant; original standard radial Blaschke F_std has zeros e^{-s/N} conjugate eigenvalues of U. Its phase derivative in boundary angle θ corresponds to normalized Poisson field (θ=−Θ gives same physical origin convention)

 Z_u(Θ) = N^-1 Σ_j (1−|λ_j|²)/|1− λ_j e^{-iΘ}|²,
 Z_std(Θ) analogously with λ_j=e^{-s/N} eig_j U.

On the local matched complex coordinates from §1, each normalized contribution tends to c_s(x)=2s/(s²+4π²x²), the ordinary microscopic Cauchy kernel. This remains true uniformly in bounded nearby physical shifts of Θ because matched depth tends s>0 and Poisson summand continuous there. Need tail control without assuming UI of original local counts or of damped eigenstates.

For K_u contraction, exact determinant magnitude u^r=e^-s gives Σ_j(1−|λ_j|)≤−log ∏|λ_j|=s. (All eigenvalues nonzero since u>0.) For any radius ρ∈[0,1), the Poisson kernel integral over angular distance≥L/N is at most C N(1−ρ)/L: denominator bounded below by c t² on principal angles for ρ≥1/2, and the same inequality with larger C holds for ρ<1/2. Uniform origin therefore gives expectation of normalized angular-tail contribution ≤C s/L. For radial depth N(1−|λ_j|)>L, number of such eigenvalues ≤Ns/L; each Poisson kernel has Haar integral 1, so their normalized expected contribution ≤s/L. Precisely the same tail estimates hold for standard e^{-s/N} eigenvalues (sum radial deficit ≤s). Thus angular AND radial tails both negligible as L→∞, independently of microscopic clustering. This radial tail argument is needed since complex-local matching alone would not include very deep eigenvalues with angles in the window.

For a fixed finite collection of shifts and bounded integration intervals, first cut both fields to a sufficiently large angular/radial compact; use §1 matching in one enlarged compact about base Θ to handle all those shifts uniformly, on an event with bounded number of local original/matched eigenvalues (tight by original intensity). A continuous cutoff can be used; points near radial depth zero occur with probability tending zero on those compacts by local matching to depth s. Consequently integrals of the truncated Z fields along these bounded microscopic shifts differ by o_P(1). For the omitted tails, expected integral bounded by total shift length times C s/L by Fubini (each shifted Θ uniform), so their difference is negligible by Markov. This avoids inferring L¹ convergence merely from pointwise-in-probability field matching and first-intensity bounds.

The exact phase ratio over boundary shift t/N is F_u(e^{i(θ+t/N)}) overline{F_u(e^{iθ})}=exp(i∫_0^t Z_u(−θ−v/N)dv), and identical for standard F_std. Therefore every fixed integer product of these bounded phase ratios at finitely many shifted sites has expectation differing by o(1) from the exact standard original radial Blaschke test. The project's `native_positive_integer_blaschke_schur_ward_and_convex_clock_floor.md` provides the full positive integer bounded criterion for original local weak process via such tests (no second moments needed). This theorem TRANSFERS that established criterion to this genuine aperture-damped family; it does not invent a new one-radius inversion or assert test values.

## 3. Actual induced pure ratio phase and physical Fourier shift
By exact bounded rank reflection c39439a3,

 F_u(z)=unit phase · z^N W(z) G_u(z),
 G_u=overline{det(I−u V(z))}/det(I−u V(z)),  |G_u|=|W|=1,
 ||∂θ W||₂=o(N).

For any fixed t, the phase ratio W(e^{i(θ+t/N)}) overline{W(e^{iθ})} differs from1 in L² by at most |t| ||W'||₂/N=o1; same at every fixed shifted site. Thus each F_u phase increment equals e^{it} times corresponding G_u phase increment with o(1) error in expectation; fixed integer products multiply by e^{itΣ d_j} (with individual t_j if increments differ). For the single autocorrelation, Fourier probability law of F_u at frequencies m/N is the law of G_u shifted +1 asymptotically (also from c39439a3 smooth-clock commutator). The complete fixed-shift positive tests for original local weak Sine₂ can therefore be expressed by bounded phases of the actual induced determinant D_V(u) with this explicit deterministic factor and same Θ. Unlike a raw secular truncation, these operands have exactly unit modulus on the boundary, so no absolute Hardy norm explosion is hidden.

This conclusion is a true native bounded weak-law criterion transfer through radial damping and induction. It leaves the signed expectation of the induced ratio's bounded phase increment unevaluated. The exact lower/shift Ward identities and phase-contour envelopes constrain these expectations but do not determine their full joint characteristic functions. No claim of native J₂ limit, second-moment UI, or actual weak Sine₂.
