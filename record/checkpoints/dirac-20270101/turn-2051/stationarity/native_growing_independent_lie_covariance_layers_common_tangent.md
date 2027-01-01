# Growing independent Lie covariance layers with one common actual seed-containing and infinitesimally stable tangent

**Status.** Conditional on an extensive actual common-horizontal frame at Heisenberg error, iterate the actual independent Gaussian bracket noncollapse theorem 4e9cb479 (`native_independent_gaussian_bracket_noncollapse_and_weighted_rank.md`). We construct a growing family of diffuse covariance layers with flat physical matrix variance, polynomial true native adjoint Hellinger invariance and polynomial integrated Ward energy. A second restarted test diffusion yields **one and the same genuine small tangent P(x)** simultaneously containing all growing precursor and bracket covariances, approximately infinitesimally normalized by every one of them, and capturing all independent cross-bracket covariances of the growing family at power accuracy. This is an approximate Lie structural inverse, not a dimension-uniform Lie-algebra rounding; no assertion that effective covariance rank exceeds N or that the unheated BGS deficit closes.

## 1. Initial genuine diffuse seed and native common-law moments

Use the actual X_j and auxiliary mixed lazy law of 6f2e45f7, with the original symmetric true holonomy law called nu as in that source and fc047162. It includes fixed positive mass of the strong actual all-base design h (q<=N^-10 on positive contractions) and actual dispersion law g of 76a0c93f. Write e²=N^(-1+o(1)) for the uniform integrated true fixed-label collective error, with the same bounded composition factors, and kappa_N<=1, kappa_N>=N^-o in the lower-bound sense for the true dispersion law. All true labels are evaluated at their actual frozen winding base. Auxiliary laws below are mathematical test choices, never substitutions for uncontrolled chronology.

Let J0=floor(N^1/4), Y0=J0^-1 sum_(j<J0)X_j, the actual normalized rotated rare-curvature prefix covariance of the previous result. It has trace one, physical matrix variance S0=I+o(N^-9), and ||Y0||op<=N^-epsilon_*+o(1). The lazy Ward propagation (6f2e45f7) and the finite entropy-average square-root bound (d46860f6 §4) give

    E0=integral Tr(T Y0) dx <= N^(-3/4+o(1)),
    h0(x)=E_nu ||U_g sqrt(Y0) U_g*−sqrt(Y0)||_F² <= C log N N^(-1/4). (1)

The second holds uniformly at every base regardless of the frame. The covariance law depends on the genuine D, native labels and earlier specified analytical rotations, not on the unknown horizontal frame. The actual tangent T is used solely to measure its Ward error.

## 2. Three dimension-independent covariance transfer estimates

