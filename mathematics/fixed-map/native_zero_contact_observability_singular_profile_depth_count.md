# Actual zero-contact powers: exact singular-value step and growing lower count of genuinely deep resonances

**Stable claim:** BGS-TRACE-1206

Q=Ad U_N on scalar-free matrix Hilbert space H, dim D=N²−1; P centered split equality, rank r=N−1; R=I−P. Actual zero-contact compression C=R Q R restricted to R, dimension d=D−r=N²−N. N=41^n original τ=10^−80. Use independently audited every-fixed-power affine high-input mixing, quantitative every-fixed-lag TRACE1195 with zero translations. This strengthens total log-depth determinant bound into a genuine **global** metric count of >N roots of C deep on scale √log N/N. It does not control joint angular-radial critical count near 1 or evaluate canonical V_N.

## 1. Exact observability subspace and singular-value step

For integer m≥1 with m r≤d, put P_j=Q^−j P Q^j, R_j=I−P_j for 0≤j≤m. Define ε_m=max_{1≤h≤m}||P Q^hP||; negative h same by adjoint. Then ||P_iP_j||≤ε_m for i≠j. The analysis/synthesis frame J:⊕_{j=0}^m ran P_j→H, J(v_0,…,v_m)=Σ_j v_j, has Gram J*J with identity diagonal blocks and offdiagonal op norm≤ε_m. Block Schur gives ||J*J−I||≤m ε_m. If m ε_m<1, S=Σ_j ran P_j has dimension (m+1)r and every x∈S has unique decomposition x=Σ v_j with Σ||v_j||²≤(1−m ε_m)^−1||x||².

Exact product extended to whole H:
    R Q R Q … Q R (m factors Q)=Q^m R_m R_{m−1}⋯R_0.
On R this is C^m. For x∈S^⊥, every P_j x=0, hence product of R_j fixes x, and C^m x=Q^m x is an isometry. This subspace lies in R and has dimension D−(m+1)r=d−mr.

Put K=R_m⋯R_0. For each v_j∈ran P_j, telescope R_{j−1}⋯R_0−I:
 ||R_{j−1}⋯R_0 v_j−v_j|| ≤Σ_{k<j}||P_k v_j||≤j ε_m||v_j||.
Subsequent factor R_j kills v_j, and all remaining factors contractions, so ||K v_j||≤j ε_m||v_j|| (for j=0, exactly zero). For x∈S∩R (dim mr), its frame decomposition and Cauchy imply
 ||C^m x||≤ ε_m (Σ_{j=0}^m j²)^{1/2}(1−m ε_m)^−1/2 ||x||
            =:η_m ||x||.                                 (1)
If η_m<1, minmax of singular values yields exact step profile: top d−mr singular values of C^m equal 1 (isometry on that dimensional subspace and overall contraction), remaining mr singular values ≤η_m (restriction bound on orthogonal companion S∩R). Equality vector norm under a contraction implies C^{*m}C^m x=x, so no mixing issue between these subspaces; minmax suffices. No normality of C, no eigenvector orthogonality assumed.

Equivalent trace/observability defect:
 I_R−C^{*m}C^m has exactly d−mr zero eigenvalues and mr eigenvalues in [1−η_m²,1], hence trace in [mr(1−η_m²),mr], explicitly captures the maximal rank mr observability defect. This is stronger than one-step rank defect or total determinant alone.

## 2. Genuine global number of nonshallow eigenvalues by multiplicative Weyl inequality

Let roots λ_i(C) repeated algebraically and ordered decreasing modulus. The top k product of |λ_i|^m does not exceed top k singular-value product of C^m: take kth exterior power; spectral radius≤operator norm, products are respective eigenvalue/singular-value products even for nonnormal C. With (1), for k>d−mr,
   ∏_{i≤k}|λ_i|^m ≤ η_m^{k−(d−mr)}.
Define K(t)=#{i: |λ_i|≥e^−t}, t>0. If K(t)>d−mr, lower bound the same product by exp(−m t K(t)), then
   (K(t)−(d−mr)) log(1/η_m) ≤ m t K(t) ≤ m t d.
