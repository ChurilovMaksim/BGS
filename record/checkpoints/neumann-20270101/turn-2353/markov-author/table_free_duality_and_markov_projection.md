# Table-free commutant duality and a local almost-commuting projection from mean associative closure

This finite matrix theorem starts with an **unknown** unital adjoint-closed subspace V, not a C*-algebra, multiplication table or approximate associator in completely bounded norm. It constructs a comparable opposite subspace and a genuine two-site projection whose adjacent copies nearly commute at the intrinsic, not ambient, scale. It accommodates nonflat physical second moments. The actual winding application is a conditional obstruction mechanism, not a classification of arbitrary near-Lie tangents or proof of BGS.

## 1. Two exact trace identities with nonflat physical moment

Let V⊂M_N be a complex unital self-adjoint subspace of rank n with real Hermitian tr_N-orthonormal basis B_a (one may take B₁=I); P its orthogonal projection. An isotropic V-field means a random centered vector of covariance P/n; multilinear averages below sample independent fields. Set

    K=(1/n)Σ B_a², H=K−I, k=||K||op≥1, t=tr_N H², s=N²/n,
    E(X)=Σ B_a X B_a/n,   ℒ=(L_K+R_K)/2−E,
    ε=E_(A,B) ||(I−P)AB||²₂,N,   β=2ε+k t.

Here L_D,R_D multiply a physical matrix on the left/right. The Hilbert self-adjoint E need not be a contraction when K≠I. The Dirichlet form 2<X,ℒ X>=E_A||[A,X]||²₂,N is positive at all K, with Hermitian isotropic A. The aim is linearity of the bounds in **squared** product leakage; naive replacement of E by a unital map in full superoperator Frobenius costs the wrong dimension.

Use vec(X)/√N for M_N. Let M_j be the covariance of the independent ordered j-fold product, M₁=P/n, M=M₂. Tr M=tr_N K²=1+t. For any X, sum first over the second input basis and enlarge its projection to the whole Hilbert space: <X,MX>≤<X,L_K X>/n, and likewise with R_K. The left row variance of the product field is E(K), since E_A AB(AB)*=E(K) after integrating both factors. Hence

    n||M−P/n||²_F ≤ tr_N K E(K)−2Tr(PM)+1
                   = 2ε+tr_N H E(H) ≤ β.                             (1)

The first inequality uses n Tr M² ≤Tr M L_K. The equality uses Tr(PM)=1+t−ε and tr_N H K=t; the first-order physical marginal error cancels **exactly**. For the last inequality ||E||_(2→2)≤k by the two-product factorization/row-column Cauchy (or interpolation of its trace and op bounds).

The Choi reshuffling correspondence sends P/n to E, and M to E²; it multiplies Frobenius norms by N since matrices are vectorized as vec(X)/√N. Consequently, with Tr on the matrix Hilbert space,

    Tr E = Tr E² = s,           Tr E³=s(1+t−ε),
    ||E²−E||²_F/s≤β,           Tr(E² ℒ)/s=ε.                          (2)

The first follows from Σ|tr_N B_a|²=1, and the next two traces from the Hilbert reshuffling identity and Tr(PM). For the final identity, the row variance of the positive matrix-space operator E² equals sK: summing E(D)E(D)* over any full normalized orthonormal basis D of M_N uses Σ_D D Z D*=N² tr_N(Z)I, leaving (N²/n²)Σ_a B_a²=sK. The column variance is the same. Therefore Tr(E² (L_K+R_K)/2)=s tr_N K². Subtract Tr E³. These identities do not use K=I.

Set W=ran P_W for P_W=1_[1/2,∞)(E), m=rank P_W; it is self-adjoint as a subspace, even though its element I need not be exactly retained at nonflat K. Assume β is less than a sufficiently small fixed constant. For every real x,

    |1_[1/2,∞)(x)−(3x²−2x³)|≤8x²(1−x)²,
    |1_[1/2,∞)(x)−x|²≤4x²(1−x)².

For the first inequality compare (3−2x)/(1−x)² below 1/2 and (1+2x)/x² above. Summing and using (2) gives

    m/s = 1+O(β),                   ||P_W−E||²_F/s≤4β.                (3)

The cubic Hermite interpolation is essential to obtain the linear **rank** accuracy even when E has eigenvalues above 1. With independent Hermitian V and W fields A,C respectively, the positive order P_W≤4E² and (2) give

    E||[A,C]||²₂,N≤8s ε/m,
    K_W:=E C² ≤4(s/m)K.                                               (4)

