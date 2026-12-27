# Literal top-clock Weyl echoes: exact suppression of earlier cross sources and the remaining endpoint joining

Registered scope: **BGS-TRACE-952**.

Set p=41, N=p^n, T=5N/41, fixed τ=10^−80, U=KM, K=e^(iNτ A_N), now all at the original zero character. Let m=jT (in particular j=11,12,13,14), so M^m is scalar exactly. Use the actual modular midpoint Weyl D_v, with exact M D_v M^*=D_(Lv) (transpose labels consistently if using the physical-coordinate matrix). For a fixed nonzero integer label w, the full original weighted echo is

    c_w(m)=tr_N(D_w^* U^m D_w U^−m).

This note gives a real bound on the accumulated chronological cross sources from the ENTIRE earlier history, even at m≈N, and identifies the endpoint obstruction. It proves neither c_w(m)→0 nor a scalar top-clock estimate.

## 1. Chronological scalar recursion is exact, with controlled cross norm

Use the right-multiplication chronology

    K_t=M^t K M^−t,        P_t=U^t M^−t=K_0⋯K_(t−1),       P_(t+1)=P_t K_t.

Let inner product <X,Y>=tr_N(X^*Y). Put c_t=<D_w,Ad_(P_t)D_w> and

    b_t=<D_w,Ad_(K_t)D_w>,      G_t=Ad_(K_t)D_w−b_t D_w,
    d_t=<D_w,Ad_(P_t)G_t>.

Then G_t⊥D_w, ||G_t||₂²=1−|b_t|², and

    c_(t+1)=b_t c_t+d_t,       |d_t|≤√(1−|b_t|²)√(1−|c_t|²).              (1)

The sharper Cauchy bound is by testing G_t against Ad_(P_t)^−1 D_w and removing its D_w component of modulus |c_t|. The b_t term is exactly the same-track diagonal contribution to the Weyl coefficient intensity recursion (no per-time independence): in the Weyl expansion K=Σ_v κ(v)D_v,

    b_t=tr_N(D_(L^−t w)^* K D_(L^−t w) K^*)
       =Σ_v |κ(v)|² e_N(ω(v,L^−t w)),                                   (2)

with the cocycle sign set by D_vD_u=e_N(ω(v,u)/2)D_(v+u). Indeed conjugating D_u by D_v changes it by e_N(ω(v,u)); distinct u,v Weyl coefficients vanish under the trace. All other terms are inside d_t. At m=jT, c_m=c_w(m) because P_m and U^m differ by a scalar.

## 2. Uniform actual one-kick correlation at all chord scales

The following self-contained literal pure-kick Weyl spreading proof supplies the uniform estimate (3), independently of any long product. Its fixed-time plane-packet input is documented in [FM-013](fixed_time_wavepacket_trace_bound.md), and the actual kicked-plane Gram comparison is also used in [TRACE-942](physical_native_macroscopic_kick_gram.md). For any u modulo N with centered representative u_c,

    |Σ_v |κ(v)|² e_N(ω(v,u))|
       ≤ C_τ (1+|u_c|)^−η + C_τ/N,       η>0 fixed.                       (3)

For completeness, this is a phase-sensitive bound, not an inference from small individual Weyl intensities. On the position–momentum N-grid, denote the normalized input plane wave by e_p(q)=N^−1/2 e(Npq), and B_N(q,p)=√N e(−Npq)(K e_p)(q). The exact midpoint identity says κ(v), up to a unit Weyl midpoint phase, is the normalized discrete Fourier coefficient of B_N. Indeed D_(k,l)e_p=e_N(k l·2^−1)e(kq+lp)e_p. Exact finite Parseval then identifies the left side in (3) as the modulus of the mesh autocorrelation B_N(x+a)bar B_N(x) for a=±J u_c/N in torus coordinates (\(|a|\asymp |u_c|/N\)).

For the literal one kick, the global plane-wave HJ branch is e(N[qp+S_τ(q,p)]) with smooth amplitude A_τ, and B_N=A_τ e(NS_τ)+O_{mesh L²}(1/N). This follows by the actual finite half-shifts in A_N: Θ_t=qp+S_t, ∂_t S_t=g(q,p+∂_q S_t)/(2π), S_0=0, and the leading amplitude solves a_t=W a_q+(∂_q W)a/2, W=g_p(q,Θ_q)/(2π), a_0=1. The native flow is on a fixed complex strip and initially the q graph is global; the literal time is far inside the short graph radius. The explicit estimates in the spreading proof give ||S_τ−τg/(2π)||_{C²}≤10^15 τ² and ||∇S_τ||∞≪1/4. The native g Fourier coefficients at (1,0) and (0,1) are 1/20−i/200 and (−3−4i)/1000, so both axis modes of the actual action S_τ are nonzero. Expanding one additional order of the finite kick equation and applying unitary Duhamel gives the asserted normalized L² error (one-plane-wave vector error O(1/N) uniform in p). With this norm the autocorrelation replacement costs O(1/N) uniformly in a by Cauchy.

By lattice Poisson the smooth replacement is a sum of integrals with phase N[S_τ(x+a)−S_τ(x)−k·x], k∈Z². The nonzero aliases have directional derivative uniformly ≥c|k| because 2||∇S_τ||∞<1/4; repeated integration by parts is summable in k. For the central alias, the family [S_τ(x+a)−S_τ(x)]/|a| over centered a≠0 and its directional derivative limits as a→0 is compact on a smaller analytic strip. Each member is nonconstant: one of the two indicated Fourier test coefficients has modulus ≥c_τ by |e(a_i)−1|≥4|a_i| for |a_i|≤1/2. Compactness supplies a fixed finite set of directions/orders with a derivative uniformly bounded away from zero on local boxes; slice and apply one-dimensional van der Corput at parameter N|a|. At derivative order one use direct integration by parts; all derivatives of the normalized family and the smooth amplitudes are uniformly bounded. This proves (3) for all chords, including microscopic ones, with a possibly very small η and large fixed τ constants. No extrapolation across varying τ is made.

