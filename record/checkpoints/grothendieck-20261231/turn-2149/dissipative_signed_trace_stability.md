# Dimension-free dissipative comparison for signed trace insertions

**General result; native application.** The fundamental-mechanism worker discovered the dissipative improvement, and two independent workers supplied analytic proofs and finite controls. This improves the previously registered TRACE2620 short-block estimate. It is not a claim that the full signed trace vanishes.

Let a finite-dimensional Hilbert space have arbitrary contractions K_j. Insert positive filters R_i=I−θ_i C_i at arbitrarily many prescribed stages in a chronological product, 0≤C_i≤I, 0≤θ_i≤1, with no commutation hypothesis. Compare original (identity at all filter slots) and modified product. Fix a terminal unitary S (more generally a contraction). At filter i let X_i be the original prefix product (from the right, chronological), Y_i the modified prefix, and A_i the corresponding original suffix including S. All are actual unnormalized Frobenius matrices. Put

    D_f=Σ_i θ_i ||C_i^{1/2}X_i||_F²,
    D_r=Σ_i θ_i ||C_i^{1/2}A_i*||_F².

**Theorem.** The signed trace difference of the original and modified products has modulus ≤2√(D_f D_r). This is uniform in the number of inserted stages. Moreover Σ_i θ_i ||C_i^{1/2}Y_i||_F²≤4 D_f.

Proof: write E=Y−X. At any identical contraction stage error cannot increase in Frobenius norm. At a filter stage original X unchanged and E'=R_i E−θ_i C_i X. Diagonalize C_i and apply the scalar convexity inequality |q e−(1−q)x|²≤q|e|²+(1−q)|x|², q=1−θ_i c∈[0,1], separately to every row in that basis. Hence

    ||E'||_F² + θ_i||C_i^{1/2}E||_F²
      ≤ ||E||_F² + θ_i||C_i^{1/2}X||_F².

Starting error zero, sum over all stages: Σ θ_i||C_i^{1/2}E||²≤D_f. Triangle squared gives weighted Y-energy ≤2(D_f+D_f)=4D_f. Chronological exact product telescoping uses all earlier filters modified and all later filters original. The i-th trace difference is Tr A_i(θ_i C_i)Y_i. HS CS bounds the sum by √(D_r Σθ_i||C_i^{1/2}Y_i||²)≤2√(D_rD_f). All constants dimension-free. No assertion that inserting a positive contraction decreases a nonnormal product's survival pointwise: K=[[0,1],[0,0]], C=[[.5,−.4],[−.4,.5]], θ=.4 gives K²=0 but ||(RKR)²||_F=.1703936>0.

## Native long weak soft block

Use the literal K and swap S of TRACE2619–2620, C=I−R_P, R_θ=I−θ C, L_θ=R_θ K R_θ. For h=a+ℓ+b, apply the theorem with two filters per step in a block of length ℓ. Define d_t(C)=||C^{1/2}K^t||_F², d_t^*(C)=||C^{1/2}(K*)^t||_F². Then

    |Tr S K^h−Tr S K^a L_θ^ℓ K^b|
    ≤4 θ sqrt[(Σ_{t=a}^{a+ℓ}d_t^*(C))(Σ_{t=b}^{b+ℓ}d_t(C))].

Indeed at the two filter slots in a step the old prefix/suffix counts are adjacent times, each date counted at most twice. For variable C_j,θ_j use the corresponding weighted adjacent-date sums, including multiplicity exactly as theorem. S can be absorbed as a right unitary in reverse Frobenius costs; commutation is needed for placement averaging of block, not the abstract fixed-place inequality.

Retain c_* and soft-core hypotheses exactly from TRACE2619 eqs.1,6 and TRACE2620 corresponding defect-sum estimate. On central macroscopic dates actual unnormalized D,D*≤C N^{2−c_*}polylog. For ℓ=o(N) the placement average as TRACE2620 gives signed cost O(θ ℓ N^{1−c_*}polylog), improving previous ℓ^{5/2}. For ℓ≍N and a,b≍N choose θ=N^{−1+c_*/2}: signed cost O(N^{1−c_*/2}polylog)=o(N) while cumulative strength θℓ≍N^{c_*/2}→∞. Thus **long weak filtering** can be inserted at Heisenberg scale without changing the normalized signed trace in the original compact cone. At each filtered stage lost norm²≥θ_i||C_i^{1/2}Y||² since C_i²≤C_i, so surviving modified trajectories have bounded total weighted deficit (for a normalized input). This is not a hard full-block replacement; neither implies signed cancellation nor automatically captures the true pair sector.

## Curvature penalty interface and current exponent barrier