Thus W is a high-dimensional near commutant, not identified with a true commutant. It is itself nearly associatively closed with squared error O(k²(ε+t)): for independent C,D in W use (I−P_W)≤4(I−E)². Split I−E=ℒ−(L_H+R_H)/2. Since 0≤ℒ≤2kI, the squared ℒ error costs at most 2k E<CD,ℒ(CD)>. By the commutator derivation [A,CD]=[A,C]D+C[A,D], (4) and independence of the *untouched* factor bound this last energy by O(kε). The H-error costs O(k²t) by the left and right row variance of CD, each ≤||K_W||² I. This establishes the assertion with no claim that arbitrarily correlated A,C,D may be substituted.

For any true g, E transforms equivariantly under simultaneous physical conjugation; reshuffling takes u_g P u_g*−P to n(u_g E u_g*−E) with the same factor N. Equation (3) and the triangle give relative squared W motion O(β+z) under any physical law, where z=E_g Tr[(I−P)u_gPu_g*]/n. Under the genuine one-copy gap, ||√K−I||²₂,N≤Cz by the row-coupling argument of 7f9bbe89 with the flat Hilbert covariance P/n and an orthogonal polar for its near-preserved image. Consequently k≤(1+√(CN z))² and t≤(1+√k)²Cz. In particular at z=N^(-1+o(1)), k=N^o(1); if also ε=N^(-1+o(1)), the dual (3),(4), dual closure and same physical motion all retain squared accuracy N^(-1+o(1)). The required associative input is genuinely stronger than small escape for the Lie bracket alone. Also ||(I−P_W)I||²≤4t since (I−E)I=−H. No lower bound on intersection dimension or on a specific Riesz projector of the original near-Lie covariance is presumed.

## 2. A two-site environmental projection with near commutation at the intrinsic scale

For j≥1 define T_j:(C^n)^(⊗j)→L²(M_N) by e_{a₁}⊗...⊗e_{a_j}↦n^(−j/2) B_{a₁}...B_{a_j}; M_j=T_j T_j*, G_j=T_j* T_j. Put q=nG₂, p=1_[1/2,∞)(q) on two n-level sites. Ordinary, unnormalized partial traces are used throughout this section. The following holds without assuming K exactly flat:

    rank p=n+O(nβ),     ||[p⊗I_n,I_n⊗p]||²_F ≤ C n(1+k)² β.           (5)

Both one-site partial traces of p have bounded op norm 2k and squared HS distance O(nkβ) from I_n. When K=I the true two-site density G₂ has **exact** one-site marginals I_n/n; q is a positive contraction, and its local spectral rounding p has rank and commutator errors O(nε), *independent of the cubic ambient dimension*. Thus when nε→0 at flat K, rank p=n exactly and the adjacent physical operator norm commutator tends to zero as well. This does not mean that orthogonal projections on all three sites can be rounded while preserving both local supports.

Here is the quantitative proof. q and nM have the same nonzero spectra. By (1) the sum of squared deviations of their top n eigenvalues from 1, plus the squared sum of the remaining eigenvalues, is ≤nβ (spectral rearrangement against rank n P, inserting zeros in whichever space has smaller ambient dimension). Each misclassified eigenvalue costs ≥1/4 there, whence |rank p−n|≤4nβ. Also Σ_{λ<1/2} λ≤C n(β+ε): beyond the top n use the Ky Fan bound Σ_{i>n}λ_i≤nTr[(I−P)M]=nε, and among the first n only O(nβ) eigenvalues are low. It follows that

    Tr[(p−q)² q^†] ≤ C nβ,                Tr[(I−p)q]≤C nβ.            (6)

Indeed for high λ≥1/2 divide squared deviations by at most factor 2; for low λ the summand is λ. Null modes cost zero. Each one-site partial trace of q is the compression of L_K or R_K to the V-basis, possibly transposed by the Gram convention. In particular it is ≤kI and its squared HS distance from I divided by n is ≤tr_N K H²≤kt. Since p≤2q its partial traces are ≤2kI. To compare marginals of p and q, for X=p−q and Φ a partial trace, the positive 2×2 block with entries q,X,X,Xq^†X remains positive under Φ. Evaluating Schur's bound against Φ(q)≤kI yields Φ(X)²≤k Φ(Xq^†X); this follows also from rectangular row Cauchy, with no inverse on a nullspace. Taking traces and using (6) proves the stated marginal squared errors. Each marginal's trace is rank p, **not** known merely within square-root precision.

