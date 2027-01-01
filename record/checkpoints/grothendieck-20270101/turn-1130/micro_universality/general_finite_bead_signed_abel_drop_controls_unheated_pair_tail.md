# Finite rank-one approximate stationarity: a SIGNED Abel-energy-drop test controls unheated pair integrability

**General candidate and actual BGS interface, not an actual native estimate.** At every finite N, for the genuine rank-one reflector of a deterministic or random initial unitary spectrum, a quantitative energy-dissipation estimate controls the original unheated positive Abel log energy, hence the pair UI needed for the canonical J₂ target, by only the positive part of the SIGNED broad log-energy drop under one fixed nontrivial independent Haar rank-one reflection. No input local count moment or density is assumed. The finite estimate also holds for general normalized Dirichlet(g,...,g) weights (g>0) and arbitrary independent phase distributions on the interior of the circle. It transports the new intrinsic stationary bead rigidity mechanism to finite spectral arrays with a stationarity defect, rather than assuming exact stationarity in a weak limit. It does NOT prove the actual BGS Abel drop bound or actual rank-one invariance; the further weak-law stationarity or another microscopic Sine₂ criterion is still required. Its novelty relative to main TRACE2412 (positive fixed-fraction trace cap ⇒ pair UI) is the new signed rank-one dissipation bound giving that cap from controlled variation under an actual reflector, without directly bounding the individual unheated energy.

## 1. Statement and exact finite Abel drop

For dimension N unfold the physical eigenvalues into labels x_i on the length-N circle, preserving multiplicities. Use one uniform origin. Let U be the initial unitary and U'=R_φ(v)U with independent Haar direction v, 0<φ<2π fixed; more generally choose independent Dirichlet(g) positive weights on its eigenlabels, implement the reflector with a unit vector of corresponding magnitudes, and allow any independent phase probability on 0<φ<2π (finite real levels). Define the nonnegative trace energy

    L_N(U;a)=N^−1 Σ_{m≥1} e^(−a m/N)|Tr U^m|²/m, a>0.

