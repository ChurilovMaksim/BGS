# Broad native holonomy covariance and physical realization of microscopic Dyson heating

**Scope.** Exact implication of the native relay (21.4), whose stated all-unitary test is uniformly valid for arbitrary polynomial B and fixed literal kick. This extends scalar trace testing to full matrix covariance. It does NOT prove that the fixed native spectrum has a Sine limit, or that its law is stationary under any perturbation. Contrast critical-box entropy compression in the companion (different scale).

Let nonnegative Schwartz bandlimited w have integral1. For B=N^β large normalization B^-2Σ_{b∈Z²} w(b/B)=1 exactly by Poisson. Sample b with these probabilities and put G=G_{b,N} actual unitary relative holonomy. Relay (21.4): uniformly all unitary W,

    |E|Tr(G W*)|²−1|≤ε_N=O(N^{3−(3−ε*)β})+O(N^-D).

Choose β as large fixed constant as required so ε=N^-D for arbitrarily large fixed D. No asymptotic restriction on eigenbasis W. Define C_{ij,kl}=E G_ij overline(G_kl).

## 1. Extract the complete matrix covariance

For a permutation matrix W with independent row phases, a nonzero Fourier frequency of the test extracts C_{iπi,kπk} for distinct rows and columns, so its modulus ≤ε. The zero Fourier mode gives |Σ_i D_{iπi}−1|≤ε for D_ij=C_ij,ij. Swap assignments of two rows: each rectangular second difference D_ij+D_kl−D_il−D_kj≤2ε in modulus. Average k,l, exact row and column sums of D equal1 because G unitary, hence |D_ij−1/N|≤2ε.

For same row i and distinct columns j,l use W with 2x2 unitary block on rows i,k and columns j,l having normalized rows (e_j±e^{it}e_l)/√2, and arbitrary phases on all rows, with any permutation on the remainder. Take mean over row phases, then t Fourier coefficient; (C_ij,il−C_kj,kl)/2 is bounded by ε. Sum k using exact column orthogonality Σ_k C_kj,kl=0, so |C_ij,il|≤2ε. Same column by transposition. Thus

    |C_{ij,kl}−δ_ikδ_jl/N|≤2ε,
    ||C−I_{N²}/N||op≤2N² ε.

Conjugation channel in any orthonormal basis has the same entry rearrangement bound. In particular E||P_I G P_J||_F²=rank(I)rank(J)/N+O(ε rank(I)rank(J)), for arbitrary orthogonal spectral windows, and E Tr(U^m G U^n G*)=p_m p_n/N+O(N^C ε) for any m,n, without eigenvector randomness.

## 2. Hermitian phase symmetrization and Brownian coupling

Let ζ independent uniform unit phase, B=(ζG+barζG*)/√2. Hermitian, norm≤√2, E B=0, E B²=I exactly; E B_ij B_kl=(C_ij,lk+C_kl,ji)/2 =δ_ilδ_jk/N+O(ε). In the real unnormalized HS orthonormal Hermitian basis the covariance Σ=N^-1I+Oop(N² ε). Let H_a be coefficient square-root Σ vectors converted to matrices, H⁰_a the isotropic basis scaled N^-1/2. Functional calculus around Σ0 scalar gives ||√Σ−√Σ0||op≤C N^{5/2}ε, HS ≤C N^{7/2} ε. Then κ=(1/N)Σ_a||H_a−H⁰_a||_F²≤C N^6 ε². Both Σ_a H_a²=Σ_a(H⁰_a)²=I exactly.

Drive the unitary SDEs dV=iΣ H_a V dW_a−V dt/2, dW=iΣ H⁰_a W dW_a−W dt/2 by the same Brownian coordinates, same arbitrary initial unitary. Apply Itô to normalized HS squared difference. Terms from common covariance cancel drift exactly; residual κ and cross term≤2√κ√E||V−W||²_{2,N}. Hence E||V−W||²_{2,N}≤C_s κ/N at t=s/N for fixed s>0; bound C_s N^5ε². Unitary Hoffman–Wielandt matching yields expected mean squared microscopic scaled angle displacement≤C_s N^7 ε²→0. For f smooth compact and one shared uniform origin, translation L¹ cost between the two angle configurations is bounded by ||f'||_1 times mean absolute microscopic displacement, thus →0. Bounded Laplace probes and fixed positive ratio probes by tail truncation agree in weak law at genuinely fixed microtime s. This is a physical relative-holonomy implementation of the same infinitesimal isotropic Brownian generator, not evidence that the actual original spectrum follows an equilibrium Sine law.

