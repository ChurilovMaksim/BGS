# The true winding Lie dispersion bounds the soft center of an unknown near-algebra, with planar Wick laws below the ambient rank scale

At a fixed genuine winding base, let ν contain with positive fixed weights both the true one-copy adjoint design (traceless Hilbert contraction q<1) and the true same-observable Lie dispersion law of SHA256 76a0c93fb123ef7d31dfb16a00748545a330b7726877b325a805dca65e8768b0, with κ_N=N^−o(1) from below. Use the actual representatives for each probe and N=41^j. The two inputs are different: one-copy depolarization without dispersion does not suffice.

Let V⊂M_N be any unital complex adjoint-closed subspace, without an assumed product law or known algebra; P its Hilbert projection, n its dimension. Write tr=Tr/N on physical matrices, ordinary Tr/Frobenius on matrix space. In a Hermitian tr-orthonormal basis B_i of V let K=Σ B_i²/n, k=||K||op, t=tr(K−I)² and E(X)=Σ B_i X B_i/n. For an isotropic Gaussian field A in V the normalization is A=Σ g_i B_i/√n with independent real standard Gaussian g_i. Write

    z=E_ν Tr[(I−P) Ad_g P Ad_g*]/n,
    ε=E_(independent A,B) ||(I−P)AB||²₂,N.

Assume z+ε≤N^(−1+o(1)). Setting W=1_[1/2,∞)(E), an actual matrix-space orthogonal projection (not a presumed commutant), we prove

    τ := Tr(PW) ≤ N^(1/2+o(1)).                                          (1)

Here and below this upper notation means the estimate with every fixed positive slack. For n≥N^(1/2+δ), δ>0 fixed, the independent V commutator and anticommutator each have full even covariance close in trace norm to 2P/n, with error O(N^(1/2+o(1))/n+N^(−1/2+o(1))). In addition every fixed number of independent isotropic Gaussian V-matrices converges jointly in normalized tracial moments in L² to a free family of standard semicirculars. This is a geometric implication for ANY qualifying V for the actual label law; it does not assert existence of such a plane in the native survivor or identify native eigenphase statistics. In particular these Gaussian matrices are analytical tangent probes, not the physical quantized map or its eigenvalues.

## 1. Contradiction from two almost commuting tests on one covariance

Use the proved table-free estimates of SHA256 58bed6437ea73aeb3cd500eb7cd066fee13276f4a502b69855e9cd235a5533e3 §1. With s=N²/n, β=2ε+kt, m=rank W they give k=N^o(1), t,β≤N^(−1+o(1)), m/s=1+O(β), ||W−E||²_F≤4sβ, matrix variances of the flat fields in V and W bounded by N^o(1), and both normalized squared Grassmann motions ≤N^(−1+o(1)). Their independently sampled mixed bracket satisfies F(P/n,W/m)≤8sε/m, where F(Y,Z)=E||i[B,C]||²₂,N for independent Hermitian fields of second moment Y,Z. F is positive, bilinear and symmetric. These results hold also for indefinite E; we do not assume E unital or K=I.

First prove the *relative* mutual angle control ||[P,W]||²_F≤max(n,m)N^(−1+o(1)). Write L_i,R_i for left/right multiplication by B_i. Both are self-adjoint on matrix Hilbert space, and the averaged squared Frobenius norm of [P,L_i] is twice the off-diagonal leakage, 2nε; likewise on the right, by summing both ordered independent input indices. Expand [P,E]=Σ([P,L_i]R_i+L_i[P,R_i])/n. In each term use the row/column product bound for Frobenius times operator norm; the average of R_i*R_i is R_K and that of L_i L_i* is L_K. Thus ||[P,E]||²_F≤8knε. Combining with the W−E error proves the claim without estimating near-algebra generators separately.

Orient the two projectors as P₀,Q₀ so P₀ is the smaller, of dimension a=min(n,m), b=max(n,m); ab=(1+o(1))N². If τ remains bounded there is nothing to prove; hence assume τ grows. Compare Y₁=P₀Q₀P₀/τ and Y₂=Q₀P₀Q₀/τ, trace one. They preserve the real Hermitian form since E does. The two coefficient maps P₀Q₀/√τ and Q₀P₀/√τ have squared Hilbert distance ||[P,W]||²_F/τ. For two common-noise fields with coefficient maps S,T, the squared Frobenius distance between the square roots of their covariances is ≤2||S−T||²_F, by Hermitian dilation and the absolute-value Lipschitz bound in Hilbert–Schmidt norm. Write D(Y,Z)=||√Y−√Z||²_F and h(Y)=E_ν D(Ad_g Y Ad_g*,Y). The same coupling for the products of the physically conjugated projections (telescope two factors, each a contraction) gives

    D(Y₁,Y₂)+h(Y₁)+h(Y₂) ≤ (b/τ) N^(−1+o(1)).                        (2)

