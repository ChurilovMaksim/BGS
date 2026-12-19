# Common-generator four-fibre colour insertion and its zero-charge Dirichlet part

Registered scope: **BGS-TRACE-923**.

[TRACE-922](physical_native_common_low_pocket.md) gives the independently audited reduction of the literal low pocket to a common microscopic generator. This is the subsequent exact colour identity, native one-step signed result and explicit insertion-derivative estimate. It is not a low-pocket sign theorem or a bound on the weighted visits of the negative subspace.

## Exact common-generator colour insertion

Let E=End(H_0) with normalized HS inner product and dimension N²; Tr_E is the ordinary trace of its operators. Put V_ξ=V_ξ(τ) in the TRACE-613 microscopic identifications, K_s=exp(isA/N), Y_ξ(s)=Ad_(K_s V_ξ). For the exact common contrast use γ=(3/4,−1/4,−1/4,−1/4):
    Δ_com(s)=N^−2 Σ_m w_0(m/N) Σ_ξ γ_ξ Tr_E(Y_ξ(s)^m).
Exactly Tr_E(Y_ξ(s)^m)=|Tr((K_s V_ξ)^m)|². On C[(Z/2)^2]⊗E the Walsh-conjugate transfer has convolution blocks Y^(k)=1/4 Σ_ξ (−1)^(ξ·k)Y_ξ; at every power Δ_com takes the sum of the internal E traces of its convolution blocks (k,0) for k≠0. There is also the following exact insertion identity.

For ξ≠0 set C_ξ=V_ξ V_0^*, D_ξ^deck=Ad_Cξ−I, D̃_ξ(s)=Ad_Ks D_ξ^deck Ad_Ks^−1. Then Y_ξ(s)−Y_0(s)=D̃_ξ(s)Y_0(s). If Q_ξ is the canonical squared-trace sum in this common local family, telescoping Y_ξ^j(Y_ξ−Y_0)Y_0^(m−1−j) and cycling gives
    Q_ξ(s)−Q_0(s)=N^−2 Σ_m w_0(m/N) Σ_{j=0}^{m−1} Tr_E(D̃_ξ(s) Y_0(s)^(m−j) Y_ξ(s)^j).       (1)
Thus Δ_com(s) is −1/4 the sum of (1). The product at the right of D̃ is a directed unitary power product, not a positive visitation operator.

If mathcal U is the exact sum of the four physical fibres at τ and f_ξ(x)=e(r_ξ·x) the corresponding half-section, exactly C_ξ=(W_(rξ)^* mathcal U W_(rξ) mathcal U^*)|_0. By TRACE-613 §2 (6) at one step and the ordinary Weyl product, C_ξ=Op(c_ξ)+O_op(N^−1), c_ξ=bar f_ξ (f_ξ∘T), T=F_τ^−1 on the double cover. The product is 1-periodic, smooth, |c_ξ|=1. Its homotopy winding is d_ξ=(S^T−I)r_ξ: the actual Hamiltonian time map is isotopic to identity and T is equivariantly homotopic to S. In these conventions r=(1/2,0),(0,1/2),(1/2,1/2) give d=(1,2),(1,1),(2,3) respectively. No approximation in the fixed coupling is used for winding.

## Exact low-Weyl portion of the common contrast

Let P_R project E onto the ordinary Weyls of centred |v|_∞≤R<N/2, so rank=(2floor R+1)². Because the fixed smooth c_ξ has summable Fourier coefficients with the indicated weight, the exact commutator sine multiplier and triangle per output shift yield ||(Ad_Cξ−I)P_R||_(E→E) ≤ C (R+1)/N. Indeed ||(Ad_C−I)X||_2=||[C,X]||_2, and commutation by W_w in the input P_R has multiplier ≤C |w|(R+1)/N on its shifted orthonormal basis even with exact finite alias phases. Multiply by the ℓ¹ coefficients of c_ξ; the O_op(N^−1) replacement costs at most 2C/N. Thus ||D_ξ^deck P_R||_(S_1(E))≤C(R+1)^3/N by the displayed rank.

Insert P_R(s)=Ad_Ks P_R Ad_Ks^−1 on the right of D̃_ξ(s) in (1), equivalently insert the fixed P_R before applying the common kick Ad_Ks. The trace absolute per (m,j) is bounded by the same trace norm, uniformly in all real s by unitary conjugacy. Hence the full low-Weyl insertion portion of the contrast is O((R+1)^3/N), because N^−2 Σ_m |w_0|m=O(1) (m∼N, O(N) clocks). This is o(1) for R=o(N^(1/3)), preserved by smoothing of bounded L¹ in s. Uniform all-s is not asserted for a fixed P_R after, rather than before, the common kick. This is one exact additive insertion, not a restriction on all history labels.

## Signed native obstruction: exactly zero common generator charge