For uncentered second-moment covariance Ω of a random real matrix Hilbert vector D, Ω=E|D><D|. If D and D' are any coupled vectors of finite second moment, then

    ||sqrt(Ω)−sqrt(Ω')||_F² <=2 E||D−D'||²_(2,N).                     (2)

One exact proof: form M_D:L²(sample)->matrix-Hilbert by M_D f=E[D f], so M_D M_D*=Ω and ||M_D−M_D'||_F²=E||D−D'||². Restrict its domain to the finite-dimensional span of all coordinate functions of D and D' (the orthogonal complement is killed by both), then apply the finite rectangular square-root inequality proved in aa64f4a9. This also handles continuous Gaussian coupling without a spurious infinite-dimensional auxiliary requirement.

Let Y be trace-one, with S_Y<=2I and centered Gaussian B,C independent of covariance Y. Its independent bracket D=i[B,C] has covariance Ω and trace W. For every unitary physical g, couple B and B_g with respective covariances Y and Ad_g Y Ad_g* via their square roots, and independently couple C and C_g in the same way. Their respective mean squared physical Hilbert differences equal h_g(Y)=||Ad_g sqrt(Y) Ad_g*−sqrt(Y)||_F². Then

    D−D_g=i[B−B_g,C]+i[B_g,C−C_g].

Independence of the two coupling pairs and matrix variance bounds for C,B_g give E||D−D_g||²_(2,N)<=C h_g(Y) with an absolute constant; use the two-term squared triangle and E||[A,C]||²<=4||S_C||op E||A||² for A independent of C. Since D_g has covariance Ad_g Ω Ad_g*, (2) yields exactly

    h_nu(Ω/W) <= C h_nu(Y)/W                                         (3)

for W>0. The sign/phase scalar of the physical adjoint representation is immaterial. The Bessel and independent-product second-moment estimates of 4e9cb479 §3 additionally give

    ||Ω||op<=C ||Y||op,  S_(Ω/W)<=C I/W.                              (4)

Here W<=C by bounded matrix second moments, and is a scalar depending on base and the specified covariance, not on any frame measurement.

Refresh the normalized bracket covariance D0=Ω/W by the true all-base h design, setting R=E_h U_h D0 U_h*. The physical matrix variance of R satisfies ||S_R−I||op<=C q/W, and its covariance op norm cannot increase. Because h has fixed positive mixture weight in nu, the block-row mixture square-root inequality applied to R versus D0 gives

    ||sqrt(R)−sqrt(D0)||_F² <= C h_nu(D0).

Use the triangle under U_g conjugation between R and D0, then average nu: h_nu(R)<=C h_nu(D0)<=C h_nu(Y)/W. This does not assume ν commutes with the refresh law or use any approximation of physical gates. Finally mixing R and Y with fixed weights one half preserves trace, flat matrix second moment and the bound h_nu((R+Y)/2)<=C(h_nu(R)+h_nu(Y)) by the rectangular mixture inequality of d46860f6.

## 3. Growing layers, preserving polynomial precision in the actual frame

Define recursively Y_i, Ω_i, W_i, R_i as in §2 (Ω_i is the bracket covariance of two independent Gaussians of Y_i). Set

    Y_(i+1)=(Y_i+R_i)/2.                                              (5)

The Gaussian brackets are test fields. Their actual algebraic span is contained in the span of commutators of earlier test directions. This differs from a hypothetical enlargement of the uncontrolled physical dynamics. Mixing old and new layers retains both precursor and derived directions. Refresh and normalization use covariance fields at each base, not the horizontal frame state. In particular every law in (5) remains independent of the unknown frame, as was Y0.

For every Gaussian layer with S_i<=2I and h_i sufficiently polynomially small, the independent noncollapse theorem 4e9cb479 §1 under the actual dispersion sublaw gives scalar

    W_i>= c kappa_N²/log(2N).                                         (6)

Uniformity holds on **all actual bases** because (3), the initial h field and the dispersion law have uniform base constants. For the Ward trace of Ω_i, independence and the ordinary op Gaussian moment E||B||op²<=C log(2N) give from the exact representation Lie identity

    integral Tr(T Ω_i) <= C log(2N) integral Tr(T Y_i).

For clarity, pointwise ||J(i[B,C])Psi||²<=C(||B||op²||J(C)Psi||²+||C||op²||J(B)Psi||²), and average independent copies with S<=2I. Refresh by a true h draw independent of the bracket law using the actual collective representation: for any vector v independent of the normalized bracket, E||J(D/√W_i)v||²<=C/W_i||v||² by (4) and four individual slots. Pull J through R_h, use the actual fixed-label integrated e² to bound the new state displacement, and square the two terms. Thus

    integral Tr(T R_i) <= C sup_x W_i^(-1) [log(2N) integral Tr(TY_i)+e²].

All Ward estimates depend only on quadratic covariance moments, not the realized Gaussian op norm of a nonindependent product.

Let K_N=C_* log²(2N)/kappa_N²>=2, with a large fixed C_* to absorb constants in (2)–(6) and true mixture weights, and E_i=integral Tr(TY_i). If the induction hypotheses hold through i, equations (3)–(6) give uniform recurrences

    h_(i+1)(x)<=K_N h_i(x), ||Y_(i+1)||op<=K_N||Y_i||op,
    E_(i+1)<=K_N (E_i+e²),    S_(i+1)=I+o(N^-9).                      (7)

The matrix variance assertion follows from averaging flat old variance and refreshed variance ||S_R−I||<=C q log(2N)/kappa_N²=o(N^-9), uniformly in i. Set d_* = min(epsilon_*/8,1/100) and m_N=max(0,floor(d_* log N/log K_N)−1). Since log K_N=o(log N) and tends to infinity, m_N→∞ and 2^(m_N+1)=N^o(1). By induction using (1) and (7), for all i<=m_N+1,

    ||Y_i||op<=N^(-3epsilon_*/4),    h_i(x)<=N^(-1/5),
    E_i<=N^(-7/10),     S_i=I+o(N^-9).                                 (8)

These inequalities hold eventually with slack: K_N^(m_N+1)<=N^d_*, and E_i<=K_N^i(E0+2e²), while (1) has initial powers −3/4 and −1/4; the original epsilon_* bound absorbs the d_* loss. Thus polynomial-small h_i remains much smaller than the subpower lower (6) at every step. This validates the use of (6) and all preceding recurrences rather than assuming it for growing i. Effective covariance rank 1/||Y_i||op still grows polynomially at every layer. This is an algebraic test depth growing with N, no claim of efficient physical implementation of the Gaussian coefficient basis or of an explicit numerical κ convergence rate.

## 4. One later true-Heisenberg-scale restart contains every preceding covariance

Use seed Y_*=Y_(m_N+1). Its physical matrix variance is flat, Ward integral <=N^-7/10, and covariance op<=N^-3epsilon_*/4. Define the auxiliary symmetric exponential law exp(i a_* B_*) with B_* centered Gaussian of covariance Y_*, a_*=N^-3/20. Its **exact collective squared state displacement** is at most a_*² J(B_*) Ward squared, hence integrated mean <=N^-1. Keep a fixed positive mass of the original genuine symmetric nu, and use the newer mixed lazy law L_* on matrix covariances. For any fixed 0<gamma<min(.01,epsilon_*/100) set alpha=N^(-1+gamma); use its geometric restart with seed Y_*,

    X_* = alpha sum_(j>=0) (1−alpha)^j L_*^j Y_* .

The proof of 6f2e45f7 §2 applies verbatim because the new Gaussian seed has bounded flat variance, actual collective derivative identity and the mixed law integrated squared defect <=N^-1+o(1). Its Ward integral is <=N^-gamma+o, covariance norm <=N^-3epsilon_*/4, and basewise mixed Hellinger defect <=C alpha logN by exact restart entropy, as in a61d20f1. The Ky Fan dominance now gives Tr(P_s Y_*)>=Tr(P_s X_*) for every spectral top projector. The coarea selection of a61d20f1 still applies: small ranks <N^(epsilon_*/2) cost N^-epsilon_*/4, true upper rank and Ward estimates use (2), and the Grassmann cost bound uses the same entropy. With beta=N^-gamma/8, for all bases outside o(1) mass select one P=P_s, d=rank P satisfying

    N^(epsilon_*/2)<=d<=2N^(1+tau),   Tr(TP)/d<=N^(-gamma/4),
    Tr(P_(4s) Y_*)>=1−beta,    Tr(P_(4s) X_*)>=1−beta,
    E_nu ||U_g P U_g*−P||_F²/d<=C N^(-1/2+3gamma).                    (9)

Here tau>0 is any prescribed fixed rank slack as in f6c4f4db. The same generator chord inequality and uniform Gaussian tail estimate of 6f2e45f7, with scale a_*, now give

    E_(B_* covariance Y_*) ||[H_(B_*),P]||_F²/d <= C N^(-1/5+3gamma).  (10)

The a_*^-2 conversion contributes N^3/10; the phase-cap tail still decays faster than any fixed power by selecting a sufficiently large fixed Gaussian moment. The expression is quadratic in the physical Hermitian generator B_*. Neither norm-bounded basis nor exact compact subgroup has been assumed.

By (5), for every 0<=i<=m_N+1 one has Y_* >=2^(-(m_N+1−i))Y_i and, for i<=m_N, Y_* >=2^(-(m_N+1−i))R_i. Thus (9),(10) and the subpower bound on 2^m yield **simultaneously** at the same chosen base and same P for every Y_i and R_i in their indicated ranges,

    Tr((I−P_(4s))Y_i), Tr((I−P_(4s))R_i) <= N^(-gamma/8+o(1)),
    E_(B covariance Y_i) ||[H_B,P]||_F²/d,
    E_(B covariance R_i) ||[H_B,P]||_F²/d <= N^(-1/5+3gamma+o(1)).      (11)

There is no union of fiber-dependent good sets in this step: positive covariance domination is pointwise and holds for the whole growing family, and the generator leakage is a linear functional of its covariance. This is the stronger joint tangent assertion. It holds for either the Gaussian test leaves or any real field laws with the same second moments. The exponential test gates are not claimed to be physical winding matrices; the original ν part is genuine as before.

## 5. Unrefreshed and all mixed independent brackets stay in the same tangent

For each i<=m_N the raw normalized bracket covariance D_i=Ω_i/W_i is close to its refreshed R_i: as in §2, ||sqrt(D_i)−sqrt(R_i)||_F²<=C h_i/W_i<=N^(-1/5+o(1)). The elementary trace-class factorization of squares yields ||D_i−R_i||_1<=2||sqrt(D_i)−sqrt(R_i)||_F<=N^-1/10+o. Thus all raw D_i share the same trace containment (11), including P_(4s), at polynomial precision. We can also recover their generator leakage without a dimension factor. Couple their respective Gaussian fields A,A' through the two positive square roots, so E||A−A'||²_(2,N)<=N^-1/5+o and matrix variance E(A−A')²<=2(S_(D_i)+S_(R_i))<=N^o I by (4),(6). The actual selected P has flat physical Casimir at squared rate O(N^-1/2+3gamma) by the purification argument of aa64f4a9 using the true one-copy gap and (9). Its isotropic Gaussian test C in the range P therefore admits the same deterministic clipped C' with E(C')²<=10I and E||C−C'||²<=C N^-1/2+3gamma. Take this C independently of the A,A' coupling. Then the squared commutator between Delta=A−A' and C is bounded in mean by the two independent pieces

    C0 E||Delta||² + N^o E||C−C'||² <= N^-1/5+o + N^-1/2+3gamma+o.

Since ||[H_A,P]||_F²/d=2 E_C ||(I−P)i[A,C]||²_(2,N) for isotropic C of the real range, this estimate and (11) transfer the same generator leakage bound N^-1/5+3gamma+o to every raw D_i. This removes a possible N factor from comparing covariance kernels using operator norm of an arbitrary unit matrix test.

Finally define positive bracket covariance Ω(X,Y) of two independent real fields with covariances X,Y. It is separately **positive linear** in each covariance: expanding in any Hermitian tr_N basis, the bracket map is a fixed real bilinear map, and Ω is its linear tensor pushforward of X⊗Y. Hence it preserves positive-order domination of each argument separately. For any 0<=i,j<=m_N, (Y_{m_N}) dominates Y_i and Y_j by factors at worst 2^-m_N, so

    Ω(Y_i,Y_j) <= 2^(2m_N) Ω(Y_(m_N)).

The final raw normalized Ω(Y_(m_N))/W_(m_N) was just proved to share trace containment in P_(4s), while its trace W_(m_N)<=C by flat matrix variance. Therefore at every selected base, simultaneously for all these growing independent pair choices,

    E_(independent B~Y_i,C~Y_j) ||(I−P_(4s))i[B,C]||²_(2,N)
       <= N^(-gamma/8+o(1)).                                          (12)

For i=j the genuine lower energy (6) makes this also a relative leakage bound with the same power up to o(1). For i≠j no lower energy is assumed; (12) is absolute and remains useful for arbitrary fixed-weight mixtures of these layers. We have thus obtained a single small actual operator-space tangent containing all of a growing family of independent bracket layers, infinitesimally almost normalized by their genuine seed/covariance generators, with all independent cross brackets captured at the same small tangent and true holonomies nearly preserving it. The covariance operator norm lower-rank exponent is retained, but is not increased merely from (6). None of these properties says P itself is an exact Lie algebra or that the actual physical gates lie within native Bott precision of an irreducible compact normalizer. A dimension-uniform structural rounding or genuine covariance rank amplification remains the key open step.