If K(t)≤d−mr inequality below trivial. Therefore exact general count
   K(t) ≤ d−mr + m t d / log(1/η_m),                     (2)
for any η_m∈(0,1) upper bound on last mr singular values. If actual η_m=0 replace by any small positive upper bound (native C has no zero roots anyway). For t=c r log(1/η_m)/d with fixed 0<c<1, at least (1−c)mr roots have strictly larger logarithmic depth −log|λ|>t. This is a quantified number of roots at nonzero metric depth, not only the mean/log determinant. In particular at t=A H/N² with H~log N from critical profile, at least mr−O_A(m H/log(1/η_m)) roots lie outside that shallow global shell. This does not distinguish angular centers.

## 3. Literal tower consequence using audited fixed-lag polynomial rate

P is the pure escaping centered zero affine coset with all nonzero physical centered Weyl labels of norm≥c√N, by TRACE1181/1195. For every fixed positive integer h, TRACE1195 quantitative all-fixed-lag high input theorem with zero center translations and any fixed β<1/2 gives ||P Q^h P||≤C_h N^−κ_h for κ_h>0. Thus for each fixed integer m, ε_m≤C_m N^−κ_m, and eventually η_m≤exp(−√log N). By diagonalization choose a nondecreasing integer m_N→∞ as slowly as needed with m_N≤sqrt N and η_{m_N}≤exp(−√log N), m_N ε_{m_N}<1/2, for all sufficiently large N. Construct increasing thresholds at each m from the fixed m bounds; no rate in m asserted. This is legitimate diagonal selection, not substituting a growing lag into fixed theorem. Put η^*=exp(−√log N) in (2). Since r/d=1/N exactly,
   # {λ(C_N): −log|λ| > (1/2)√log N/N } ≥ (1/2) m_N (N−1).  (3)
For radial depth 1−|λ|, threshold 1−exp(−√log N/(2N))~√log N/(2N), so these are genuinely much deeper than the critical H/N² scale. Also for each fixed A,
   # {−log|λ| > A H/N²} ≥ (1−o(1))m_N(N−1).
This is an unbounded multiple of N deep interior resonances, not merely one/few roots absorbing the determinant deficit. Total log depth ≥r sqrt(log N) also follows (det product), weaker than direct one-step determinant if its exponent better. Important: m_N is slowly growing, potentially extremely slow; (3) still only removes o(N²/H) roots from the total N²−N pool if m_N is taken small. It therefore cannot alone exclude critical K~N²/H shallow roots near 1 proposed in joint Cauchy profile. No native critical η or full BGS conclusion.

## 4. Optional exact long-block observability factorization (scope)

For arbitrary m without near-orthogonality, on whole H let A x=(P_j x)_{j=0}^m, and G=A A* block Gram with diagonal identity. Define lower triangular block L by L_{jk}=P_j|ran P_k for j>k, zero else. Sequential complement projections produce x_{−1}=x, v_j=P_j x_{j−1}, x_j=x_{j−1}−v_j; thus A x=(I+L)v and exact energy identity ||x||²−||Kx||²=Σ_j||v_j||². Consequently
    I−K*K = A*(I+L)^−*(I+L)^−1 A.
Here G=I+L+L*, positive; Re(I+L)=(I+G)/2≥I/2, so inverse norm≤2 (also invertible as finite unit lower triangular). This identity explains precisely the obstruction to extending (1) when observation subspaces revisit: controlling only total determinant or spectral-discrepancy rank is not enough to bound long triangular Gram/overlap. A dyadic triangular block partition gives ||L||≤ceil(log₂(m+1))||G|| (sum mutually orthogonal offdiagonal rectangles per scale, each compression norm≤||G||), hence energy defect≥A*A/[1+ceil(log₂(m+1))||G||]². This is exact but not enough to reach angular critical count without much stronger long overlap data. No additional unconditional claim from this optional formula.

Independent audit requested: verify singular-value exact step on R, Weyl multiplicative count normalization and diagonal selection using quantitative fixed h (no h-growing extrapolation), distinction critical joint angular count vs global deep-root count.