On the 41 tower A has simple spectrum (FM-008). Let P_A project E onto the span of its N orthogonal one-state projections, i.e. onto ker ad_A. This is the exact zero common coupling charge; Ad_Ks acts identically there. In the A eigenbasis P_A D̃_ξ(s)P_A=P_A D_ξ^deck P_A is, at every real s, the doubly stochastic matrix (|(C_ξ)_ij|²) minus identity. For x in the HS-orthonormal basis √N E_ii,
    Re ⟨x,P_A D_ξ^deck P_A x⟩=−(1/2) Σ_(i,j)|(C_ξ)_ij|² |x_i−x_j|²,               (2)
using row and column sums one. Moreover for some ε_ξ>0 independent of large N,
    Tr_E(P_A D_ξ^deck P_A)=Σ_i |(C_ξ)_ii|²−N ≤−ε_ξ N.                           (3)
The diagonal projection commutes with and is fixed by all Ad_exp(iNtA). Hence its normalized HS square is bounded by || T_*^−1 ∫_0^(T_*) Ad_exp(iNtA)(C_ξ) dt ||_(2,N)² for any fixed T_*>0. Ordinary fixed-time Hamiltonian Egorov (same commutator estimate as TRACE-613 §2, here without metaplectic steps), fixed c_ξ and normalized trace calculus give limit || T_*^−1 ∫ c_ξ∘Φ_g^(t/(2π)) dt ||_(L²(area))². This is strictly less than 1.

To see the strictness, use the actual ordinary symbol (5.2) of odd_trace_and_algebraic_rigidity.md. On q=1/28±1/140, cos14πq=±sin(π/10) with plus at the left. The horizontal correction r(q)(.1+.01 sin2πq) is between 0 and .11×2(1−cos14πq), the vertical term has modulus ≤.04, and the scalar is −.1. The left endpoint is >.16 and the right <−.06 for every p. On the whole strip, |r′|≤32π and |r|≤4, so ∂_q g≤−14π cos(π/10)+.12×32π+.08π<−29. The zero level is therefore one smooth periodic vertical graph q=q(p) within the strip. Its Hamiltonian flow has nonzero vertical speed, and the closed orbit winds once in p. The degree of c_ξ along that orbit equals the nonzero integer (d_ξ)_p; c_ξ is not constant along the flow. Some point has nonzero flow derivative, hence strict time-average Jensen there and on a positive-area open set by continuity. This proves (3) with a fixed positive margin; use the least margin for all three ξ. No simplicity of the physical U is used.

The Hermitian part of the compression in (2) has eigenvalues in [−2,0] and ordinary trace ≤−ε_ξ N, hence cN uniformly negative eigenvalues. The corresponding statement persists on ker(ad_A)∩ran(P_R)^⊥ for R=o(√N): loss of at most rank(P_R)=o(N) dimensions removes at most 2 rank(P_R) from the negative trace mass. This is an actual high-Weyl, exactly zero-generator-charge obstruction, not a retuned comparator.

## Exactly where it enters, and what remains

Expanding I=P_A+(I−P_A) on both sides of D̃ in (1) gives four additive insertion terms. The two-zero term is exactly
    N^−2 Σ_m w_0 Σ_{j<m} Tr_E((P_A D_ξ^deck P_A) Y_0(s)^(m−j)Y_ξ(s)^j),
with overall −1/4 in the distinguished contrast. The deck Dirichlet form is independent of s here; the actual directed transfer tested against it carries all clock and s dependence. Neither the negative eigenvalue count nor (3) estimates these weighted visits or gives this scalar term a sign. Moreover the low pass of TRACE-922 selects a small *sum* of coupling charges over a whole trajectory, not the exact zero generator eigenspace at each time. The estimates above do not prove order-one low-pocket or whole-contrast cancellation.


## Fixed-dimensional smooth zero-charge modes leave after a physical return

For the distinguished zero fibre U_0(t)=exp(iNtA)M, P_A Ad_(U_0(t))P_A=P_A Ad_M P_A exactly, as the kick is diagonal in A. Consider any fixed degree D and mean-zero real or complex polynomials f of degree ≤D, with the finite-dimensional area L² norm of f(g). On f(A) the displayed compression and its adjoint have operator norm at most 1−c_D in the large-N limit, with some c_D>0. To prove this, bound the diagonal projection after Ad_M^±1 by the same fixed Hamiltonian-time average under Ad_exp(iNtA) as above. Exact metaplectic covariance and fixed-time Egorov give limit bounded by || T_*^−1∫ f(g∘S/L)∘Φ_g^(t/(2π)) dt ||_L². Its norm is strictly smaller than ||f(g)|| for each nonzero centred f: {g,f(g∘S/L)}=f′(g∘S/L){g,g∘S/L} cannot vanish identically. An exact Fourier witness for the last bracket is output (35,±37). The actual ordinary g has nonzero (9,0) q-only mode and (8,±1) sideband; S^T(9,0)=(27,36), L^T(9,0)=(27,−36), and no other g support image attains that ±36 p coordinate (sidebands reach only ±35). The output pair (8,±1),(27,±36) is therefore unique and has determinant ±261. Analyticity and nonconstant f prove the claim. Compactness of the fixed degree unit sphere and uniform finite-dimensional Egorov transfer give the fixed positive margin. This does not control growing-degree functions, all rough A-diagonal vectors, or any physical weighted visit.

