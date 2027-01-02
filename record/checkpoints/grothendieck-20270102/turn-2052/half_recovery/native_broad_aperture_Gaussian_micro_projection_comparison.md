# Actual broad-aperture Gaussian directions agree with isotropic Gaussian in compact micro windows

Companion to07745f91 and68f691a0. This is native relative QE plus an explicit Gaussian coupling, not a spectral law assumption. It gives a physical aperture realization of isotropic **local direction weights** at fixed common origin and bounded counts, leaving spectral chiral/current value open.

Let actual positive AW aperture P have a=TrP/N, with maintained relative time-average QE at T≈logN. On the fixed microscopic spectral window Π_Θ(|θ−Θ|≤R/N), 07745f91 proves

    E_Θ ||Π_Θ P Π_Θ/a−I_(range ΠΘ)||HS²=o(1)

for each fixed R, no pair UI, from actual relative HS time average and near-gap multiplier. This compares the matrix compression in the actual eigenbasis (full multiplicities). Draw physical centered circular complex Gaussian x_P=P^1/2 ξ/√(aN) and isotropic x_0=ξ'/√N. Conditional on the fixed spectrum and Θ, their projected scaled vectors y_P=√N Πx_P, y_0=√N Πx_0 have covariances R_Θ=ΠPΠ/a and identity on the micro spectral subspace respectively. Couple these projected laws by the SAME standard complex Gaussian g on that subspace:

    y_P=R_Θ^1/2 g,   y_0=g.

For nonnegative eigenvalues r, |√r−1|²≤|r−1|. On arbitrary event Ω with rank Π≤K fixed,

    E_g ||y_P−y_0||²=||R_Θ^1/2−I||HS²≤||R_Θ−I||_1≤√K ||R_Θ−I||HS.

Average Θ on Ω and use Cauchy with actual relative QE compression: this tends to zero. The same proof bounds the mean second moments of y_P,y_0 on Ω by a constant depending K (trace R≤K+√K ||R−I||HS). Hence for any fixed family of local quadratic test matrices B_j compressed to Π with uniform op norm, the coupling gives

    E_(Θ,g) 1_Ω |y_P* B_j y_P−y_0* B_j y_0|→0

by the identity for quadratic difference and Cauchy in joint mean. Consequently every bounded Lipschitz joint test of finitely many such local physical weights has the same averaged limit for the actual aperture Gaussian as for isotropic Gaussian, on arbitrary common-origin Ω. This does not claim global random vector equality across all windows, only a pointwise conditional coupling sufficient for averaged local observables.

For polynomial test of degree q, second-moment QE alone need not control huge covariance on rare events. With the additional covariance good event ||R_Θ−I||op≤1 (its complement probability o(1) from the proved HS estimate), all conditional Gaussian moments of fixed degrees are uniformly bounded, and the same coupling plus Wick differentiation shows convergence for each fixed polynomial. Removing this extra cutoff for an unbounded statistic needs separate higher-moment/UI input. No such removal is claimed. Bounded tests can discard its complement at o(1) automatically.

For normalized height-difference resolvent matrices b_s−b_t, the entire full-spectrum tail outside fixed R/N has deterministic first mean O(1/R) for isotropic projection weights. For actual aperture Gaussian, use positivity and origin integral: E_x |x^* D_tail x|≤Tr(P |D_tail|)/(aN), and E_Θ |D_tail(U,Θ)| is scalar (uniform origin). Thus the SAME O(1/R) bound holds after the correct normalization of the quadratic local field N x* (b_s−b_t)_tail x: since TrP=aN, origin averaging gives the usual normalized kernel tail, independent of microscopic eigenstate weights. Finite family of bounded Lipschitz height-difference field tests therefore permits removal of the window in the iterated R→∞ limit on compact Ω without escaped imaginary gauge or count UI. Undifferenced Herglotz imaginary tails require their own separate control. This yields a genuine physical Gaussian comparison for compact/difference local direction weights, but the isotropic Gaussian spectral law remains that of the actual deterministic U; no Haar eigenphase replacement, coherent current cancellation, J2 or BGS universality follows.
