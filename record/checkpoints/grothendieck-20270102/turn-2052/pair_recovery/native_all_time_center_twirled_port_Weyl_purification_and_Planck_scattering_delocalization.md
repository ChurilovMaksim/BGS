# Actual all-time physical rank-one Weyl-return purification and Planck scattering delocalization

**Native all-time marked sector, not scalar BGS.** This uses TRACE1506's actual uniform logarithmic atom exclusion for *every nonzero* ordinary Weyl row and all signed physical clocks, plus exact physical center averaging and broad Gaussian normalization. It is complementary to the short-return/optical sources89801db8 and73e8547d. It distinguishes a surviving explicit scalar leakage from nonzero-marked scattering, including at long times. In particular it gives a genuine all-time exclusion of concentration of a physical rank-one scattering vector in any deterministic Planck-sized Weyl aperture. No arbitrary signed root-array replacement or full twirl-to-scalar claim.

## 1. Actual center-twirled marked port and exact scalar leakage

At each odd N use one admitted broad physical positive aperture P, a=Tr P/N, ||P||op<=C, aN->infty. For the strongest conclusions assume a log N->infty (true for a fixed positive-mass smooth aperture). Let c range uniformly over the true N² ordinary Weyl center translations, P_c=W_c P W_c*. Draw x_c complex Gaussian with covariance C_c=P_c/(aN) and normalize v_c=x_c/||x_c||; both use the same center/port throughout a word. This is a true physical normalized rank-one port, no independent map randomization.

In the normalized Weyl basis write P=sum_l P_hat(l) W_l, P_hat(l)=Tr(W_l*P)/N. Conjugation by W_c acts by an exact character chi_l(c), with ordinary deck signs canceling in conjugation. Weyl multiplication W_l W_k=epsilon_(l,k) W_(l+k mod N), epsilon unit modulus in the chosen representative convention. Let l0 be the unique representative congruent to -k. For arbitrary signed physical clock m and arbitrary k modulo N, define

    q_(k,m)=<v_c,W_k U^m v_c>,
    d_(k,m;c)=(P_hat(l0)/a) chi_l0(c) epsilon_(l0,k) p_m/N.        (1)

This d is exactly the scalar label's contribution to the conditional unnormalized Gaussian mean, not a phase approximation or a guess of scalar coefficient. Since P>=0, |P_hat(l)|<=a for every l, so |d|<=1. The conditional Gaussian mean is

    mu_(k,m;c)= E_x x_c* W_k U^m x_c
               = sum_l (P_hat(l)/a) chi_l(c)
                             epsilon_(l,k) Tr(W_(l+k) U^m)/N.

Finite Weyl-character orthogonality over c therefore gives

    E_c |mu_(k,m;c)-d_(k,m;c)|²
       = sum_(l≠l0) |P_hat(l)/a|² |Tr(W_(l+k) U^m)/N|².          (2)

The crucial actual input is TRACE1506, all-label-log-spectral-row conclusion: for EVERY nonzero ordinary Weyl label, uniformly over all signed physical m,

    |Tr(W_j U^m)|/N <= C/sqrt(log N), j≠0.

Applying this genuine all-time estimate in (2), and exact P Parseval (sum_l |P_hat(l)|²=Tr P²/N<=C a), gives C/(a log N). There is no assumption on p_m, the identity row.

For A=W_k U^m unitary the complex Gaussian variance is Tr(C_c A C_c A*)<=Tr C_c²<=C/(aN). Also if S=||x_c||², then x_c*A x_c=S q_(k,m), so |q-x_c*A x_c|<=|S-1| and E|S-1|²=Tr C_c² (all c). Combining the exact centering and the two errors yields the uniform native bound

    sup_(k,m) E_(c,v) |q_(k,m)-d_(k,m;c)|²
                        <= C[(a log N)^-1+(aN)^-1].              (3)

This includes long proportional and beyond-Heisenberg signed times, not an extrapolation from Egorov. It also includes k=0, for which d=p_m/N. The averaging over physical centers is essential for (2); no claim for every fixed center follows just from this identity. If P=I, only l=0 survives in its Weyl expansion, so d is zero for k≠0 and exactly p_m/N for k=0, and center averaging is unnecessary. For more general broad smooth P, large labels outside its dominant Fourier range have small normalized scalar leakage; no extra rate is needed for the theorem.

For any fixed finite complete-sewn same-port word with A_j=W_(k_j) U^(m_j), rank-one multiplication gives Tr(Q_v A_1 ... Q_v A_r)=prod_j q_(k_j,m_j). By telescoping products of numbers all of modulus <=1, (3) implies

    E |prod_j q_(k_j,m_j)-prod_j d_(k_j,m_j;c)|
                    <= C_r[(a log N)^-1/2+(aN)^-1/2].           (4)