Exact routing also gives E||G_{R^m b}−G_b||²_{2,N}=2−2|p_m|²/N²+O(N^Cε) for all clocks m. To deduce normalized trace echo suppression one must show actual nonlinear holonomies separate on average; naive finite truncation at polynomial b does not apply R^m b (exponential height, requires O(m) cutoff). The bare τ=0 Weyl cat satisfies identical all-basis 1-design covariance and exact routing, yet has Pell dimension projective returns O(logN) and empty weak common-root law. Thus neither covariance nor diffusion generator implies initial spectrum stationarity. Strong actual holonomy correlations at large relative time, nonlinear periodic action, or a genuine fixed-positive-time heated Sine law remain the missing input. The prior retrospective theorem would transfer such a verified heated weak law, but cannot supply it.

## 3. Exact auxiliary physical noise overlaps and fixed marked sign

For coordinate diagonal real centered iid B, let D_jk=Σ_r|ψ_j(r)|²|ψ_k(r)|² in the eigenbasis of actual simple U, C=D−J/N. At unfolded angles x_j, infinitesimal perturbation e^{itB/N} yields x'_j=B_jj/(2π), x''_j=(1/(2πN))Σ_{k≠j}|B_jk|² cot(π(x_j−x_k)/N). Thus generator N/2 E ∂² equals (N/(8π²))Σ C_jk ∂_jk +(1/(4π))Σ_{j≠k}D_jk cotΔ_jk ∂_j. For Laplace local F the discrepancy to Dyson explicitly involves NC−I against f'_jf'_k−δ_jk f''_j and ND_jk−1 against cotΔ_jk(f'_j−f'_k); poles regular after symmetrization. Actual return Σ_r|(U^m)rr|²=Σ D_jk e^{2πim(θ_j−θ_k)}. Ordinary quantum ergodicity gives only o(1) overlap operator deficit, not scaled ND structure. Finite prime MUB averaging gives exact uniform (1+δ_jk)/(N+1) overlap; cyclic primitive Weyl lines cover all nonzero marks at odd N with CRT and variance reweighting, implementing isotropic covariance. Neither supplies microscopic heated sine for native alone.

For fixed contrast f=log((x²+b²)/(x²+a²)), F=e^{-Y},Y=L_N f, mean μ=∫f. A general exact negative self-covariance shows actual long clock compensation, but it does not yield the marked high-pass sign. Pick Schwartz bandlimited χ approximating the interval of length1/2 in L¹≤1/8, ∫χ=1/2. The integer local count forces E|L_N χ−1/2|≥3/8. Deconvolve χ=f*h via Fourier hat f positive, compact-frequency quotient continuous with finite-measure second derivative, inverse h∈L¹. Stationarity gives E|Y−μ|≥(3/8)/||h||₁. Thus E F(Y−μ)≤−e^−μ(E|Y−μ|)²/4, using the negative part and E(Y−μ)=0. True short traces (66.1) remove logarithmic low modes o(1), so the negative contribution comes from long clocks. However the marked high-pass test uses h_new=g e^f, with ghat positive outside critical band; hhat_new(0)>0. It requires a distinct signed compensation after removing the point, not just self-covariance. For entire finite reduced periodic environment deletion of exactly ONE alias reveals the missing particle via difference η({y+N})−η({y}); therefore signed Campbell total variation equals ∫|g| at every N. Fixed local tests only can converge, never uniform whole-environment cancellation. Shifted lattice is concrete adverse to marked sign even with exact finite determinant identities. This clarifies why the successful isotropic diffusion covariance alone cannot finish full marked law.

Independent worker supplied proof and actual source linkage; mathematical audit/registry promotion pending. No new claim for frozen Sine₂, J₂ or Half.
