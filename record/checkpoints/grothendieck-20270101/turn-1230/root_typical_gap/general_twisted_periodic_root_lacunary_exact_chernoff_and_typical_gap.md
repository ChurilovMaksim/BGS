# Typical-base homoclinic gaps suffice: exact lacunary Fourier independence and Chernoff concentration on the complete twisted periodic root group

**General theorem, candidate; no actual native rank premise supplied.** This strengthens the new general twisted unitary-cocycle trace theorem (source c47742e33abe84313125fa0eaefc159b48d050bbc67e7bf6316b9d870e040080). A rank/gap condition need hold only on a fixed positive fraction of base fibers with a sufficiently regular certificate, rather than at all bases or along all trajectories. The proof uses exact frequency orthogonality on the finite twisted-root group, followed by a positive Chernoff majorant. No classical root entropy factor, error multiplied by an exponential number of roots, Gibbs-independence assumption or independent base resampling. The native paired rank required for Half remains open; this theorem does not prove Sine₂. The classical frequency gap idea is related to main TRACE404 (toral connected filter cumulants), but the finite twisted-group factorization and its use for exponentially small bad-root mass in the new matrix-cocycle bridge are the new combination.

## 1. Uniform frequency dissociation at logarithmic gaps, including the wrap

Let B∈GL_d(Z) hyperbolic, C∈GL_d(Z) finite order commuting with B. Set A=B^T, D=C^T, G_h=ker(B^h−C on T^d), with counting probability. Let P_s,P_u denote stable/unstable spectral projections of A. Fix λ>1 and K such that ||A^j P_s||,||A^(-j)P_u||≤K λ^(-j), j≥0. There are fixed b,c>0 with

    |P_u k| ≥ c M^(-b),     0<|k|≤M, k∈Z^d.                         (1)

Indeed a nonzero integer vector cannot have P_u k=0, since A^j k would tend to zero through nonzero integer vectors. The projections have algebraic entries: obtain the spectral projectors on the generalized complex eigenspaces over a fixed splitting number field, and sum over |eigenvalue|>1. Choose one fixed integer clearing denominators. A nonzero component of P_u k is then a fixed algebraic linear form in k; its cleared algebraic norm is a nonzero integer, while every other conjugate is O(M). Taking the maximum over the finitely many components gives (1) with b the degree minus one (increase b to ≥1). No uniformity over B is needed.

For integer centers 0≤c_1<...<c_r<h suppose consecutive separations ≥L, first and last distances from 0,h ≥L/3. There exists K_0(B,C) such that, if L≥K_0 log(2+M),

    Σ_j A^(c_j) k_j ∈ (A^h−D) Z^d,    |k_j|≤M
     implies every k_j=0.                                           (2)

To prove this, write the sum as (A^h−D)n, n∈Z^d. The stable inverse of A^h−D is uniformly bounded for h sufficiently large; the unstable inverse equals (I−A_u^(-h)D_u)^(-1) A_u^(-h). The commutation ensures D preserves the subspaces. Consequently geometric sums over the separated dates yield

    |P_s n|≤C_1 M λ^(-c_1)/(1−λ^(-L)),
    |P_u n|≤C_1 M λ^(-(h−c_r))/(1−λ^(-L)).

For large enough K_0 these bounds force |n|<1 and n=0. If some k_j≠0, choose the last such j=j_*. Multiply the zero relation by A^(-c_j*) and project onto E^u; then

    |P_u k_j*| ≤ C_2 M λ^(-L)/(1−λ^(-L)),

contradicting (1) for the same sufficiently large K_0. Enlarging K_0 handles all fixed low h where the stated separated center constraints can hold. This proof includes C=-I and all finite orders; without the two endpoint gaps the integer n need not vanish.

The character annihilator of G_h is exactly (B^h−C)^T Z^d = (A^h−D)Z^d, by the finite invertible torus endomorphism. Thus for arbitrary complex trigonometric polynomials p_j on T^d of Fourier support |k|≤M, expanding their product gives the exact equality

    E_{x∈G_h} ∏_{j=1}^r p_j(B^(c_j)x) = ∏_{j=1}^r ∫_{T^d} p_j.      (3)

