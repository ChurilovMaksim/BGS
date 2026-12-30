# Centered two-sided deformed Weyl frame bounds and the intrinsic first-order defect

**Exact companion to SHA ff4dcfdc7c8655ab6e7a71b1dc0fd1002903470a00ade957a8b2c767537bc73a.** Keep the same physical H_n(z), continuous conjugacy F, invariant probability mu=F_*dy, and normalized Hilbert--Schmidt inner product tr_n(X*Y). This companion strengthens its actual native Gram obstruction to the traceless family, and gives a polynomial upper bound with an exponent controlled by the tiny native perturbation, transported exactly to arbitrarily distant common L-orbits of the polynomial label window. It also proves a strictly nonzero scalar-free projective-conjugation defect at order 1/n for some fixed labels. These statements neither give a full frame spanning all of M_n nor estimate unmarked Heisenberg-clock traces.

## 1. Centered lower bound and strict first-order defect

Let B_R={z: |z|∞≤R}, and P_n^0(R) be the Gram of H_n^0(z)=H_n(z)−tr_n(H_n(z)) I. By the uniform comparison (12) in the source, P_n^0 compares to the character covariance matrix
P_mu^0(R)_(z,w)=∫ e((w-z)·x)dmu(x)−conj(∫e(z·x)dmu)∫e(w·x)dmu.
The entry error is at most three times the same RHS (12), since H_n(0)=I and every exact/limiting normalized trace in these products has modulus ≤1. Both matrices are PSD. The uncentered-minus-centered difference is PSD rank at most one.

The Dirichlet polynomial phi_R from source §4, with coefficient ℓ² norm one, obeys ||phi_R||_(L²(mu))²≥c R^(2-beta), beta<2. The probability mu is atomless because F is the continuous conjugacy (the expansivity and degree proof in source §3). Choose a fixed small r0>0 such that mu(B(F(y*),r0))≤1/16. On the complement of this ball some coordinate is separated from its center by ≥c r0 in circular distance. Its one-dimensional Dirichlet sum is bounded by C/r0 (by the geometric-series formula), while the other is bounded by 2R+1. After the normalization by 2R+1 this gives |phi_R|≤C/r0 on that complement, independently of R. Cauchy--Schwarz inside the ball therefore yields
|∫phi_R dmu| ≤ (1/4)||phi_R||_(L²(mu))+C/r0 ≤ (1/2)||phi_R||_(L²(mu))
for large enough R. Consequently its centered variance is ≥(3/4)||phi_R||²≥c R^(2-beta). The same coefficient vector tests the actual centered Gram, with errors bounded by O(R²) times (12). Choose the polynomial window R=floor(n^delta) from source §4 with the same m=floor(eta log n). Those total errors tend to zero; hence
||P_n^0(R)||≥c R^(2-beta).                               (A)
In particular the diverging frame obstruction is not merely the common scalar identity component, which has been removed exactly.

Moreover mu is not Haar: (13) gives at one center small ball mass ≥cR^-beta with beta<2, incompatible with Haar's O(R^-2). Density of finite trigonometric polynomials in continuous functions then gives some fixed nonzero z with c_z=∫e(z·x)dmu≠0. Equation (12) gives tr_n H_n(z)→c_z. Choose any fixed integer w such that the integer ordinary symplectic determinant sigma of G_n(w),G_n(z) is nonzero (possible for z≠0). The ordinary projective conjugation law would be phase e(sigma/n). Define its actual defect
D_n(w,z)=H_n(w)H_n(z)H_n(w)*−e(sigma/n) H_n(z).
Exactly by unitary conjugation invariance of normalized trace,
||D_n(w,z)||≥|tr_n D_n(w,z)|=|1−e(sigma/n)| |tr_n H_n(z)|.
Thus
liminf_(n odd→∞) n||D_n(w,z)||≥2π|sigma||c_z|>0.          (B)
This is a fixed-label order-1/n obstruction; it refutes any blanket o(1/n) ordinary Weyl projective-conjugation approximation for this particular canonical holonomy family. It does not assert a nonvanishing defect for every individual pair or every other possible definition of deformed observables. By exact routing and det L=1 the same defect is propagated unchanged to any common L^j image of these two labels, for each n and every integer j.

## 2. Inverse Hölder cap from the actual finite two-sided recurrence

Use a fixed adapted norm diagonalizing L (or L^T after conjugating by F0). In this norm the stable and unstable expansion magnitudes are lambda^-1 and lambda, lambda=3+2 sqrt(2). The native h is L plus a periodic correction v in the real lift, with Lip(v)≤kappa, where kappa is positive and can be taken extremely small by the exact literal kick; for definiteness use the available bound from the corrected physical hyperbolicity source or simply C tau from the bounded symbol vector field derivative. Choose lambda_-<lambda but >1 so close to lambda that
C_0 kappa/(1−lambda_-/lambda)≤1/2,
where C_0 is a fixed constant for the weighted geometric sums below. In particular with a fixed sufficiently large C_1 and literal tiny kappa one can take lambda_-=lambda(1−C_1 kappa); its log-ratio alpha=log(lambda_-)/log(lambda) satisfies 0<alpha<1 and 1−alpha=O(kappa).

