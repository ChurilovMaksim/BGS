# Singular curvature markers: a rank-edit obstruction and a collective expansion frontier

**Scope.** The positive-marker hypothesis below is deliberately stronger than the proved weak physical trace moments of the actual curvature logarithms. A weakly positive limit of signed markers alone does not provide positivity or trace-norm approximation. The obstruction is a general result about a proposed inference, not a proof of native survival or failure of BGS.

## 1. Sparse support of a positive singular marker

Let A_N(f) be the positive anti-Wick quantization, with A_N(1)=I, normalized trace tr_N A_N(f) converging to area(f). Let D_N≥0, tr_N D_N=1, and tr_N D_N A_N(f)→σ(f) for fixed continuous f, where σ is singular to area. For fixed ε>0 set P=1_{D_N>ε}. For any 0≤f≤1,

    tr_N P ≤ tr_N A_N(f)+ε^-1 tr_N(D_N A_N(1−f)).

Indeed split the trace into f and 1−f and use 0≤P≤I and P≤D_N/ε against the positive test matrices; commutativity is not needed. Singularity and regularity allow smooth f with area(f) arbitrarily small and σ(1−f) arbitrarily small. For fixed ε this proves tr_N P→0. By a diagonal choice of ε_N↓0, D_N=D_N^h+D_N^l with D_N^h supported on rank o(N) and 0≤D_N^l≤ε_N I. The same holds for finitely many markers by taking a common threshold. No rate follows solely from the weak singular limit.

## 2. Rank edit preserves side-flat vectors and finite marker Ward tests

In H_N⊗bar H_N of dimension d=N², define T=D_N^+⊗I−I⊗bar D_N^− for two such markers. T^h supported in the projection R=P_+⊗I ∨ I⊗bar P_- of rank o(d). For several fixed markers take R as the join, still rank o(d). For any unitary V of size d, let Q=I−R and choose a unitary completion W on QH of the polar part of QVQ (the left and right kernels have equal dimension). Put V'=I_R⊕W. Then

    ||V'−V||_{2,d} ≤ C sqrt(rank(R)/d).

Proof: RR difference squared unnormalized ≤4 rankR, each off-diagonal squared HS ≤rankR, and on Q the squared singular-value deficit Σ(1−s_j)²≤Σ(1−s_j²)=||RVQ||_F²≤rankR. Thus the sum ≤7 rankR. Each [T^h,V']=0 and ||[T,V']||_{2,d}≤4 ε_N by the low operator bound. For Ψ'=vec(V')/sqrt(d), both reduced states are exactly I_d/d, and Ψ' is o(1) from vec(V)/sqrt(d). Its measurement distribution for ANY POVM is within o(1) TV of the original, by pure-state trace distance; propagation under any contraction stays o(1) close, uniformly in time. Hence graph-avoidance tests uniform over sets, existing norm-o(1) bounded-generator Ward tests, and survival/angular-return tests in bounded norm are unchanged up to o(1). This does not preserve quantitative polynomial rates without a rate for rank(R)/d. It does not preserve the exact energy of unbounded markers outside those enforced in the construction.

This is a no-go for excluding arbitrary ensembles of side-flat graph-free witnesses from positivity and singularity of a fixed finite set of curvature markers. In combination with the already constructed logtime graph-free side-flat witnesses this explains why rejecting only the unedited random block-Haar models is insufficient. It does not construct an actual Heisenberg-time survivor.

## 3. Collective translates: an exact ordinary Weyl expansion identity

Let P be any one-copy projection, p=rank(P)/N, and P_w=W_w P W_w*, where the whole finite ordinary Weyl grid is averaged uniformly. Define m_z=tr_N(P W_z P W_z*)∈[0,p]. For X=Σ_z x_z W_z in the orthonormal normalized HS basis,

    E_w ||[P_w,X]||_{2,N}²=2 Σ_z (p−m_z)|x_z|².

The identity follows by expanding the squared commutator: both pure terms average to p||X||² since E_w P_w=p I; the mixed term equals tr_N(X* M(X)), M(X)=E_w P_w X P_w. Covariance under Weyl conjugation diagonalizes M in the Weyl basis, since the finite characters are distinct (all odd N, not only primes). Its eigenvalue on W_z is tr_N(W_z* P W_z P)=m_z using the conjugation character and trace cyclicity. This is a genuine second-moment expansion, stronger than the first moment E P_w=p I. If m_z≤(1−c)p outside a region S, collective commutator cost o(p) forces Σ_{z∉S}|x_z|²=o(1). No assumption is made that every rare projection enjoys such a gap. Monomial projections provide exact commuting traceless counterexamples to a purely first-moment assertion.

For actual routed marker orbit Ad(G_b)P the broad holonomy first-moment design supplies the averaged projector pI to very high accuracy, but does not identify this second-moment map, its gap, or the relevant Weyl eigenmodes. Exact deck covariance moves both marker and state at the changed base point, not just the marker on the same state. A further native collective expansion theorem with a quantitative cost commensurate with the true signed weak-filter insertion would be needed. No claim beyond this obstruction and exact test is made.

## 4. Independent evidence
The native phase worker supplied §§1–2 and the Ward worker §3. They are elementary finite-dimensional arguments with no claimed closing of Half, J₂, or Sine₂. The reconciliation reviewer was asked for independent analytic and adverse finite tests.

Independent reconciliation PASS on §§1–3 sparse-support and rank edit; explicit extension to signed D with tr_N(D_-)→0 (apply positive-part estimate, high negative rank ≤N tr_N(D_-)/ε). A growing family works if the union of high-rank supports remains o(N); this is not automatic. An arbitrary edit need not preserve exact S parity, exact block partition, exact traceless flags, or polynomial rates. Qualitative bounded tests survive uniformly. Adverse signed marker: D_N=N|g_x><g_x|/||g_x||²+(W(v_N)+W(v_N)*)/2, with a growing coprime clock frequency avoiding fixed bounded marks. Fixed AW traces of the last term tend to zero, hence weak singular positive δ_x limit, but bulk |D|>ε remains by finite-rank interlacing. Thus weak positive physical trace moments of the actual signed marker are strictly insufficient to infer sparse support.

A collective algebraic adverse example: on H=C^a⊗C^b (a=b=41^n), take G=A⊗B independently Haar on U(a)×U(b) and D=(a/r_a)P_A⊗I_B with r_a/a→0. All translated supports average to (r_a/a)I and the unitary frame is an exact one-copy 1-design, but the marker orbit generates only M_a⊗I_b, leaving a nontrivial local commutant I_a⊗M_b. On a paired Hilbert side, arbitrary unitaries acting on the untouched B factors commute with all orbit additive markers. It is not asserted this tensor model satisfies the actual BGS phase geometry or exact Bott constraints. Hence collective rank coverage and broad one-copy design alone cannot replace an actual expansion bound on the marker orbit.