For native synchronized holonomies B_b, B_c, the small commutator log yields additive curvature T=log([B_b,B_c])/i and quadratic form bound ||Tψ||²≤C(||(B_b−I)ψ||²+||(B_c−I)ψ||²). To see it, telescope the four unitary factors for the commutator defect, express inverse defects by the direct ones, and use spectral comparison of log to unitary difference inside the uniform small arc. For det(b,c)/N=δ=N^−α, let curvature D=T/(2πδ) of operator norm O(N^η). Positive contraction C_D=D²/M² with M≥||D||≤C N^η has original trajectory energy cost ≤N^{2−c_*+2(α−η)}polylog (assuming the existing actual B_b,B_c HS bounds on chosen labels, as in TRACE2619). For α=η+γ, 0<γ<c*/4, θ=N^{−1+c*/2−2γ} gives o(N) signed cost and diverging normalized filtering strength. But the effective unnormalized O(1)-curvature strength is θN/M²=N^{c*/2−2α}; in general possible positivity exponents are only certified if α<c*/2 (optimally tuning θ), and the available η bound is not known <c*/2. In particular c_* from the character ladder can be very small (of order τ²), whereas current holonomy norm inflation is O(τ). A normalizing large operator bound does not impose an O(1) observable constraint. Need new normalized trace/local energy control of commutator log or stronger c_*; no combination claim yet.

## Independent controls

First independent worker 800 random nonnormal parity-preserving K, noncommuting PSD C_j, variable θ_j, ℓ=1,2,5,21, n=2,3,7,12; all stage energy and signed trace telescopes passed, maximum variable bound ratio .9923 vs √8 for their slightly weaker completion-square bound. Second worker 240 random matrix cases and arbitrary S, n=2,3,5,11, varied placements and θ≤.5: Y/X stage energy ratio1.009682, trace ratio .894232 vs conservative factor12. Third worker 720 random complex nonnormal contractions with S arbitrary, dimensions2…20, θ=10^-8…1, 10614 scalar convex stage tests max residual8.33e−17, error sum ratio≤.7934, trace/cap(4θ√D*D)≤.3875. Independent 720 time-varying stages incl zero different weights, bound ratio .4823. Wrong normalized-Frobenius factor (dimension omitted) rejected; exact d=64,K=I,C=I,S=I,θ=10^-6,ℓ=1 gives wrong cap violation ≈16. These reported finite checks complement the abstract algebra proof; native premise is trace-defect estimates from existing registered claims, not numerical extrapolation.

## Full mixed-word penalty excludes natural graph-free block-Haar witnesses without δ loss

In grouping (14)|(23) put d=N², F_l=G_l⊗bar G_{−l}, actual mixed balanced action A=E_l Ad F_l as in TRACE2619 (with the verified exact dual/dictionary). TRACE2619 supplies unnormalized ||A||_F≤C N^{1−c_*/2}. For any orthogonal partition P_j of E, r_j=rankP_j>0, J=#blocks, choose independent Haar block unitary V=⊕V_j, ψ_V=vec(V)/√d. Exact Haar covariance is

    Σ=E|ψ_V><ψ_V| = d^-1 Σ_j (P_j⊗bar P_j)/r_j,
    Tr Σ²=J/d².

Therefore |E_V⟨Aψ_V,ψ_V⟩|=|Tr AΣ|≤||A||_F √J/d. This applies to any A, no separate Choi calculation needed. For the graph-free construction J=O(N^.01) so the bound is O(N^−1+.005−c*/2)=o(1). The actual positive filter C_lazy=I−(I+Re A)/2 thus has mean defect 1/2−o(1). Changing one unitary block rank r alters this quadratic statistic by O(√(r/d)) by a direct vector bound; alternatively for A=E AdF use trace rank expansion of Re tr(V*F V F*) to obtain the stronger O(r/d) bound, since all factors unitary. Then bounded differences sum O(max r_j/d)→0 polynomially by the same-cell construction, so with high probability the SAME graph-free exact-flat logarithmic-time survivor witnesses have constant defect to this full mixed-label filter. If condition on an event of Haar probability bounded below, the covariance density remains dominated by Σ divided by that probability for positive tests. Long weak filtering inserts C_lazy across Θ(N) central dates at cumulative θℓ→∞ and o(N) signed cost, by existing TRACE2619 defect estimates and theorem above. This is stronger for the constructed family than normalized additive curvature (no tiny δ loss). It is NOT a uniform lower bound on all graph-free states, nor a proof that actual near-survivors remain in the random block-Haar family. Restricting arbitrary low-rank near-peripheral modes to paired structure is still necessary.

Relay §22.2 also supplies a direct trajectory quadratic-energy bridge for all polynomial labels: at each central date use actual sharp trajectory segment of length 2k, k=C logN, start X_{t−k}; local squared loss Δ and truncation ν give ||(B_b−I)X_t||²≤C[kΔ+kν||X_start||²+|b|²λ^−2k||X_start||²]. Sum over dates: each actual loss counted O(k) times, leaving O(k²D+negligible). Same reverse. Any bounded-length or polylog word of synchronized gates then costs only its squared length, by telescoping on fixed input. Thus arbitrary probability averages C_word=E(W−I)*(W−I)/4≤I can also be inserted as weak long varying penalties under the same signed bound, with polylog adjustment of θ. This yields genuine macro group-commutation penalty constraints, not automatically rescaled curvature constraints.
