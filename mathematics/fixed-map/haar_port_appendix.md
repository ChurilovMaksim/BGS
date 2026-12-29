# Optional corollary: random ports with a common physical pin and exact finite-section inputs

**Companion to BGS-TRACE-1877.** Independent scoped mathematical review and finite controls are separate. Mandatory integrated-head checks remain required.


This supplement to the rank-one pin theorem does not prove a native estimate. It is not needed for the fixed-port result. A new arbitrary random unitary is **not** an admissible replacement for the physical model; preserving a common pin and nonvanishing mass in every fixed neighborhood of that pin is essential.

**Arbitrary random ports.** For the same fixed simple U_N as before, allow any probability law on pairs (s,e), with s uniform on R/Z and conditional law of the cyclic unit vector e allowed to depend on s,N,U_N. All choices share U_0=U_N. If the full stationary law after sampling (s,e) and one uniform common origin tends to an ergodic ν, the original U_N law tends to ν. Equations (1) and (2) of the main note hold with the error on the left at that common zero pin and the random-port mixture on the right. To see it, fix one realized pair and compare (s,e) with (0,e) using the proof's monotone rank-one interpolation with this e fixed. Its Laplace test differs from the native zero-pin test by at most ℓ d(s,0), independently of e. A native error M therefore forces an error at least M/2 at **all** apertures whenever d(s,0)≤M/(2ℓ). Its phase mass is at least M/max(1,ℓ). Average the squared error and apply Jensen to the spatially averaged test in each realized stationary law to obtain (1) and (2). If e is independent of s, the e-averaged law at **each** phase converges uniformly by the uniform Lipschitz bound between the e-averaged phase laws. It does not follow that every individual e has this property. If the phase marginal need not be uniform, qualitative pin extraction still follows under liminf_N Prob(d(s,0)<η)>0 for every fixed η>0, by the same contradiction argument. A phase law concentrating away from the pin need not qualify.

**Haar-port density (known fixed-phase result).** Let e now be Haar on the complex unit sphere, independent of s. Lift simple native angles θ_1<...<θ_N<θ_{N+1}=θ_1+2π. Conditional on the fixed native matrix, for s∈(0,1) the perturbed angles lie in its open cells θ_j<φ_j<θ_{j+1}. Set λ_j=e^{iθ_j}, ν_j=e^{iφ_j}, δ=Σ_j(φ_j−θ_j)∈(0,2π), a=e^{iδ}, Δ(z)=∏_{j<k}(z_k-z_j). AFTER averaging the independent uniform s, the joint density with respect to ∏dφ_j on the product of those cells is
\[
 \frac{(N-1)!}{2\pi}\,
 \frac{|\Delta(\nu)|}{|1-e^{i\delta}|^{N-1}|\Delta(\lambda)|}. \tag{A1}
\]
The conditional fixed-phase formula is P. J. Forrester & J. Zhang, *Co-rank 1 projections and the randomised Horn problem*, arXiv:1905.05314v3, §3.1, Proposition 2, (3.7)–(3.9), https://arxiv.org/pdf/1905.05314#page=7 (all multiplicities one). We record the normalization, not a priority claim. Indeed Haar squared eigenweights w_j=E_j/ΣE_i for iid mean-one exponentials, with constant simplex density (N−1)!. The residues give
\[
 w_j=\frac{\prod_l(\lambda_j-\nu_l)}
 {(1-a)\lambda_j\prod_{k\ne j}(\lambda_j-\lambda_k)}.
\]
Every point of the open interlacing cells yields positive residues by the signs of the half-angle sine factors; their sum equals one from the rational function at zero. This also follows directly from the cited conditional parameterization. Holding δ fixed and eliminating φ_N by the sum constraint, the derivative for j,l<N is
\[
 \partial_{\phi_l}w_j
 = \frac{i w_j\lambda_j(\nu_N-\nu_l)}
 {(\lambda_j-\nu_l)(\lambda_j-\nu_N)}.
\]
The Cauchy determinant and the moduli of the residue identities give absolute Jacobian |Δ(ν)|/(|1-a|^{N-1}|Δ(λ)|). Finally dφ_1…dφ_{N-1}dδ=∏dφ_j and dδ/(2π) is the uniform phase. Exceptional δ=0 has zero phase mass.

**A characteristic-polynomial entry using only a number of evaluation points proportional to the number of interval endpoints.** Fix the native angles (simple), s∈(0,1), and the common origin, so the d endpoint angles ψ_l avoid the native spectrum. Let h=cot(δ/2), ρ_l=e^{iψ_l}; arbitrary lifted endpoint coordinates, including seam crossings, are permitted. For the same N independent exponentials across all endpoints set
\[
 Y_l=N^{-1}\sum_{j=1}^N E_j\{\cot((\psi_l-\theta_j)/2)-h\},\qquad S_l=1_{\{Y_l\le0\}}.
\]
Because Σw_j cot((ψ−θ_j)/2) decreases from +∞ to −∞ within each native gap, the single perturbed level in that gap has been passed exactly when S=1. This real equation for the eigenvalue follows from a+(1-a)g(e^{-iψ})=0. Thus the perturbed count of (u,v] is exactly n_U((u,v])+S_v−S_u. This includes multiple whole periods by periodicity; choose the endpoints away from native poles (true almost surely for a uniform origin). For N≥2 and simple angles each Y_l has a continuous marginal, since at least one summand has a nonzero coefficient. Its sign convention is immaterial on probability-zero boundaries.

The joint characteristic function χ(t)=E_e exp(iΣt_lY_l) for t∈R^d is the following *exact* ratio, with no independent-rounding or noise approximation:
\[
 D(z)=\prod_l(\rho_l-z),\qquad
 Q_t(z)=\left(1+\frac{ih}{N}\sum_l t_l\right)D(z)
       +\frac1N\sum_l t_l(\rho_l+z)\prod_{k\ne l}(\rho_k-z),
 \qquad
 \chi(t)=\frac{\prod_{j}D(\lambda_j)}{\prod_{j}Q_t(\lambda_j)}. \tag{A2}
\]
Indeed each exponential contributes [1−(i/N)Σt_l(cot((ψ_l−θ_j)/2)−h)]^{-1} and cot((ψ−θ)/2)=i(ρ+λ)/(ρ−λ). Denominators are nonzero: after dividing Q_t(λ_j) by D(λ_j), the real part is exactly one. In particular |χ(t)|≤1. Writing P_U(z)=det(zI−U), the numerator is ∏_l P_U(ρ_l). If Q_t has degree k≤d, leading coefficient c and roots q_m with multiplicity, the denominator is c^N (−1)^{Nk}∏_{m=1}^k P_U(q_m), including k=0. There are thus at most 2d polynomial evaluations for each prescribed frequency t, not a finite list of evaluations determining the whole characteristic function at all frequencies. The common sign law in the finitely many inequalities is determined uniquely by (A2), for example by smoothing indicator functions before Fourier inversion. Native counts n_U(I) remain additional input; \emph{no claim} reduces those integer counts to endpoint polynomial evaluations. Combining this sign law with the native counts, then averaging the common origin and h with dh/[π(1+h²)], gives the exact annealed union-void tests of §3. Proving their Sine₂ gap determinants on the fixed map is open.