## 3. All earlier (macroscopic) sources are suppressed in the exact top recursion

At t=m−h the label in (2) is L^h w mod N since L^T=I mod N (TRACE-786, physical_native_41power_two_clock_weights.md). Fix c₀<(4 log λ)^−1 for λ=3+2√2. If 1≤h≤c₀ log N, then |L^h w|≤C_w N^{1/4}, so no modular wrap for large N. Its expanding component is nonzero because no nonzero integer w lies in the irrational contracting eigenline; hence |L^h w|≥c_w λ^h. Reduce η≤1 if needed. Formula (3) gives

    |b_(m−h)|≤C_(τ,w) λ^(−η h)           (1≤h≤c₀ log N).

Accordingly for any H in this range, the product of the last H b's satisfies

    |B_H|=|∏_(h=1)^H b_(m−h)|≤exp(−c H²+C_(τ,w) H).                     (4)

Iterating the exact inhomogeneous recurrence (1) gives

    c_w(m)=B_H c_(m−H)
             +Σ_(h=1)^H [∏_(i<h)b_(m−i)] d_(m−h).                      (5)

The first term includes the actual result of ALL earlier cross sources and any diagonal propagation, and |c_(m−H)|≤1. Taking H=⌊c₀ log N⌋ makes this true bulk error ≤exp(−c′ log²N), independently of m and without assuming any d_t itself is small. Taking fixed H first yields a uniform Gaussian-in-H bound after N→∞. Thus the product need not track any individual macroscopic histories: their combined influence in this scalar recursion is literally annihilated by later coefficients. Formula (5) does not say the H endpoint sources are small. In particular removing all d_t cannot be justified.

## 4. Endpoint identity and why the diagonal joining saturates it

For each integer h≥0 let A_h=Ad_(U^−h M^h) D_w. This is a fixed short-time smooth mark when h is fixed; its leading symbol gets bounded-derivative Egorov, irrespective of the outside clock m. At m=jT the exact identities are

    c_(m−h)=<D_w,Ad_(U^m) A_h>,
    d_(m−h)=<D_w,Ad_(U^m)(A_(h−1)−b_(m−h) A_h)>                     (6)

for h≥1, since K_(m−h)=M^−h K M^h and U^−h K M^h=U^−(h−1)M^(h−1). In particular all these endpoint sources still involve genuine original Heisenberg transport of fixed smooth probes. Their weighted sum in (5) telescopes exactly to the original echo minus the final error term; it cannot be claimed as a collection of independent modest-frequency probes.

One precise way to characterize the missing information is by semiclassical self-joinings. Regard U^m as a normalized HS state. The double Weyl quantization with left and right multiplication gives subseq probability limits σ on \(\mathbb T^2\times\mathbb T^2\), with

    lim tr_N[Op_N(f) U^m Op_N(g)U^−m] = ∫ f(x)g(y)dσ(x,y)

for fixed smooth f,g along such a subsequence. Positivity follows by double Weyl product calculus applied to a smooth square-root approximation of any nonnegative symbol on the product torus; the marginals are exactly the single normalized traces by unitarity, hence area in the limit. U^m commutes with U, giving invariance under the same actual classical F on both coordinates by fixed-time Egorov. If a_h is the smooth principal symbol of A_h and β_h the fixed-h limit of b_(m−h) from one-slot Egorov, (6) becomes the σ-correlation with e(−w·x) and a_(h−1)(y)−β_h a_h(y). This is only a characterization of the endpoint limit, not a local law or uniqueness of σ.

The diagonal joining σ_diag has correct invariance and area marginals and is consistent with EVERY fixed-h identity. In particular A_1=Ad_(K_(m−1)^*)D_w, so on this joining c_(m−1)→bar β_1, d_(m−1)→1−|β_1|², and c_m→1. This gives exact equality in the sharp Cauchy bound (1) at the endpoint in that limit. Thus neither this norm control nor the smooth fixed-length endpoint form excludes near scalar Heisenberg recurrence; a diagonal joining is not ruled out by the available inputs. This is a logical statement about the constraints, NOT a claim that the actual U^m exhibits σ_diag.

A clean sufficient extra native datum would be absence of diagonal mass in every subseq σ (product joining is more than needed). Indeed by the same exact Weyl characteristic identity, μ_N=Σ_v|tr_N(D_v^* U^m)|² δ_(v/N) has Fourier coefficients c_w(m) after the fixed symplectic index transform. Its weak limit is the distribution of the corresponding transform of y−x under σ, so limsup |tr_N U^m|²=limsup μ_N({0}) ≤σ(diagonal) by Portmanteau along any subsequence with convergent scale. Even absence of an atom at zero in ONE coordinate-difference marginal suffices: for the position coordinate, η_N=(1/N)Σ_(x,y)|U^m_(x,y)|² δ_((y−x)/N) is its exact finite measure, and |tr_N U^m|²≤η_N({0}) by Cauchy on the diagonal. Existing fixed-lag mixing or coarse-gap density does not exclude this Heisenberg joining atom; that is the non-scalar phase information still missing.
