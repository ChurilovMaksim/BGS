# The single-return free-propagation criterion in arbitrary symplectic dimension

Fix an integer \(d\ge1\). Let \(N\to\infty\) through odd integers, Hilbert dimension \(D=N^d\), with ordinary tensor-product Weyls \(W_\ell\), \(\ell\in(\mathbb Z/N)^{2d}\), normalized trace \(\tau_D\), and the actual product Gaussian comb \(g_N^{\otimes d}\). In its tight frame \(g_x=W_xg\), \(E_x=|g_x\rangle\langle g_x|/D\), the real trace-free smooth Gaussian field is \(H=\sum_x z_x E_x\) with covariance \(\mathbb E z_xz_y=|\langle g_x,g_y\rangle|^2-D^{-1}\), exactly the physical d=1 construction in 0dbb27fc. The centered covariance is positive because the squared-overlap Fourier eigenvalues are nonnegative and only its constant mode is removed. Let
\[
  \Phi_N(\ell)=\sum_{a\in\mathbb Z^{2d}}e^{-\pi|\ell+Na|^2/(2N)},\qquad
  S_N(A,B)=D^{-1}\sum_{\ell,k}\Phi_N(\ell)\Phi_N(k)
                      |\tau_D(W_k^* A W_\ell B^*)|^2.
\]
Write \(S_N(V)=S_N(V,V)\). Here \(D\), not \(N\), is the phase-space aperture's rank scale; the Planck lattice spacing is still \(N^{-1/2}\) in each of \(2d\) dimensions.

**Theorem A (dimension-free structural criterion at each fixed d).** For every deterministic sequence \(U_N\in U(D)\), the following are equivalent, with all convergence in mean absolute error over **every** deterministically translated integer calendar of length tending to infinity:
* the single positive return \(S_N(U_N^m)\) tends to zero;
* the independent frozen replica probe \(\mathbb E\tau_D(H U^m H' U^{-m} H U^m H' U^{-m})\) tends to zero; alternatively both genuine same-field probes \(\tau_D(H U^m H U^{-m})\) and \(\tau_D(H H_m H H_m)\), \(H_m=U^mHU^{-m}\), tend to zero in probability;
* the actual joint trace star law of \((H,U^m)\) is the freely independent pair \((h_d,v)\), with \(v\) Haar unitary and \(h_d\) the one-date law below. Every fixed family \(U^{r_i m+a_{i,N}}HU^{-r_i m-a_{i,N}}\) with pairwise distinct fixed integer slopes and arbitrary deterministic offsets is jointly free with this law.

The probability modes of 28a12f7a hold with \(D\) in place of Hilbert dimension there: in probability; almost surely for any dimension sequence with \(\sum D^{-c}<\infty\) for some \(0<c<1/2\), including prime-power towers; uniform on polynomial horizons in \(D\) for adaptive choice of sufficiently long intervals. The unitary is never resampled or randomized. The positive-return criterion is also equivalent to no atom at zero in every weak sublimit of the positive aperture return spectral measures, and is invariant under normalized HS \(o(1)\) perturbations of \(U_N\) up to scalar, by the proof of d326133e with \(D\) throughout.

**Theorem B (classical tangent obstruction and nonlinear multi-twists).** For a fixed symplectic volume-preserving \(C^1\) map \(g\) of \(\mathbb T^{2d}\), assume the explicit fixed-iterate quantization interface
\[
 (T_d)\qquad S_N(U_N^k)\longrightarrow\int_{\mathbb T^{2d}}
                2^d/\sqrt{\det(I+Dg^k(x)^\top Dg^k(x))}\,dx
                \quad\text{for each fixed integer k}.
\]
This is not asserted for arbitrary quantizations. Theorem A then holds iff there is no invariant positive-volume base subset carrying a finite measurable positive-definite metric \(G_x\) with \(Dg(x)^\top G_{gx}Dg(x)=G_x\). Canonical quantizations of every fixed symplectic integral matrix in dimension \(2d\) satisfy \((T_d)\) exactly in the fixed-iterate limit; hence full free propagation there is equivalent to infinite order. For **every** fixed real periodic \(C^2\) potential \(V:\mathbb T^d\to\mathbb R\), the actual deterministic diagonal twist
\[
    U_N e_j=e^{2\pi i N V(j/N)}e_j,\qquad j\in(\mathbb Z/N)^d,
\]
satisfies \((T_d)\), with coefficient
\[
   s_k=\int_{\mathbb T^d}\det\big(I+k^2[D^2V(x)]^2/4\big)^{-1/2}\,dx .
\]
Its limiting return spectral atom at zero is exactly \(|\{x:D^2V(x)=0\}|\), where the entire Hessian matrix must vanish, not merely its determinant. Thus complete affine free propagation holds iff this set has measure zero, with no positive Lyapunov exponent. Every even such potential gives equal true eigenphases at j and −j and only one unpaired index, so whenever this free criterion holds its microscopic unheated common-origin point-process limits still cannot be Sine. This is not a classification of quantum chaos or of BGS for general maps.