It holds at growing r with no r factor in the required separation, because the sums are geometric. It is not full probabilistic independence of the base points.

## 2. Positive certificate on a fraction of fibers

Let G⊂T^d be a Borel set of genuinely good bases for a rank/gap condition. Assume a certificate 0≤f≤1_G, ∫f≥p for some fixed p>0, with a trigonometric polynomial P, 0≤P≤1, mean ∫P=∫f, |P−f|≤p/16 uniformly, Fourier support M. Such P is supplied by product Fejer smoothing of any continuous f, with M chosen via its actual modulus. For a varying Hölder certificate of fixed exponent α and seminorm H, a polynomial M in (H+1)/p suffices. No lower bound on the volume of tiny components is demanded separately.

At any base, for a=1−e^-1,

    exp(−1_G) ≤ 1−a f ≤ 1−a P+ a p/16,

and the last expression is everywhere positive. Apply (3) and exponential Markov to obtain

    Pr_{G_h}{ Σ_j 1_G(B^(c_j)x) ≤ pr/2}
      ≤ exp(pr/2) [1−a(∫f−p/16)]^r
      ≤ exp(−c_0 p r),                                            (4)

where c_0=(15/16)(1−e^-1)−1/2>0. The polynomial approximant is used as a termwise majorant BEFORE multiplying and averaging, so no accumulated additive Fejer error appears even when r grows. The law of x is exactly the finite counting probability, not a random classical orbit process.

A concrete certificate follows if a singular-value function s_{k+1}(Φ(x)) is Hölder with seminorm H and s_{k+1}≤1−2g on a Haar fraction p: f(x)=min(1,max(0,(1−g−s_{k+1}(Φ(x)))/g)). Then f≤1_good for good={s_{k+1}<1−g}; ∫f≥p. Its Hölder constant is at most H/g by the standard singular-value Lipschitz bound in operator norm. A bundle-dependent comparison must compare Φ in unitary charts, under which singular values are unchanged. This is a demand on the actual physical mean; no arbitrary growing modulus is assumed.

## 3. Application to the exact full twisted-root unitary return

Use the hypotheses and notation of the general twisted matrix-cocycle theorem c47742e3. Take G to be the bases where at most k_h singular values of Φ_h exceed 1−g_h, with a certificate as above of fixed positive mean p. Increase its logarithmic physical block length L_h (if needed) to ensure L_h/2−O(1) endpoint gaps and (2) for the Fejer degree M_h. This still permits L_h=o(h) if log(M_h+Q_h+D_h+h)=o(h), and permits arbitrarily prescribed inverse-polynomial D_h ε_h as in that source. The centers generated by its partition have min separation ≥L_h−O(1). Since these centers are fixed before x, (4) applies.

On the good fraction of finite root trajectories the earlier exterior-power bound (4) of c47742e3 with at least (p/2)r_h qualifying centers gives trace norm ≤2k_h+D_h exp(−p g_h r_h/4). On the exceptional trajectories use the trivial D_h and their exponential frequency bound (4) above. The exact full twisted-root trace therefore satisfies

    |E_{x∈G_h} Tr R_h(x)| ≤ 2k_h
      + D_h exp(−p g_h r_h/4) + D_h exp(−c_0 p r_h) + D_h ε_h.      (5)

The entire base trajectory need not be good, and no pointwise frame rounding or uniform-in-all-fibers gap is required. With polynomially controlled regularity and Q_h,D_h polynomial in h, L_h=O(log h); for h comparable to N and D_h=N^4 the error is o(1) under N g_h/log² N→∞ and any fixed p>0. With k_h=o(N) the original native paired Half trace normalization is compatible with (5), provided the actual rank condition at positive Haar mass and certificate are separately established. Neither that premise nor the full unmarked BGS hierarchy follows from this general result.

The scalar trace bound extends each fixed representation/fiber growth class to which the same physical cocycle assumptions apply. The actual hard task is now positive-volume physical rank smallness (not uniform base or a full gap). This is distinct from a mere Markov bound on bad centers, which would leave a polynomial or constant exceptional mass multiplied by D_h.