Let F(y),F(y') have torus distance r small, and let m=floor(log(r0/r)/log lambda) for a fixed sufficiently small r0, changing constant factors for equivalent norms. The images L^T^j F(y), L^T^j F(y') remain within r0 for |j|≤m. By semiconjugacy and the uniform closeness F−F0=O(tau), the points h^j(y),h^j(y') then have small torus differences, uniformly on this two-sided interval. Choose r0 plus the closeness error within the no-wrap radius used in source §3, and lift each difference d_j to this small adapted norm chart. They satisfy
 d_(j+1)=L d_j+e_j, ||e_j||≤kappa||d_j||,
with no lattice jump by the radius choice. Denote stable and unstable components by superscripts s,u. Exact variation of constants on this finite interval gives
 d_j^s = L_s^(j+m)d_(-m)^s + sum_(k=-m)^(j-1) L_s^(j-1-k)e_k^s,
 d_j^u = L_u^(j-m)d_m^u - sum_(k=j)^(m-1) L_u^(j-1-k)e_k^u.
Let w_j=lambda_-^(m-|j|), B=max_j w_j||d_j||. The ratio w_j/w_k≤lambda_-^|j-k|, while the stable forward and unstable backward geometric factors are powers of lambda^-1. Each weighted sum is bounded by a fixed projection/norm constant times kappa B/(1−lambda_-/lambda), absorbing one factor lambda or lambda_-. The boundary terms are O(r0+tau) because w_j lambda^(-j-m)≤1 and w_j lambda^(j-m)≤1. Thus B≤C(r0+tau)+(1/2)B by choice of lambda_-. In particular
||d_0||≤C lambda_-^-m≤C' r^alpha.
This proves the inverse Hölder bound in every small torus chart, without any theorem asserting differentiability of the classical conjugacy. Hence the preimage of a radius-r ball under F has diameter at most C r^alpha in the flat physical torus. Its Lebesgue area is ≤C r^(2alpha). Equivalently
sup_x mu(B(x,r))≤C r^(2alpha),   0<r≤1.                 (C)
The constants and alpha may depend on the fixed native symbol/tau, not on n,R or the center. This cap is compatible with (13) of the source; the chosen upper exponent need not be sharp.

## 3. Upper frame estimate and all-clock transport

Let P(x)=sum_(z∈B_R) c_z e(z·x) for arbitrary complex coefficients. Choose a smooth compactly supported Euclidean frequency cutoff identically one on [-1,1]^2. Its inverse Fourier transform is Schwartz by repeated integration by parts. The periodic scaled kernel K_R defined by summing its R²-scaled translates has exactly this cutoff sampled at the lattice frequencies divided by R (by elementary integration across the periodized cells). In particular P=P*K_R, and
||K_R||_1≤C,  |K_R(x)|≤C_M R² (1+R dist(x,0))^-M
for arbitrarily fixed M, by the Schwartz envelope and summing translated cells. Cauchy--Schwarz using the positive weight |K_R| yields
|P(x)|²≤||K_R||_1 ∫ |K_R(x-y)| |P(y)|² dy.
For each y, integrate the kernel bound against mu using (C): the ball radius 1/R costs ≤C R^(2−2alpha); the dyadic annulus 2^j/R costs at most C R^(2−2alpha)2^(-(M−2alpha)j), summable for M>2alpha. Thus ∫|K_R(x-y)| dmu(x)≤C R^(2−2alpha) uniformly y. Integrating the Cauchy bound and ordinary Haar Parseval gives
∫|P|² dmu≤C R^(2−2alpha) sum_z |c_z|².
Equivalently ||P_mu(R)||≤C R^(2−2alpha). Equation (12) in the source, with the same polynomial R=n^delta and logarithmic truncation, controls the true Gram in operator norm by o(1) from this one. Combining with (A) gives the actual two-sided bounds
 c R^(2-beta) ≤ ||P_n^0(R)|| ≤ ||P_n(R)|| ≤ C R^(2−2alpha).           (D)
The nonuniform growth is unavoidable but the upper power exponent is controlled by the tiny actual Lipschitz perturbation kappa. Finally replace every label z∈B_R by L^j z for ANY integer j. By (5) in the source the full centered and uncentered Gram matrices are unchanged (normalized traces also unchanged). Thus (D) applies exactly at arbitrarily long common clock j; and the corresponding positive Bessel estimate for arbitrary normalized HS-pairing with this set of labels has bound C R^(2−2alpha), because the synthesis operator and its adjoint have the same squared norm as the Gram. No estimate for a union of independently moving clocks/labels follows from this common transform alone. In particular these bounds do not, on their own, replace the original full Weyl frame in a Heisenberg-time unmatched signed trace sum.