Uniform all prescribed labels/times, arbitrary dependence between different factors, same actual port. Arbitrary bounded center/probe/origin multiplier only decreases the corresponding absolute error. If any scalar leakage is zero or tends to zero, that fixed word is suppressed. Formula (4) does not bound a growing sum with uncontrolled total coefficient variation. In particular q stationary sewing uses N² full Weyl labels: the individual estimate (3) does not justify deleting their complete sum.

## 2. Exact full physical scattering frame and deterministic Planck label patches

Define full normalized scattering vectors in C^(N²)

    F_m(k)=q_(k,m)/sqrt(N),
    L_m(k)=d_(k,m;c)/sqrt(N),
    R_m=F_m-L_m.

Exact Weyl Parseval for the rank-one matrices U^m Q_v gives, at each actual center and port,

    sum_k F_m(k) conj(F_n(k))
       = Tr(U^m Q_v (U^n Q_v)*) = <v,U^(m-n)v>.                 (5)

In particular ||F_m||²=1 for every m. The scalar leakage has a much smaller FULL frame norm:

    ||L_m||² = |p_m/N|² [sum_l |P_hat(l)/a|²]/N <= C/(aN).

Hence ||R_m||=1+O((aN)^-1/2) deterministically and uniformly in m,c,v, and its Gram differs from (5) entrywise by O((aN)^-1/2). This is the exact diffuse physical scattering frame; it is not the independent unmarked trace scalar.

From (3),

    sup_(k,m) E |R_m(k)|² <= C/(N a log N).

Thus for ANY prescribed deterministic subset S_(N,m) of Weyl labels, independent of the sampled physical center and port, with |S|<=D N,

    E sum_(k in S) |R_m(k)|² <= C D/(a log N) ->0,               (6)

uniformly over all signed m. The same holds for F_m by triangle and the deterministic small total norm of L_m. This includes every Planck-sized deterministic chord aperture (O(N) two-dimensional labels, any shape/location) and even |S|=o(N a log N). Markov gives convergence in probability of its captured physical scattering mass to zero. This is a genuine all-time Planck-aperture delocalization of the physical rank-one scattering vector. It does NOT apply to a label aperture selected using the same port or center, nor to a correlated stationary root-dependent aperture without a separate conditional estimate; nor does it bound the normalized signed sum of unknown root coefficients on that region.

There is an exact contrast with the exceptional scalar projection: because ||F_m||=1, the N²-label diffuse complement carries essentially all the frame norm, even though each individual nonzero mark vanishes in (3) when its leakage is negligible. The optical production is not an individual-mark limit.

## 3. Long-clock local near-orthogonality of the full scattering vectors

Fix any block M,M+1,...,M+L-1, arbitrary signed starting clock M. By (5) its full Gram depends only on the short signed differences, not on M. The earlier native short-return Bessel theorem89801db8 applies to a translated broad port if its actual relative QE holds uniformly in c, or with eta² replaced by its mean square over c. No such uniformity is silently assumed here. With that premise and L in the admitted logarithmic corridor, L/(aN)->0,

    sum_(0<|t|<L) E |<v,U^t v>|²
       <= C[eta²+L rho^(2L)/N²+L/(aN)] = o(1).

Even WITHOUT this additional QE premise, (3) at k=0 and the true native short trace bound give the same o(1) squared budget for any diverging L with L/(a log N)->0, L rho^(2L)/N²->0. Thus the center-twirled theorem alone suffices for a slowly diverging local block, and P=I has exact relative QE.

There are at most L pairs of positions at each difference t, so the exact full Gram G_F obeys

    (1/L) E ||G_F-I||HS² <= sum_(0<|t|<L) E|<v,U^t v>|² = o(1).

For the centered Gram G_R the uniform entrywise difference bound of section 2 adds at most C L/(aN) to this normalized squared estimate. Consequently

    sup_M (1/L) E ||G_R(M,...,M+L-1)-I||HS² ->0.                 (7)

This is actual long-clock local optical near-orthogonality in the average Frobenius sense, with arbitrary starts (not assertion of operator norm convergence). For macroscopically separated clocks m,n, their full covariance is the actual rank-one return in (5), which need not be controlled by the local result. For source/target histories depending on the same marks/port, neither (6) nor (7) permits a substitution of one chosen scalar projection for the complete contraction.

The result isolates an actual diffuse marked long-time scattering sector, full local-clock orthogonality, and the precise scalar leakage. It does not evaluate the original exceptional scalar cubic, the optical production-vs-drift balance, or J2.