Use the normalized expectation also over initial arrays if random independent of origin and marks. Define

    q_N(R) = (E L_N(U;4πR)−E L_N(U';4πR))_+,

where the positive part is taken AFTER the expectation and subtracting the two complete positive trace energies, not termwise or per phase. It is the true signed mean drop, with negative drops discarded. Our conclusion for every fixed sufficiently large R_0 is

    E L_N(U;4π R_0) ≤ C [1 + ∫_(R_0/2)^∞ (1+log(2+r)) q_N(r) dr].   (1)

Constants may depend on fixed g, level distribution, and R_0, but not on N or original spectra. Thus a uniform bound of the weighted positive signed-drop integral suffices for one-width mean Abel cap. A weaker convenient rate q_N(r)≤C(1+r)^(-1−δ), δ>0, also suffices uniformly for r≥R_0/2. If the phase is fixed at any φ, use its corresponding fixed finite level h in the formulas. For the actual deterministic native pin, the established TRACE2412 theorem (`native_subheisenberg_log_trace_cap_and_soft_energy_compactness.md`, exact SHA256 97277399310c444d8bc682711ce89776d7a64b898b28de5ce39a2f0348e0efa5) then supplies the entire missing ordinary pair UI plus density-one. Together with the actual one-phase bounded weak stationarity premise of the newly established uniqueness theorem (any positive-ratio determining hierarchy at one fixed pair of radii), this would give weak Sine₂ and original unheated J₂→−4/3. No such input estimate is asserted. For random initial arrays, the original TRACE2412 proof likewise extends to mean-energy cap by its linear positive count-tail quantities and exact common count means; the deterministic literal case does not need that extension.

## 2. Finite periodic field and normalized mark bounds

Put k_N(z)=(π/N)cot(π z/N). Given old labels x_i, define F=Σ_i k_N(z−x_i). Use positive marks e_i=N w_i with w_i Dirichlet(g,...,g), so Σ e_i=N exactly; marked field F^m=Σ_i e_i k_N(z−x_i), noise ξ=F^m−F. Set level h=π cot(φ/2), real; F^m=h defines the exact new rank-one secular roots in every strict cyclic gap, and retains multiplicities minus one at collided old poles. Let v_y=−Im F(iy), W=F^m−h, H_h(w)=−i log(w−h) with arg in (−π,0), log modulus ℓ_y=log|W(iy)| and angle θ_y=arg W(iy). Every field is period N spatial analytic and translation-covariant. For fixed N, F and F^m tend to w_0=−iπ as y→∞ exactly (hence similarly Y), because total number and total marked mass are identical. We use marked field subtraction, not unnormalized independent Gamma marks which would alter the large-height reference.

For z=x+iy, let t=π y/N>0. Direct cotangent algebra gives pointwise b=−Im k_N(z)>0, and

    |k_N'(z)|/b = (2π/N)/sinh(2t) ≤ 1/y,
    |k_N(z)+iπ/N|²/b = [(2π/N)/sinh(2t)] e^(−2t) ≤1/y.

(The first follows from |sin(π z/N)|²=(cosh(2t)−cos(2πx/N))/2; the second from cot q+i=e^(iq)/sin q.) In fact both bounds exponentially improve for y≫N. Since Σ_i(e_i−1)=0, write centered noise with coefficients c_i=k_N(iy−x_i)+iπ/N. Thus ∑|c_i|²≤v_y/y. This removes the constant tail at y≫N, which an uncentered cotangent variance estimate would mishandle.

For details on moments, represent w_i=E_i/S as iid normalized Gamma(shape g,scale1/g) weights E_i of mean one and S=Σ E_i, independent of the normalized vector w. Then E(e_i)=1, Cov(e_i,e_j)=(N δ_ij−1)/(Ng+1), giving conditioned variance ≤C_g∑|c_i|². Fourth moment has the same uniform scale: put c_i'=c_i−N^−1Σ c_i. The centered sum of independent Gamma variables Σ_i(E_i−1)c_i'=(S/N)ξ. Since S is independent of ξ and E(S/N)^4≥1, the usual finite centered fourth-moment expansion gives E|ξ|^4≤C_g(∑|c_i'|²)^2≤C_g(∑|c_i|²)^2. In particular

    E[ξ|X]=0, E(|ξ|²|X)≤C_g v_y/y,
    E(|ξ|⁴|X)≤C_g(v_y/y)².

For the negative-log mark estimate, (-log e_i)_+≤(-log E_i)_++(log(S/N))_+ with uniformly bounded squared moment by Gamma log moments and E(S/N)^2≤1+1/g. The positive imaginary ratio s=v_mark/v is a convex combination of e_i, hence E[(-log s)_+²|X]≤C_g by convex Jensen. All these estimates are uniform finite N and hold also when spectral labels have multiplicity. Conditional level moments identical by independence. E v_y=π over the uniform origin for every initial spectrum, exactly.

## 3. Exact periodic current and integrated signed defect

Let J(s) be the periodic indicator of oriented arcs between each distinct old pole and its new gap root. Since collapsed roots leave multiplicity minus one at old atoms, J'=X−Y also with multiplicities. This J(s)=1_{F^m(s)>h} off poles/roots, and the imaginary boundary value of log W equals −π(1−J). Periodic Poisson extension gives the same exact gauge-free analytic identity as on the line (both sides tend zero at vertical infinity):

    F_Y−F_X = ∂_z log(F^m−h),
    D_y=v_Y(y)−v_X(y)=−∂_x θ_y=∂_y ℓ_y, |D_y|≤1/y.

This also fixes all sign conventions when h corresponds to positive φ. The normalized periodic Poisson semigroup satisfies v_{R+s}=P_s^N*v_R, D_{R+s}=P_s^N*D_R and similarly finite log differences because θ is bounded harmonic and D is its negative horizontal derivative. Let

    ε_N(y)=E[v_Y(y)^2−v_X(y)^2]=2E[v_X(y)D_y]+E D_y².

At finite N all v heights are bounded deterministic functions of N and y; interchanging signed integrals over a finite height range is justified directly. Repeating midpoint transfer of automatic-rigidity source §2 with this defect instead of zero gives, for T>R, B=(R+T)/2,

    E[v_R(ℓ_R−ℓ_T)] = ∫_R^B (E D_y²−ε_N(y)) dy,
    E[v_T(ℓ_R−ℓ_T)] = ∫_B^T (E D_y²−ε_N(y)) dy.

The expectation of product of analytic differences (F_R−F_T)(H_h(F^m_R)−H_h(F^m_T)) vanishes by periodic horizontal averaging and vertical translation of analytic fields (zero at infinity). Hence the real conjugate inner product is twice the difference of these integrals. As T→∞ at fixed finite N, unmarked F_T→w_0 uniformly in origin, ε_N,T decays exponentially by exact Poisson Fourier formulas, and H_h(F^m_T)−H_h(w_0) tends uniformly to zero even with arbitrary independent level h: for T large, F^m_T is uniformly close to w_0 independently of marks (Σe_i=N), and along that neighborhood |H_h'(w)|≤C independent h. The centered H_h(F^m_R) at fixed height R has uniform log moments under the random origin, arbitrary initial spectra and levels, by the scaled bounded harmonic right-half-plane test with reference |w_0−h| and reciprocal (as in the random-level companion). Consequently the limit identity is exact:

    E Re[(bar F_R−bar w_0)(H_h(F^m_R)−H_h(w_0))]
       = 2∫_R∞ E D_y² dy − 2∫_R∞ ε_N(y) dy.                    (2)

No approximate stationarity, no equilibrium comparison, and no unsigned clock deletion have been used. With one fixed chosen R>0 all quantities in this equality are finite. In fact exact Fourier expansion of periodic Poisson density gives

    E v_X(y)^2−π² = (2π²/N²) Σ_{m≥1} e^(−4π y m/N) E|p_m(U)|²,
    ∫_R∞ (E v_X(y)^2−π²) dy = (π/2) E L_N(U;4πR).              (3)

The exact same formula holds for Y. Thus −2∫_R∞ ε_N≤π q_N(R), the positive part of the SIGNED integrated energy drop. We do not replace this by the more demanding mean absolute drop nor integrate positive part termwise inside the subtraction. Formula (3) also holds when repeated labels occur.

## 4. Quantitative coercivity, bootstrap and broad-tail lifting

Use the proof of uniform conditional drift coercivity across arbitrary real levels in the companion `general_bead_random_level_uniform_coercivity_and_automatic_rigidity.md` SHA256 37d25dd180520df3d64a6a5f3f6b964d496cebfdecd5544c975a499b7d142009. Its lower estimate depends only on the conditional centered noise mean and second/fourth moments scaling v/R, the negative-log moment bound for s=v_mark/v, and complex half-plane monotonicity of H_h, all just verified at finite N. Therefore with Ψ(t)=min(t²,t), e_N(R)=E Ψ(|F_R−w_0|), for all R≥R_* uniform finite N,

    c e_N(R)−C/R² ≤ LHS(2) ≤ 2∫_R∞ E D_y² dy + π q_N(R).

The crude D bound yields initially e_N(R)≤C/R+C q_N(R). The bounded angle θ_h is uniformly Lipschitz near w_0 for all h (distance to real line ≥π/2). On the good event |F−w_0| and |ξ| small, its squared deviation from arg(w_0−h) controlled by C(|F−w_0|²+|ξ|²), while on complement bounded by π². Thus

    E|θ_y−arg(w_0−h)|² ≤ C[e_N(y)+1/y].

Differentiating its periodic Poisson convolution from height y/2, by the L¹ bound ||(P_(y/2)^N)'||₁≤C/y inherited by periodizing the line derivative, using stationary Minkowski, gives E D_y²≤C y^−2 [e_N(y/2)+1/y]. Insert the initial crude estimate at y/2 and integrate in (2). For all R≥2R_*,

    e_N(R) ≤ C/R²+C q_N(R)+C∫_R∞ y^−2 q_N(y/2)dy.              (4)

This inequality is uniform across all finite dimensions, including R≫N, and does not rely on an uncontrolled asymptotic T→∞ interchange with N. 

The finite periodic kernel is the positive periodization of the Cauchy kernel; hence the line broad-tail comparisons of automatic rigidity pass termwise, with the same constants even when AR>N. For A≥2 and |s|≤AR/2, v_(AR)(x)≥(c/A) v_R(x+s). Its periodic Poisson convolution, written as an integral on R against the positive line kernel and periodic v_R, likewise gives

    v_(AR)(x) ≥ c/(AR) ∫_|s|≤AR/2 v_R(x+s)1_{v_R(x+s)>K A} ds.

If this tail integral is nonzero then some such high value exists, so v_(AR)≥cK≫π+1 by the first bound, and Ψ(|F_(AR)−w_0|) dominates the entire tail integral up to constants. Thus by stationary averaging

    E[v_R 1_{v_R>K A}] ≤ C e_N(A R),        A≥2.

For v_R≤2K use |v_R−π|²≤C_K Ψ(|F_R−w_0|), and for v_R>2K use layer-cake with this tail. Including the lower boundary term e_N(2R) explicitly gives

    E(v_R−π)² ≤ C e_N(R)+ C e_N(2R) +(C/R)∫_(2R)∞ e_N(t)dt.     (5)

This is the finite pair/UI lifting without any input squared count bound. Integrate (5) over R≥R_0≥2R_* and use Tonelli; the third integral equals C∫_{2R0}∞ e_N(t) log[t/(2R0)]dt. Therefore by (3),

    E L_N(U;4πR0) ≤ C ∫_{R0}∞ (1+log(2+t)) e_N(t)dt.

Apply (4): the first term t^-2 is integrable with this logarithmic weight, and the second gives the desired weighted q_N integral. For the third, Tonelli shows

    ∫_{R0}∞ (1+log(2+t))∫_t∞ y^−2 q_N(y/2) dy dt
       ≤ C ∫_{R0}∞ [(1+log(2+y))/y] q_N(y/2) dy
       ≤ C_{R0} ∫_{R0/2}∞ (1+log(2+r)) q_N(r) dr.

This proves (1). All expressions are nonnegative in the final bound and can be evaluated directly on the unheated matrix and one true rank-one-reflected matrix family. In case the weighted drop is unbounded, (1) does not give a new cap. Indeed a spectrum with a single tooth of multiplicity N has very large drop under nontrivial rank-one phase, so the criterion is not universal without the actual defect input. At a fixed positive density, weak Sine convergence alone does not ensure the drop criterion or unweighted canonical pair limit: rare prelimit clusters are known obstructions. This finite-stability form separates the actual native energy requirement into a concrete signed drift under genuine randomized rank-one perturbations.
