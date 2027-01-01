# Triangle fusion holonomy is an actual localized Lie filter, not an inaccessible product

**Scope.** Exact algebraic identity for three physical rank-r projection generators with isoclinic pair overlaps. It extracts internal cycle spectral bands as rank-reduced *partial isometries* using Lie operations. It does not by itself generate the individual range projectors additively, nor prove quantitative native rank reduction from arbitrary almost-Lie covariance.

Let P,Q,R be orthogonal projections of equal rank r on a Hilbert space, with P Q P=a P, P R P=b P, Q R Q=c Q (and the reversed identities), 0<a,b<1, 0<c≤1. Fix isometries T_P,T_Q,T_R onto their ranges, so T_P* T_Q=√a U_PQ etc. Let

    K_Q=P Q(I−P)/√(a(1−a)),      K_R=P R(I−P)/√(b(1−b)).

Then these are complex-linear Lie observables from the projection generators:

    P Q(I−P)=½([P,Q]+[P,[P,Q]]),

and similarly R. Both K_Q K_Q*=K_R K_R*=P; K_Q²=K_R²=0. Denote the internal operator M=K_Q K_R*, supported on ran P. Then

    M = T_P ( [√c U_PQ U_QR U_PR*−√(ab)I_r]/√((1−a)(1−b)) ) T_P* .       (1)

Indeed P Q(I−P)R P = P Q R P−P Q P R P; substituting the overlap polar factors gives (1). Thus on ran P, M is a normal affine function of the genuine triangle unitary C=U_PQ U_QR U_PR*. There is no independent physical copy or external internal gauge.

The key Lie localization uses X=[K_Q,K_R*], whose diagonal blocks for P⊕P⊥ are

    X_P=M,      X_(P⊥)=−K_R* K_Q.

Direct multiplication gives

    [X,K_Q]=2 M K_Q,       [X*,K_Q]=M* K_Q+K_R.           (2)

The second follows K_Q K_Q*=P. Therefore M K_Q and M* K_Q lie in the complex Lie span of P,Q,R, although a general product would not. For each j≥0, [X,M^j K_Q]=2 M^{j+1}K_Q, so arbitrary ordinary complex polynomial f gives f(M|_P) K_Q in the generated Lie algebra (constant term acts as P on the left). Exact spectral interpolation on the distinct eigenvalues gives, for any spectral band S of C,

    L_S=1_S(C)_{P} K_Q,
    L_S L_S*=1_S(C)_P,    L_S*L_S=K_Q* 1_S(C)_P K_Q,    L_S²=0,             (3)

where the first projection is via T_P. The two support projections have rank number of C eigenvalues in S (with multiplicity) and lie on opposite sides of P. Thus at least two occupied distinct eigenvalues of the triangle cycle produce strictly lower-rank additive partial isometries, not merely a formal noncommuting loop. Their commutator [L_S,L_S*] is the difference of these rank-m projections. We do not silently infer that either individual projection is in the Lie span: trace and rank-one generator accessibility are substantive. In a factor model with scalar cycle, (1) is scalar and this extraction does not reduce multiplicity, exactly as necessary.

## Ward and perturbation bookkeeping

Suppose degree-s collective J is given and a finite list of Hermitian inputs P,Q,R has normalized vector Ward errors. The complex Lie construction has ||J(A)||≤s||A||op, and for any matrices A,B,

    ||J([A,B])Ψ|| ≤ s(||A||op||J(B)Ψ||+||B||op||J(A)Ψ||).

Scalar coefficients in (2) contribute inverse angles √(a(1−a)),√(b(1−b)). For a fixed polynomial f(z)=Σ d_j z^j on M, implement each monomial by j commutators with X and division by 2^j. The op corrections satisfy ||K_Q||=||K_R||=1, ||X||≤1 and ||M||≤1. If δ_K=max(||J(K_Q)Ψ||,||J(K_R)Ψ||), then ||J(X)Ψ||≤2sδ_K, and recursion gives ||J(M^j K_Q)Ψ|| ≤ s/2 × previous + s²δ_K; hence a conservative bound on ||J(f(M)K_Q)Ψ|| is C_s Σ |d_j|(1+s)^j δ_K. This estimate respects each actual Lie operation; arbitrary spectral interpolation in dimension r need not have controlled coefficient norm or degree. Quantitative selection needs a suitable spectral gap and preferably Fourier filtering of a bounded internal generator, not the mere existence of exact spectral polynomials.

If P,Q,R are actual projections with only approximate isoclinicity, define K_Q,K_R by the same formulas. Then K_Q K_Q*−P = [(PQP)−(PQP)^2]/(a(1−a))−P. Its op or normalized-HS norm is at most C||PQP−aP||/(a(1−a)), and analogous for R. The identity [X,K_Q]=2 M K_Q remains EXACT for arbitrary oriented offdiag K_Q,K_R (because X_P=M and X_perp=−K_R* K_Q). The second identity becomes [X*,K_Q]=M* K_Q+(K_Q K_Q*)K_R, with error (K_Q K_Q*−P)K_R. In particular localization of positive powers of M is robust without assuming exact isoclinicity; actual M may now be non-normal, so spectral projection inference (3) would require a controlled comparison to a normal operator, or positive Hermitian combinations extracted by (2). The trace-zero internal correction remains a legitimate Lie test. No native near-isoclinic-plus-cycle classification follows just from entropy packet closure.

## Upgrade: a rank-one filtered triangle with nondegenerate residual angle gives an entire accessible SU(3) star

The second offdiagonal map can be filtered by the same internal M without extracting M individually. Indeed [X,K_R]=M K_R+K_Q, so [X,M^j K_R]=M^{j+1}K_R+M^j K_Q. Inductively subtract the already available M^j K_Q and obtain M^j K_R for every j≥0, then apply the same spectral polynomial f(M|_P) to both maps. If the selected internal C eigenvector u has multiplicity one, the filtered pair is L_Q=P_u K_Q=|u><q|, L_R=P_u K_R=|u><r'| with q=K_Q* u, r'=K_R* u, both unit in P⊥. Their overlap equals <q,r'>=<u,M u>=m (the selected M eigenvalue). If |m|<1, put z=(r'−m q)/sqrt(1−|m|²). Then u,q,z form an orthonormal star and

    |u><z|=(L_R−conj(m)L_Q)/sqrt(1−|m|²),
    |q><z|=[L_Q*,|u><z|],
    P_u−P_q=[L_Q,L_Q*],   P_u−P_z=[|u><z|,|z><u|].

Thus all traceless local su(3) matrix units/diagonal differences are genuine Lie observables; the individual P_u is still not claimed. If |m|≤1−c the orthogonalization cost is ≤O(c^{-1/2}); the previous polynomial/filter norm costs remain. If selected C eigenspace has multiplicity d, analogous L_Q,L_R have initial projections in P⊥ and cross-overlap mI_d, so define the same normalized difference; this produces three mutually orthogonal rank-d isometries with exact su(3) entries tensored by I_d. If |m|=1 the residual maps are proportional on that band and only su(2) is guaranteed. The SU3-star row-Markov completion theorem applies to genuinely available rank-one stars if their **full rotated family** retains power-small normalized averaged Ward and the native first-design/tangent gap; normalization after selecting one rank-one band may incur √N unless a quantitative collective extraction is supplied.
