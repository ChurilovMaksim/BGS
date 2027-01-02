# Actual stable chirp local ordered-product algebra and the exact flat opposite-split shear

**Scope.** The true leading Planck terminal chirp from c089dbcc and its cotangent invariance from e3fa1560 imply a local rank-one ordered-product law and an exact split Fourier duality in physical dimension two. The indefinite quadratic Fourier transform has real prefactor exactly one. In a separate integral flat canonical coordinate comparison the opposite-sign split induces an exact unitary Weyl shear channel, not the flat swap/twirl. This identifies a concrete local algebra relevant to the mixed primitive split mark, but does not transfer the integral Gauss sum to variable irrational physical stable coordinates, evaluate a Heisenberg two-date signed trace, prove an actual triple contact pairing, or infer stationarity.

## 1. True local tensor and rank-one cocycle

Use the actual matrix J=[[0,1],[-1,0]], ordinary Weyl characters and physical stable projection P_s(x) along the unstable line, P_u=I−P_s. Put K(x)=sym(P_s J). In dimension two, any matrix P satisfies PJ+JP^T=tr(P)J, by direct entries. Since tr P_s=1,

    K=(P_s−I/2)J,     2K+J=2P_s J,    2K−J=−2P_u J.             (1)

In particular KJ^-1=P_s−I/2 has square I/4. In a symplectic frame E with columns the actual unstable and stable axes in that order, P_s=E diag(0,1) E^-1 and

    K=E K0 E^T,       K0=[[0,−1/2],[-1/2,0]].                 (2)

Hence K is indefinite with signature (1,1) and det K=−1/4. The actual tangent covariance P_s(Fx)=A P_s(x) A^-1, A=DF(x), implies K(Fx)=A K(x) A^T and likewise P_s(Fx)J=A P_s(x)J A^T. All these tensors are invariant under simultaneous cotangent propagation of the two arguments (A^-T ξ,A^-T η). This is the exact cotangent side, not forward multiplication of a covector by A.

The true leading marked character at x is

    Φ_k(x)=e^(2π i k·x) exp(−π i k^T K(x)k/N).

For literal ordinary integer Weyl W(a,b)f(j)=exp(2π i b(j+a/2)/N) f(j+a), direct multiplication on the integer lifts gives W_k W_l=exp(π i k^T Jl/N) W_(k+l). Equation (1) therefore gives the exact pointwise phase identity

    Φ_k Φ_l bar Φ_(k+l) exp(+π i k^T Jl/N)
            = exp(2π i k^T P_s Jl/N),                         (3)
    Φ_k Φ_l bar Φ_(k+l) exp(−π i k^T Jl/N)
            = exp(−2π i k^T P_u Jl/N).                        (4)

On the Planck range k,l=O(√N) the centered representative of k+l does not fold for sufficiently large N. If a centered label does fold, the actual ordinary Weyl folding signs must also be kept; (3)–(4) are identities of unwrapped physical characters with the indicated integer-lift Weyl phase. They do not assert that a real quadratic chirp at an irrational physical tensor is a well-defined periodic phase on the modular labels without specifying representatives. Equations (3)–(4) concern the leading actual chirp. The finite terminal history/Taylor corrections in c089dbcc remain needed where its exact reconstruction demands them; no exact quantum symbolic calculus for those corrections is asserted by (3).

At fixed base x, the bilinear twisted convolution multiplier in (3) is the stable/unstable ordered (Kohn–Nirenberg) product in the actual adapted frame: in coordinates of cotangent variables it is exp(−2π i ξ_s η_u/N) (P_s0 J has only its lower-left entry −1). The opposite order is exp(−2π i ξ_u η_s/N), from (4). Both are associative constant-base Fourier cocycles: for any bilinear B, B(k,l)+B(k+l,r)=B(l,r)+B(k,l+r). Their order reversal is exact without conjugation: if ⋆_s and ⋆_u denote (3) and (4), then f⋆_s g=g⋆_u f, since (−P_u J)^T=P_s J. Complex conjugation additionally reverses the chirp phase: bar(f⋆_s g)=bar g⋆_(+P_uJ) bar f, where the subscript now explicitly denotes multiplier exp(+2π i k^T P_uJ l/N), not (4). This sign distinction is essential and prevents a false Hermitian pairing. Their constant coefficient is cyclic, from the even value of B(k,−k) and associativity. This is a fixed-base local algebra. It is not a claim that inserting x-dependent P_s(x) into a Fourier product produces an exactly associative global symbol calculus.

A useful rank-one Gaussian contraction illustrates the geometry. For any complex symmetric matrix G with Re G>0 and any real scaled covectors η and displacement d,

    ∫_(R²) exp[−π ξ^T Gξ +2π i ξ·d +2π i ξ^T P_sJη]dξ
      =(det G)^(-1/2) exp[−π(d+P_sJη)^T G^-1(d+P_sJη)].       (5)

The Gaussian square-root branch is the positive-real-component continuation. This is the usual Gaussian Fourier identity after a real translation of the Fourier argument. The extra shift is along exactly the stable line; the reverse order shifts along the unstable line with sign −. In particular with G=I/2+iK actual Planck localization is retained. The stable/unstable covariance of this rank-one shift is exact, although the physical Gaussian metric itself is not invariant under DF and must be transported when changing chart.

