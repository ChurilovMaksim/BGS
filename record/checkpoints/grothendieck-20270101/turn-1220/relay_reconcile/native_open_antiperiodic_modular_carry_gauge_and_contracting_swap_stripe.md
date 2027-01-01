# Exact modular endpoint carry gauge and a contractive swap-stripe open anti-periodic fold

**Scope.** This is an independent sharpening of the operator identity `native_relay_open_antiperiodic_inner_difference_fold_and_marked_Gram_reshuffle.md` SHA22af4cfdc9d1ad1ab50389951177316ad37e97ca7d7c6739e54bbb07e6fd764a, using its literal relay conventions and exact small cut premise (user relay SHA285e599…). Does not identify different deck-zero ordinary conventions absent their separate coordinate check, nor prove an actual pressure gap/Half/J₂/BGS. The broad modular aperture P is not changed. The new physical comparison averages actual two dressed half-adjoint blocks with an explicit same-sign (not conjugation) endpoint carry correction. A contractive Schur multiplier supported on a swap-centered stripe gives exact open equality after cut, now includes the entire swap diagonal of the broad modular aperture, not just ordinary interior endpoints.

## 1. Exact endpoint-dependent deck carries

For a pair endpoint b=(d₀,d₁) of raw centered ordinary representatives define r_b^res=d₁−d₀ (not reduced), and let u_b∈Z² be the unique small modular difference representative whenever b∈P. Thus `r_b^res=u_b+N c_b` with c_b∈Z² bounded (coordinate carries), and actual broad P means max|u₁±u₂/√2|≤4096τN, so r(u_b)=|u₁|+√2|u₂|≤8192τN. Let S_swap be exchange of the two adjoint tapes. Then u_{S_swap b}=−u_b exactly, since both unique small lifts, and c_{S_swap b}=−c_b. Define the diagonal pair unitary D_c(θ)|b⟩=e(−θ·c_b)|b⟩ on P (arbitrary unit extension elsewhere). On the anti-twist finite group this is well-defined modulo integer lifts.

The native pair open windings k₀,k₁ and path innovation f_t=v_{1,t}−v_{0,t} have exact ordinary-difference identity

    k₁−k₀ = k' + S^h c_b − c_a,
    k'=[S^h u_b+Σ_{t=0}^{h−1} S^{h−1−t} f_t−u_a]/N ∈ Z²,

for initial pair b and final pair a. The product of actual two dressed half blocks at θ and R^hθ, with R^hθ≡−θ on the compatible group, assigns phase e(θ·(k₀−k₁)). Since e(−θ·S^h c_b)=e(+θ·c_b) on this group, this phase equals e(−θ·k')e(θ·(c_b+c_a)). Exactly therefore the **same-sign** left and right correction

    M̃_h = E_{θ∈Θ^-} D_c(θ) [ Q̂_h(θ)⊗Q̂_h(R^hθ) ] D_c(θ)

cancels the endpoint carries. Do not write D* on one shore: that would retain a generally incorrect factor e(2θ·c_b). The cut pairing now retains precisely k'∈(S^h+I)Z², independently of large ordinary differences and endpoint carries. No additional unproved physical inner conjugacy is used: D_c is a finite coordinate gauge, norm one.

## 2. Open identity on a broad swap stripe

Let a,b∈P and require only `r(u_a+u_b)≤ 600τN`, rather than the two ordinary endpoints individually near origin. This includes every a=S_swap b in P. For a selected pair cut path k'=(S^h+I)ℓ, build integer lifts r₀=u_b−Nℓ and r_{t+1}=Sr_t+f_t. Then r_h=u_a+Nℓ, r_h+r₀=u_a+u_b. The anti-periodic bounded Green solution r_t^0 for f extended with f_{t+h}=−f_t has r(r_t^0)≤2800τN/(1−λ^-1)<3400τN. The affine correction S^t(S^h+I)^−1(u_a+u_b) has adapted norm at most r(u_a+u_b)≤600τN. Consequently r(r_t)≤4000τN<4096τN at every t. These integer lifts satisfy the actual broad P modular aperture (since its norm is bounded by r). At both endpoints actual u_a,u_b lie in r≤8192τN, whereas r_t≤4000τN; a nonzero Nℓ has r≥N, impossible; hence ℓ=0. Conversely every cut P-compressed pair path has unique small modular lifts at all dates with r≤8192τN. The recurrence modulo N is exact integer recurrence since any lattice discrepancy has bound ((1+λ)8192+2800)τN<N. Thus k'=0, selected. The coefficient is identical to K^h at these entries, where K=P(Q(0)⊗Q(0))P. This is once-counted equality for individual complete cut coefficients, no exponential path counting.

## 3. Contractive positive-definite stripe multiplier

Choose B⊂Z_N² consisting of integer points in a sufficiently small centered box with r-radius ≤300τN, including 0. For finite N before the aperture grows this may simply be {0}; no issue. Put `f(v)=|B∩(B+v)|/|B|` on Z_N². Then f(0)=1, f real even and positive definite, f(v)=Σ_χ p_χχ(v) with p_χ≥0, Σp_χ=1 (normalized finite Fourier square of 1_B). Its support lies in B−B, hence in r≤600τN when using unique centered representatives. For endpoints a,b∈P their sum u_a+u_b has norm≤16384τN, tiny compared to N, so membership in the support modulo N implies the exact small norm condition of §2 (no hidden wrap).

Define on P pair tape the swap-stripe map Ξ(A)_{a,b}=f(u_a+u_b) A_{a,b}. For diagonal unitary Z_χ(a)=χ(u_a), we have the exact finite identity

    Ξ(A)=Σ_χ p_χ Z_χ A Z_χ,

because both arguments have same sign; equivalently after multiplying by S_swap, the ordinary Schur channel on A S_swap uses kernel f(u_a−u_b) and is an average of unitary conjugations. Thus Ξ is contractive in EVERY Schatten norm including op and trace, despite not itself a CP map before the swap; no loss scaling with number of endpoints. On the full swap diagonal f(0)=1, so Tr(S_swap Ξ(A))=Tr(S_swap A). This is an exact finite closed-readout preservation.

By §2 the cut equality holds for all entries of Ξ(P M̃_h P) and Ξ(K^h), and equality is zero outside support. Restore uncut blocks: pair cut products and K^h differ in op norm by O(h exp(−cτN)) through unitary/compression telescope, with D_c norm one and exact polarization no root count; apply Ξ op contraction.

    || Ξ(P M̃_h P) − Ξ(K^h) ||_op ≤ C h exp(−cτN).

Trace-norm version follows with ambient rank ≤N^4 if desired; still exp-small. The broad modular P is unchanged at every intermediate time. This gives a genuine open matrix comparison on a positive-definite swap-centered stripe, and includes the entire signed swap trace without restricting visits to the inner aperture. It cannot remove the multiplier Ξ or infer a broad operator gap. The corrected average is not an unqualified Gram reshuffle; each additional carry phase is a bounded finite integer character, so the exact marked-Gram realignment uses phase-modulated Γ_k as in the marked source, with finite shifted character set. Whether scalar UNI controls that actual global physical synthesis remains open.