The important point in choosing the smaller plane first is its physical variance v(Y₁)=||E B²||op≤(a/τ)N^o(1), since Y₁≤P₀/τ. Matrix variance is positive-linear before taking the norm. Positive bilinearity gives F(Y₁,Y₂)≤(ab/τ²)F(P/n,W/m). In its second slot instead put a fresh square-root coupling between Y₁,Y₂, independent of the first Y₁ field. For any deterministic D, E_B||[B,D]||²₂,N≤4v(Y₁)||D||²₂,N; the squared triangle and (2) now give

    F(Y₁,Y₁) ≤ N^(1+o(1))/τ².                                           (3)

Equations (2),(3) are independent-field bounds, **not** a substitution of two independent Gaussians for the same-observable test.

Let Π kill the physical scalar vector I, and normalize Y=ΠY₁Π/c where c=Tr(ΠY₁)≥1−1/τ. The motion bounds persist by the same coefficient coupling, since Π commutes with every actual conjugation. Independent brackets are unchanged by scalar subtraction before the factor 1/c². Its physical variance satisfies v(Y)≤C(a/τ)N^o(1) by (A−tr(A)I)²≤2A²+2tr(A)²I. To obtain a fixed variance bound average Y over L=C log(2N) successive independent genuine one-copy design conjugations, writing the resulting covariance as Y'. The associated K' is the same L-step physical one-body twirl of K_Y, of trace one; the one-body gap contracts its normalized-HS distance to I by q^L. Initial v(Y) is at most polynomial and conversion back to op costs at most √N, so ||K'||op≤2 for C sufficiently large. This is an analytical test-word averaging, not replacement of the physical map.