## 2. Split ribbon quadratic Fourier transform with real prefactor

Let the frozen physical displacement d=E(u,s) in the frame used in (2). The tangent rectangle action is j_lin(d)=u s, with the sign convention of TRACE599 and TRACE780 (the forward opposite two-port switch phase is exp(−2π i N j)). Direct inversion gives

    j_lin(d)=−(1/4)d^T K^-1 d.                               (6)

Put B=(1/2)K^-1 (scalar half of the matrix inverse). It has signature (1,1) and |det B|=1. The ordinary oscillatory Fourier transform of exp(π i N d^T B d) is, in tempered distributions,

    ∫ exp[−2π i N j_lin(d)−2π i k·d] dd
              =N^-1 exp(−2π i k^T K k/N).                   (7)

One rigorous definition is to first multiply the integrand by exp(−π ε|d|²), ε>0, apply the complex Gaussian formula with Re positive, and let ε↓0 in distributions. Diagonalizing the real symmetric B, the two one-dimensional Fresnel factors have opposite signatures and their scalar phase factors exp(±π i/4) cancel. The magnitude prefactor is N^-1|det B|^-1/2=N^-1, and B^-1=2K gives the exponent shown. No additional Maslov phase is introduced by an arbitrary square-root choice. This is the exact Fourier transform of the frozen *quadratic* action, not the finite actual nonlinear rectangle j=∫∫ρ of TRACE599; in nonlinear charts the density and action remain as in that source and require separate FIO control.

At two widely separated cut dates, the product of the two leading terminal chirp factors at k and −k with a common frozen K is precisely exp(−2π i k^T K k/N). Thus (7) gives an exact local quadratic phase explanation of the flat Fourier coefficient after division by those two terminal chirps in the split insertion. For the conjugate seam action, the Fourier factor is instead exp(+2π i k^T K k/N); after this division the residual multiplier is exp(+4π i k^T K k/N). It is generally nontrivial. Actual separated two-terminal graph reconstruction with variable K at different physical dates and the finite trajectory-history corrections, the contact witness and inverse cut recovery all remain necessary to replace this local phase calculation by a complete signed root two-date identity. In particular it would be wrong to replace the opposite-sign split by the same flat twirl merely because K is indefinite.

## 3. Exact discrete flat comparison: residual multiplier is a Hilbert-space shear, not a swap

Consider only the flat **integral** canonical reference K0 in (2), and literal ordinary Weyl on any odd N. Write k=(a,b), l=(c,d) in Z_N². The residual multiplier exp(+4π i k^TK0k/N) is e_N(−2ab), an actual periodic modular character. Define the channel on N×N matrices

    T(X)=N^-1 Σ_(a,b mod N) e_N(−2ab) W_(a,b) X W_(a,b)^* .    (8)

The exact conjugation character from ordinary Weyl multiplication is Ad(W_k)W_l=e_N(ad−bc) W_l (folding signs cancel under conjugation). Hence direct finite orthogonality in a gives

    T(W_(c,d)) = N^-1 Σ_(a,b) e_N[a(d−2b)−bc] W_(c,d)
                = e_N(−2^-1 c d) W_(c,d).                  (9)

The inverse 2 is modular and exists for every odd N. Thus T is exactly unitary on the normalized Hilbert--Schmidt **operator Hilbert space** (not generally a positive map). Its scalar eigenvalue is one. The flat undressed twirl instead is

    D(X)=N^-1 Σ_k W_k X W_k^*=Tr(X) I,

which has scalar eigenvalue N and annihilates all other Weyl labels. In particular T is not D and not the flat split/swap identity. For arbitrary unitary V,W,

    |Tr(V T(W))|≤N,
    Tr(V D(W))=Tr(V) Tr(W),                                  (10)

by normalized HS Cauchy and (9). These are exact finite archetype comparisons. They are consistent with the leading local split mark (7): the matched sign yields the flat twirl, while the conjugate sign produces a unitary shear. They do not establish that the actual frozen nonlinear stable frame, which is not an integral modular change of coordinates, permits the finite Gauss computation (9). The corresponding actual operator would require local chart quantization with all alias/deck corrections; no exact modular identity is asserted for it. Even an O(N) Heisenberg insertion bound of the shape (10) would not by itself control its complete mixed correlation with the third trace or close the first mixed loop.

## 4. General symplectic algebra (no global semiclassical inference)

For complementary Lagrangian projections in dimension 2d and a standard symplectic J, choose a symplectic frame carrying them to diag(0_d,I_d), diag(I_d,0_d). Then P_sJ+JP_s^T=J follows in that frame and by symplectic covariance. Equations (1)–(4) hold identically; K is congruent to [[0,−I_d/2],[-I_d/2,0]], so signature(d,d), |det(2K)|=1, and the Fourier formula (7) has prefactor N^-d with zero net Fresnel phase. This is an algebraic extension of the local ordered stable/unstable product. In an integral flat reference the finite orthogonality calculation (9) is a product over d coordinates. No Lagrangian foliation regularity, nonlinear quantization or global BGS statement in higher dimension is inferred.