## Signed first-order branch drift and an O(J^−1) actual marked visit bound

In the repo convention W_vW_u=e^(−πi[v,u]/N)W_(v+u), and canonical {a,b}=a_q b_p−a_p b_q, one has
    [Op(g),Op(c)]=(i/(2πN)) Op({g,c})+O_op(N^−2)
for fixed smooth symbols. This follows by the exact commutator sine and fixed weighted Fourier bounds. We need the O(N^−2), rather than merely O(N^−1), accuracy of C's symbol before taking this commutator. TRACE-613 one-step Egorov gives Ad_mathcalU(W_r)=Op(f∘T)+O_op(N^−2). Left product by W_(−r) is exactly Op(c_(ξ,N)), where
    c_(ξ,N)(x)=bar f(x) (f∘T)(x+(-r₂,r₁)/(2N));
this follows by the exact Fourier multiplier e^((π i/N)[r,v]). In particular c_(ξ,N)=c_ξ+O_(fixed C^k)(N^−1). If locally c_ξ=e^(2πiφ_ξ) in turns, D^A_ξ=C_ξ^* A C_ξ−A then satisfies
    N D^A_ξ = Op((i/(2π))bar c_ξ {g,c_ξ})+O_op(N^−1)
             = Op(X_g φ_ξ)+O_op(N^−1),   X_g=(∂_p g,−∂_q g).
The first equality uses C^*[A,C] and the first-order product; the second is exact at symbol level, even though a global real lift φ need not exist.

Choose any nonzero nonnegative ψ smooth with compact support in a sufficiently small fixed interval about the zero level, and define χ=ψ(g) on the single decreasing-q vertical branch strip used above, zero outside. This is smooth because g at the two q boundaries lies strictly outside ψ's support, and {g,χ}=0. Its Weyl quantization is the branch mark B; if exact positivity is desired replace ψ by a square and B by Op(sqrt χ)^*Op(sqrt χ), preserving the principal symbol. Normalized trace calculus and the displayed operator identity give the signed result
    lim_N N tr_N(B (C_ξ^* A C_ξ−A)) = ∫ χ X_g φ_ξ dqdp = (d_ξ)_p ∫ψ(e)de >0.         (4)
Coarea here is explicit: at each e the unique graph q_e(p) in the branch has Jacobian (−g_q)^−1 and X_g p=−g_q>0. Then X_g φ_ξ/(−g_q)=d/dp φ_ξ(q_e(p),p), whose integral in p is the winding integer (d_ξ)_p. The sign flips for C_ξ A C_ξ^*−A. For a monomial c=e(d·x) the sign independently agrees with the exact Weyl translation g(x+(-d_p,d_q)/N). Opposite components would cancel the total unmarked integral; the branch support is essential. This is a true positive semiclassical branch observable, not an exact branch projector inside ker ad_A. Its bracket with g vanishes classically but that does not bound tunnelling denominators or justify a pinched finite projector.

The insertion derivative in (1) is exact and leads to a genuine clock-weighted visit bound. Set C_s=K_s C_ξ K_s^*, D_s^A=K_s D_ξ^A K_s^*. Then
    ∂_s D̃_ξ(s)=(i/N) Ad_(C_s) ad_(D_s^A).
This follows either by differentiating K_s conjugacy on E or by the exact identity [ad_A,Ad_(C_s)]=Ad_(C_s) ad_(C_s^* A C_s−A). For a bounded fixed branch mark B, let L_B be left multiplication on E, and insert it before the incoming ad_(D_s^A), i.e. (i/N)Ad_(C_s)L_B ad_(D_s^A). The unmarked explicit derivative has B=I. Set W_a=K_s V_a, Q=W_0^(m−j) W_ξ^j. The exact ordinary HS trace of the marked operator without i/N, followed by Ad_Q, is
    Tr(C_s B D_s^A Q) overline(Tr(C_s Q)) − Tr(C_s B Q) overline(Tr(C_s D_s^A Q)).       (5)
Indeed the trace on E of X↦LXR is Tr(L)Tr(R); D_s^A is Hermitian. Its insertion is on a single side, so opposite branches are not double counted. If one cancels the leading Ad_(C_s) and omits the physical visit transfer entirely, the one-step trace of L_B ad_(D_s^A) divided by N² is tr_N(BD_s^A) (because Tr D_s^A=0), i.e. the scale of (4). The actual visit (5) need not have that sign.

For fixed j, cyclically put each normalized trace of (5) in the form tr_N(R W_0^(m−j)) with R independent of m. The W_0 actual length-J scalar time frame in TRACE-918, applied to each factor and summed by Cauchy, bounds the weighted m-sum of their absolute products by C(N/J)||B||op||D_s^A||op=O(J^−1). There are O(N) j; N^−2 in (1) exactly cancels the two ordinary trace normalization factors, and the derivative supplies 1/N. Consequently the entire marked or unmarked explicit deck-insertion derivative in the true common clock sum is O(J^−1), uniformly whenever τ+s/N² lies in the compact real frame interval. This bound does not include derivatives of Y_0^(m−j) and Y_ξ^j in (1), and is not a sign statement for (5) or the full contrast.