A coefficient coupling over these words and the triangle over L conjugations give D(Y,Y')≤2 E_word D(Y,Ad_word Y Ad_word*)≤C L² h(Y), because the design has positive fixed ν-weight. Squared triangle gives h(Y')≤C L² h(Y). Replace the two slots of F successively by independent common-noise couplings, using v(Y) for the untouched first field and v(Y') for the untouched second; the squared-cost bound is C(v(Y)+v(Y'))D(Y,Y'). We conclude

    h(Y')+F(Y',Y') ≤ N^(1+o(1))/τ²,                                     (4)

since (a/τ)(b/τ)N^(−1+o)=N^(1+o)/τ² and a≥τ.

The physical same-observable-to-independent bracket lemma is §1 of raw Dirac commit 20d3d2c0eb6f29f02d6aa4735fb269e3c98174f4, native_independent_gaussian_bracket_noncollapse_and_weighted_rank.md, SHA256 4e9cb479720fb3b79f278001c80e031f71185b9c13977014a2ab3f7a7f95eeb5. For this trace-one traceless real covariance with v(Y')≤2 it gives F(Y',Y')≥cκ_N²/log(2N)−C h(Y') (dispersion component has positive fixed mass). Crucially, for repeated B the coherent mean M_g=E i[B,gBg*] need not vanish. The cited proof controls centered Wick variance by twice the independent mixed bracket, Jacobi plus the Gaussian op fourth moment controls E_C||[C,M_g]||², and cyclicity tests M_g against E i[B,gBg*]. This is why a possibly nonzero M_g poses no exception. Equation (4) proves (1); no two-shore tensor-law shortcut occurs.

## 2. Crossed two-letter covariance, without a model table

Let T(e_i⊗e_j)=B_i B_j/(n√N) in ordinary physical vector coordinates, M=TT*, C=T Flip T*. Thus the true second moments of i(AB−BA) and AB+BA for independent fields are respectively 2(M−C) and 2(M+C). In matrix-space notation the precise crossed identity is

    nC=(1/n)Σ_i L_i P R_i,                 E=(1/n)Σ_i L_i R_i.

Indeed its matrix element on X,Y is Σ_ij tr(X* B_i B_j) tr(B_j Y B_i)/n on the right of the first identity; the cyclic equality of the last trace with tr(B_i B_j Y) is essential. The off-plane products yield

    ||P(E−nC)P||₁ ≤ nε,       ||C−PCP||₁ ≤ 2√[ε(1+t)].

For the first factor the row and column Hilbert-Schmidt norms of the concatenated maps P L_i (I−P)/√n and (I−P) R_i P/√n are both √(nε); multiply in Schatten class. The second follows from the flip being a unitary, ||(I−P)T||²_F=ε, ||T||²_F=1+t. Also ||P(E−W)P||₁≤√(n)||E−W||_F≤2√(nsβ), while ||PWP||₁=τ. The prior flat-frame inequality n||M−P/n||²_F≤β and the same off-plane TT* bound give

    ||M−P/n||₁ ≤ √β+2√[ε(1+t)],
    ||C||₁ ≤ τ/n + 2√(sβ/n)+ε+2√[ε(1+t)].                            (5)

Together with (1), this gives the asserted two signed/symmetric covariance laws simultaneously for every test projection. No basis-dependent diagonalization of the word labels enters.

## 3. Planar Wick law at every fixed degree

We give details for complex normalized traces of fixed words in finitely many independent standard V fields. It is enough to evaluate the Wick pairing expansion, allowing only same-colour pairings, and then the variance. In a fixed pairing term every matched pair may be realized with its own independent isotropic Gaussian letter appearing exactly twice, since only its second moment is used. Physical Gaussian op moments of any fixed degree p satisfy E||A||op^p≤C_p[k log(2N)]^(p/2)=N^o(1). For completeness Gaussian integration by parts on tr(A^(2l)) gives a sum over 2l−1 placements of the two identical B_i coefficients. In the spectral basis of A, bound |λ_u|^r |λ_v|^(2l−2−r) by the weighted arithmetic mean of |λ_u|^(2l−2), |λ_v|^(2l−2); the coefficient sums are entries of Σ B_i²/n=K≤kI. Thus E tr(A^(2l))≤(2l−1)k E tr(A^(2l−2)), also when l=1 by the variance formula. Choose l≥max(p,log(2N)) and use ||A||op^(2l)≤N tr(A^(2l)). All products of a bounded number of repeated or independent letters accordingly have bounded L² normalized Hilbert norm N^o(1), by Hölder, with no assertion of independence if a label repeats.

First remove an adjacent paired chord, using cyclicity for the first/last positions. Integrating its sole letter inserts K; replacing K by I costs ||K−I||₂,N times the L²-size of the remaining product, ≤N^(−1/2+o(1)). Repeat at most half the fixed degree. Noncrossing pairings always terminate on the empty word, giving 1+O(N^(−1/2+o(1))). A crossing persists after removing adjacent chords; on a reduced crossing choose a chord with the shortest cyclic interior. Its interior is a nonempty string X of mutually independent letters, each occurring there only once, since an internal matched chord would be shorter. The exterior string Z may repeat labels or share letters with X.

If X has length l, its independent product covariance M_l obeys M_l≤k^(l−1) I/n by induction with the completely positive average left multiplications, applied to M_1=P/n. Moreover Tr[(I−P)M_l]≤C_l max(1,k)^(O(l)) ε. Indeed multiply and reproject after each fresh letter; the projected covariance at step r is ≤k^(r−1)P/n by positivity. Its next lost squared mass is ≤k^(r−1)ε, whereas a preexisting error under the next fresh multiplication has squared expectation at most k times its prior squared size. The L² triangle gives the claim, including the final projection. From ||EP||²_F≤2τ+8sβ and ||E||₂→₂≤k obtain

    E ||E(X)||²₂,N = Tr(M_l E²)
       ≤ 2 k^(l−1)(2τ+8sβ)/n + 2 k² Tr[(I−P)M_l]
       ≤ N^(−δ+o(1))                                                    (6)

if n≥N^(1/2+δ), decreasing δ to ≤1 if necessary. Specifically τ/n≤N^(−δ+o), sβ/n≤N^(−2δ+o), ε≤N^(−1+o). Integrating the selected chord conditional on all other letters turns its term into E tr(E(X) Z). Regardless of correlations between X and Z, absolute Cauchy–Schwarz and (6) give O(N^(−δ/2+o(1))). The only surviving pairing terms are exactly the matching-colour noncrossings, the moments defining freely independent standard semicirculars.

Finally the Gaussian Poincaré inequality bounds the variance of a normalized word trace by the mean sum of its squared partial derivatives (apply to real/imaginary parts). Each appearance differentiates to n^−1/2 tr(B_i Z), where Z is the cyclically ordered remaining product. Orthonormality gives Σ_i |tr(B_i Z)|²≤||Z||²₂,N even if Z is not Hermitian. Cauchy over finitely many occurrences and the preceding op moment bound give variance ≤N^o(1)/n. Hence each fixed tracial moment converges in L², and on this geometric tower it converges almost surely under any common coupling across levels by summability. No growing-degree, strong operator-norm, local spectral correlation, or universality-of-the-physical-map conclusion is intended.

A full matrix factor M_d⊗I_k has zero product loss, W the opposite factor, and τ=1; this is a finite sanity check not proof of an actual factor. Conversely take V diagonal and use physical monomial Weyl shifts and phases as a nonnative probe library: its one-copy conjugation twirl depolarizes exactly, z=ε=0, W=P, τ=N, and the independent field is diagonal Gaussian, with fourth moment 3 instead of 2. Such probes fail the same-observable bracket dispersion on traceless diagonal observables. This prevents deducing the result from a one-copy gap, a Markov local projection or a flat row alone. Neither generic rounding of local almost commuting projections nor Lie-to-associative closure has been assumed or obtained.