## 1. True field covariance, moments, atomlessness without a pure-state variance premise

For product coherents, overlap factors multiply. The finite Weyl covariance diagonalization of 0dbb27fc applies independently in each coordinate and subtracts the **single** overall identity mode:
\[
  \mathcal T(Z)=\mathbb E H Z H=D^{-1}\sum_\ell q_\ell W_\ell ZW_\ell^*,\quad
  q_\ell=|\langle g,W_\ell g\rangle|^4\ (\ell\ne0),\ q_0=0 .
\]
This follows equivalently by inserting the finite Weyl expansion of \(E_x\) into the spatial covariance and using character orthogonality. Ordinary centered representatives of the fixed-dimensional product estimates give
\[
 q_\ell=\sum_a e^{-2\pi|\ell+Na|^2/N}-\mathbf1_{\ell=0}+O(e^{-c_dN}),\qquad
 b_k=\mathcal T(W_k)/W_k=2^{-d}\Phi_N(k)-D^{-1}+O(e^{-c_d'N}).
\]
The quotient notation means scalar multiplier. The second identity is the symplectic Poisson transform of the first, with fixed dimension absorbing polynomial errors into the exponent. Globally q≤C_dΦ and q≥c_{d,R}Φ on each fixed nonzero Planck square |ℓ|_*≤R√N. Weighted sums D^{-1}Σ q, D^{-1}ΣΦ are uniformly bounded, and uniform Gaussian tails follow by the 2d-dimensional Riemann sum. The exact centered field law is Weyl conjugation invariant; mean polynomial matrices are scalar.

The actual one-site law h_d has even moments
\[
 m_{2p}=2^{-dp}\sum_{\pi\in\mathcal P_2(2p)}\det(I+D_\pi/2)^{-d},
 \qquad m_{2p+1}=0,                                                       \tag{1}
\]
where \(D_\pi\) is the crossing skew matrix of 31159233 (one skew entry per strict crossing in opening order). In the finite real Hermitian Wick expansion every pair carries ℓ and −ℓ, with covariance q_ℓ/D; replace each by its integer Gaussian at normalized ℓ¹ cost O(D^-1) and use the exact tensor product Weyl phases. For each of d symplectic coordinates, the two independent normalized real Gaussian arrays of p variables integrate the crossing phase to det(I+D_π/2)^−1 by the same two ordinary Gaussian integrations. Multiplying d factors gives (1). Gaussian tails and finite degree justify Riemann passage; all moments bounded by (2p−1)!! C_d^p, so limit law unique with all fixed exponential moments.

Here atomlessness requires no hypothesis from rank-one variance. For *any* orthogonal projector P of rank r, the real Hermitian Gaussian directions B_α give
\[
 \sum_\alpha\|P B_\alpha P\|_{\rm HS}^2
   =\operatorname{Tr}(P\mathcal T(P))
   =D\sum_k b_k|\tau_D(P W_k^*)|^2
   \ge 2^{-d}r^2/D-r/D-O(r e^{-cN}).                                      \tag{2}
\]
The Hilbert–Schmidt norm here is unnormalized; only the Weyl coefficient inner product was normalized. The lower uses the exact zero Weyl coefficient r/D and global b_k≥−D^-1−O(e^-cN), plus Parseval Σ|τ_D(P W_k*)|²=r/D. For r≥2^{d+2}, (2) is at least c_d r²/D at all sufficiently large N. If r is smaller, r²/D²=O_d(D^-2), so no positive rank-one floor is needed.

For interval I take a smooth nondecreasing bounded real f with derivative one on I (arbitrarily small enlargement), norm ≤|I|+ε, derivative nonnegative. Matrix Gaussian integration by parts and the divided difference formula of 31159233 give
\[
 \mathbb E\operatorname{Tr}(H f(H))
 =\mathbb E\sum_{\alpha,j,k}|(B_\alpha)_{jk}|^2 f^{[1]}(\lambda_j,\lambda_k).
\]
All terms nonnegative; pairs in I contribute exactly their full compressed sum (2), even at eigenvalue multiplicities. LHS ≤ C_dD(|I|+ε) by the second moment. Thus E (r_I/D)^2≤C_d |I|+O_d(D^-2) letting ε→0. This proves atomlessness of the limiting mean law; variance of normalized trace powers is O(D^-1) by the same real Gaussian coordinate differentiation and normalized Schatten bound as in 28a12f7a, since covariance eigenvalues ≤C_d/D. It gives the one-date empirical moments and stated probability modes, and supports exact median involutions in the remote-shift step.

## 2. Dimension-independent algebra and fixed-degree graph mechanism

All finite identities (1)–(7) of 28a12f7a hold with D in the normalized denominators and 2^-d in place of 1/2 in the Gaussian multiplier. In particular with C(V)=ΣΦ|τ_D(W*V)|² and the same A,B,D_rep,F variables, A=2^-d C−D^-1+exp-small, F≤C_d(C+D^-2), and
D_rep=2^-d D^-1 Σ q_ℓ Φ(k)|L_V(k,ℓ)|²−D^-2 Σq+exp-small,
with the remaining two same-field Wick terms bounded by 2F. On nonzero input Planck squares q dominates Φ; identity column contributes O(D^-1), Gaussian input tails are uniformly small. This proves equivalence of the probes and the aperture once single-ended smoothing is supplied.
The finite symplectic Fourier coefficients of Φ are nonnegative (the Euclidean Gaussian tensor product has positive Fourier transform); inserting its Ad-Weyl expansion twice proves S_N(A,B)≤√(S_N(A)S_N(B)). Moreover
\[
 S_N(A,I)=\sum_k|\tau_D(W_k^*A)|^2\big[D^{-1}\sum_\ell\Phi_N(\ell)\Phi_N(\ell+k)\big].
\]
For |k|_*≤R√N, use c_d D Planck lattice points near zero, both factors bounded below: bracket ≥c_{d,R}>0. Since S_N(I)=O(1), the vanishing positive aperture controls all smooth compact conjugation filters D^-1 Σν(ℓ/√N) Ad(W_ℓ) by Poisson multiplier tails and Parseval. The first single-field probe tending to zero alone need not suffice (Weyl translations in one coordinate, as in 28a12f7a).

For completeness the only dimension-sensitive factor in the all-length graph step of ab222a07 is the operator-space purity. The Weyl Hilbert space has dimension D²; each compact Planck square contains O(D) labels. Fix two independent compact weighted free divergences b,c with weights D^-1|ν(b/√N)|, D^-1|κ(c/√N)|. For arbitrary common unitary tail Z independent of them, Y_bc=Ad(A)W_b Ad(B)W_c Z. Its HS Gram modulus squared is exactly |τ_D(W_(c'−c) Ad(B* A)W_(b'−b))|² by cycling Z and combining Weyls. Each difference weight is O(D^-1) on an O(D)-label support. Consequently the weighted density has purity ≤ C S_N(B* A)/D; the output Planck projection has rank O(D), giving aperture mass ≤ C_R √S_N(B* A). This is the same cancellation of dimension factors in every fixed symplectic dimension.

The remaining graph proof has no use of dimension two: integer spanning tree recovery of divergences uses addition and subtraction in Z^{2d}; a normalized mesh integral D^-1 per free Weyl label is exactly the Riemann measure N^-d; the within-block phase is a fixed quadratic symplectic form. Finite Schwartz compact-product approximation is uniform in normalized lattice ℓ¹. Select minimal cyclic gap of same incidence component: all strict interior components distinct, their compensators outside, endpoints a and k−a independent of interior b,c. Trace Cauchy before exterior sums; gap=1 uses single smoothing, gap=2 mixed S(A,B) with nonzero affine differences, gap≥3 the exact purity above. This removes every non-singleton paired graph after finite scalar centering; singleton components cancel by the exact Weyl covariance. Recenter same-color cyclic endpoints and induct as in ab222a07. Nonzero affine progressions inherit positive calendar returns since they lie in ordinary translated intervals of O(T) length. All fixed order mixed centered block traces vanish.

Variance/high moments remain uniform in deterministic U and times by the trace derivative argument (Gaussian coordinate bound C/D, fixed Schatten moments). Fixed bounded µ_d-a.e. continuous functions are approximated in finite L^p by polynomials using all exponential moments and the normalized spectral moments. Atomlessness supplies a half-mass Borel interval; the exact involutive sign Z_j and Z_(j+K) relation from ab222a07 (9), disjoint remote shifts, HS orthogonality in the already proven affine free law, then finite number of remote signs sent to infinity, recover all nonzero-net-power mixed words. This establishes true freely Haar U^m jointly with H. Conversely these full mixed moments imply the two single-field tests. The independent replica convergence can equally be typical by the same variance proof on the direct sum of two Gaussian spaces. Neither high-degree limits nor unbounded post-sample calendar adaptivity asserted.

The zero-atom and normalized-HS stability follow unchanged from d326133e: the spectral measure of D_Φ/√D under conjugation by Ad U has nonnegative coefficients S_N and uniformly bounded mass. Fixed near-zero arcs control all shifted sums, and positive Fejér gives converse. For scalar-gauge normalized HS distance ε, per-Weyl column telescope leads |√S_N(V^m)−√S_N(U^m)|≤C_d|m|ε, because D^-1 ΣΦ=O(1). Same fixed Fourier sublimits if ε→0, without comparing actual powers at arbitrarily late dates.

## 3. Classical criterion and true nonlinear twist

Under the stated \((T_d)\), let Γ(x,u)=(gx,Dg(x)u) on the tangent bundle of dimension 2d and φ=e^-π|u|²/2. Its scalar Koopman return equals the RHS of \((T_d)\) by the Gaussian integral; φ has L² norm one. The limiting quantum positive measure is its spectral measure by fixed Fourier coefficient uniqueness. Zero atom is squared invariant projection. A nonzero invariant L² function is equivalent to a finite positive-volume invariant set E, so Gaussian positivity detects every such invariant component. Fiberize E at x with finite positive mass and normalize its indicator. The dual Fourier contour set |hatρ_x|≥1/2 is measurable, compact and contains a ball (Riemann–Lebesgue and continuity); its dual covariance integral G_x=∫ ξξ^T dξ is positive-definite finite even when the original fiber has infinite second moments. Exact linear equivariance and determinant one give G_(gx)=Dg(x)^−T G_x Dg(x)^−1. Conversely normalize determinant by G/(det G)^(1/(2d)), preserving the metric equation, and take unit ellipsoid fibers of the same volume as the 2d-dimensional ball. This proves the claimed obstruction in every dimension with no metric regularity. Canonical metaplectic T fixed has exact label permutation and Riemann aperture coefficient 2^d/√det(I+T^{kT}T^k); if T infinite order, integral matrices have norm tending to infinity, forcing determinant to infinity and coefficient to zero. Finite order gives a scalar power hence positive-density recurrence. No general Egorov beyond stated interface.

For the periodic twist on d-dimensional j-grid, let φ_N(a)=Σ_{z∈Z^d}e^-π|a+Nz|²/(2N). Conjugating W_(a,b) by U^m gives identical shift a with diagonal multiplier λ_a(j)=e(mN[V(j/N)−V((j+a)/N)]); squared output frequencies |hatλ_a(ℓ)|². Exact finite Fourier summation in b and ℓ yields
\[
 S_{m,N}=\sum_{a,h}\varphi_N(a)^2|\widehat\varphi_N(h)|^2\,N^{-d}\sum_j
                                   \lambda_a(j+h)\overline{\lambda_a(j)}.
\]
Indeed b-autocorrelation Fourier prefactor D cancels aperture D^-1. Poisson gives hatφ=(2/N)^(d/2) Σ_z e^-2π|h+Nz|²/N. On fixed Planck squares |a|,|h|≤R√N and fixed m, the two-difference exponent converges uniformly to −m(a/√N)^T D²V(j/N)(h/√N) by the rectangle integral formula and continuous Hessian across seams. Gaussian tails control complement uniformly. Two d-dimensional Planck meshes and the torus j mesh give
\[
 \int dx\int_{\mathbb R^{2d}}2^d e^{-\pi(|A|²+4|B|²)}
                  e^{-2\pi i m A^TD^2V(x)B}\,dA\,dB
       =\int dx\det(I+m²[D²V(x)]²/4)^{-1/2}.
\]
Integrate B then A; Hessian symmetric. This is \((T_d)\) for the symplectic twist with derivative off-diagonal Hessian. Dominated convergence on its eigenvalues gives the exact central atom measure Hess=0 (if any singular value nonzero the product tends zero). If V even, j and −j distinct in odd dimensions unless j=0; common-origin finite unfolded window sees one unpaired atom with probability O(D^-1). Even locally finite counting measures form a vague-closed class under bounded local mass; thus no weak limit is the simple nonempty Sine law. This explicit class is fully deterministic and generally integrable, not a result of changing the actual native U to prove BGS.

**Direct sources.** Product version of true comb covariance 0dbb27fc and one-date diagram argument 31159233; all-order graph/remote-shift ab222a07, positive aperture iff 28a12f7a, zero-atom/Hilbert–Schmidt stability d326133e, fixed metaplectic and tangent-metric/twist d3280d8f and aede675a. All scaling changes and a new simple arbitrary-rank atomlessness lower proved above. No assertion of the original microscopic unheated BGS, arbitrary quantization tangent asymptotics, or all-d simultaneously growing result.