Let P'=p⊗I_n and Q'=I_n⊗p. The overlap identity

    Tr(P'Q')=Tr[(Tr₁p)(Tr₂p)]=n+O(nkβ)                               (7)

follows by expanding both partial traces around I. Their two linear contributions equal rank p−n=O(nβ) each, while the quadratic error uses the preceding Frobenius bounds. It would be too costly to tensor an uncontrolled Frobenius error with a fresh identity.

To find the correct common near-intersection, take R=1_[1/2,∞)(n G₃), an actual three-site orthogonal projection. The positive recursion M_{j+1}=𝔈(M_j) with 𝔈(Y)=n⁻¹Σ_a L_{B_a}Y L_{B_a}* obeys ||𝔈||_(F→F)≤k since its row and column sums are L_K. It sends P/n to M₂. Therefore n||M₃−P/n||²_F≤(1+k)²β, and the same threshold count as before gives

    rank R=n+O(n(1+k)²β).

The reductions of G₃ on either adjacent pair are ≤kG₂ by tracing the missing product letter, which inserts K≤kI in its physical Gram; this holds also for linear combinations of coefficient words by their defining physical squared norm. Hence R≤2n G₃ gives

    Tr[(I−P')R]+Tr[(I−Q')R]≤C nkβ.                                  (8)

To use both tests simultaneously set A=P'Q'P' (positive contraction). Tr R(I−A) is bounded by the first leakage plus ||(I−Q')P'R||²_F; split P'R=R−(I−P')R and use (8). Thus Tr R(I−A²)≤2Tr R(I−A)≤C nkβ. Since R≤I, Tr A²≥Tr R A²≥n−C n(1+k)²β. Finally for two projections,

    ||[P',Q']||²_F=2Tr(P'Q')−2Tr[(P'Q'P')²],

so (7) proves (5). Every cutoff in this argument is local on its stated tensor support; R is used only as a certificate, never as a replacement for a nearest-neighbor interaction.

## 3. Genuine compact-unitary probe measure without identifying a table (flat case)

For K=I an additional constructive use of P is possible. Let U_t solve the left unitary Brownian Itô equation dU_t=iΣ_a B_a U_t dW_a/√n−U_t dt/2 from U₀=I, with independent scalar standard Brownian motions. This is an auxiliary physical-matrix path, not the fixed-kick BGS dynamics. In the matrix-space covariance, Itô yields the finite semigroup identity

    Y_t=E|U_t><U_t| = e^(−t) Σ_(j≥0) (t^j/j!) M_j,   M₀=|I><I|.

For j≥1 the M_j have trace one and are ≤I/n, since 𝔈 is now unital trace preserving. The mean squared escape from P after j products is at most (j−1)² ε: project after each successive independent multiplication. The recursively projected field has covariance ≤P/n by positivity and unitality. Each new multiplication contributes at most ε squared leakage; the existing error is multiplied by a fresh letter with E B²=I, preserving its mean squared norm, so induction by the L² triangle proves the bound. Mixing over the Poisson coefficients yields leakage O((t²+t)ε), including the exact initial I in V.

For the positive subdensity Y_+=Y_t−e^(−t)|I><I|≤I/n, functional calculus gives √Y_+≥√n Y_+. By operator-monotonicity √Y_t≥√Y_+, so

    ||√Y_t−P/√n||²_F ≤ C[e^(−t)+(t²+t) ε].                          (9)

This supplies bounded-operator physical unitary probes approximating the unknown flat plane at the same polynomial squared precision for logarithmic t. It does *not* guarantee Haar mixing of the Lie group generated by these Brownian directions in logarithmic time, nor establish a domain table multiplication law from these moment estimates.

The exact commuting local algebra / fixed-point matrix-product-state structures apply at zero defect; compare J.I. Cirac et al., *Matrix Product Density Operators: Renormalization Fixed Points and Boundary Theories*, https://arxiv.org/abs/1606.00608. A. Kitaev's dimension-uniform finite approximate C*-algebra theorem in *Almost-idempotent quantum channels and approximate C*-algebras*, https://arxiv.org/abs/2405.02434, starts from stronger, completely bounded control in its channel formulation. Equations (1)–(9) do not assert that relative Hilbert–Schmidt idempotence controls that norm, or that a generic two-projection perturbation gives the on-site commuting-factor decomposition. The actual correlated same-observable Lie dispersion cannot be inferred merely from the independent V,W commutator bound: the repeated Gaussian has a possibly coherent mean, requiring its separate Jacobi/trace test if used. Nor is the unknown native tangent proved approximately associative by this argument.
