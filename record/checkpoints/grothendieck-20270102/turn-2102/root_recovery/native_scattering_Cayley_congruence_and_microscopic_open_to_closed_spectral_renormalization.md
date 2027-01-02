# Exact scattering Cayley congruence and microscopic open-to-closed spectral renormalization

**General spectral theorem + conditional actual aperture input.** The unitary feedback scattering reduction d8b47e8 becomes an exact microscopic spectral-law reduction, not merely an equality of zero sets. The closed eigenangle process (dimension N) is weakly equivalent under the same uniform origin to the scattering unitary's eigenangles near 1 at physical effective scale aN, under actual microscopic relative QE of the effective aperture. This is a new short-memory boundary spectral formulation for the literal fixed native operator. It does NOT assert the scattering spectrum has sine statistics, nor substitute an ensemble of feedback matrices.

## 1. Exact Cayley congruence, all complex disk parameters

Use Q,A,B,C,D,G,S(z) of d8b47e8: A=UQ, B=UG, C=G=(I-Q²)^1/2, D=-Q, the actual stable open map, S=-Q+z G(I-zUQ)^-1 U G. Let

    T=I+Q,  P_eff=(I-Q)(I+Q)^-1>=0,
    L_eff=G T^-1=P_eff^1/2.

The notation L_eff is an operator, not a spectral window radius. By the matrix inverse lemma (or multiply both sides),

    (I-S(z))^-1 = T^-1 + L_eff z U (I-zU)^-1 L_eff.                       (1)

Indeed I-S=T-z G(I-zUQ)^-1 U G, and the inserted effective term uses Q+G T^-1 G=I. This calculation is valid for |z|<1; at |z|=1 it extends at every z for which zU has no eigenvalue1, equivalently det(I-S(z))!=0 by the exact feedback determinant. No inverse on a spectral pole is asserted. Multiplying (1) by 2 and subtracting I gives the exact Herglotz/Cayley congruence

    (I+S(z))(I-S(z))^-1
       = L_eff (I+zU)(I-zU)^-1 L_eff.                                    (2)

The identity is an operator congruence, not a similarity or approximate scalar equality. Both sides preserve positivity of the real part on the disk. On the unit circle off poles, both are skew-Hermitian because U and S(z) are unitary. There is NO need to assume G or L_eff invertible on the entire external space: channels with Q=1 give S=-I there, Cayley zero.

One exact crossing slope companion: at an eigenangle of U with zU x=x, set y=L_eff x. The feedback equations imply S(z)y=y and z(I-zA)^-1 B y=x. From Wigner-Smith delay (5) of d8b, y* T_S(z) y=||x||². Thus on a multiple coincident crossing the positive delay quadratic form on the external y-space is the inverse of the effective aperture compression, with true norm and no normalization assumption. Stability of A ensures y=0 cannot occur on a nonzero closed eigenvector (otherwise Qx=x and Ax=Ux eigenvalue on unit circle). This explains the effective scale, but we will prove the law by the stronger congruence, not by perturbing crossing derivatives.

## 2. Microscopic eigenvalue matching through the exact Cayley matrices

Let a=Tr P_eff/N>0, aN→∞. Under a common uniform angular origin Theta, define at z=e^{-iTheta}

    X(Theta)=(-i/N)(I+z U)(I-z U)^-1,
    Y(Theta)=(-i/(aN))(I+S(z))(I-S(z))^-1.

These are self-adjoint almost surely, and by (2)

    Y = (L_eff/sqrt(a)) X (L_eff/sqrt(a)).                                (3)

The old eigenvalues of X are t_i = cot((theta_i-Theta)/2)/N. The external eigenvalues of Y are s_j = cot(psi_j(Theta)/2)/(aN), where e^{i psi_j} are the actual S(e^-iTheta) eigenvalues. All differences use principal circular representatives where needed. Define Pi_R spectral projection of U onto |theta_i-Theta|<=R/N, with R=R_N growing slowly, and the genuine effective aperture micro compression

    C_R = Pi_R P_eff Pi_R / a.

Assume the following explicit native aperture estimate (ordinary HS):

    E_Theta ||C_R - Pi_R||HS² = o(1),
    R→∞, aR→∞, R/N→0.                                                     (4)

This is available whenever the maintained short-time relative QE holds for P_eff with eta_N/a→0 and T=O(log N): E compression squared <= C R eta_N² for RT/N→0, as in the actual native aperture theorem. Choose R with aR→∞ and R eta_N²→0. The maintained inverse-iterated-log broad aperture and inverse-log gain allow this. If changing Q or aperture class, its actual relative QE must be verified; positivity or closeness of traces alone is not enough. For the smooth actual Q=AW(q) with q=1-g, P_eff is the smooth aperture symbol g/(2-g) to the usual O(N^-1+o1) symbolic functional-calculus error (e.g. inverse T via convergent 1/2 geometric series and fixed-order product estimates), comparable to g/2<=d<=g. Applying the maintained broad relative QE to this admissible transformed symbol requires its actual symbol hypotheses; we do not infer (4) merely from P_eff comparable to the old aperture.

Split X=X_near+X_far with Pi_R. Deterministically ||X_far||op<=C/R. Since ||P_eff||<=1, its contribution to Y has op norm <=C/(aR)=o(1). Put W=L_eff Pi_R/sqrt(a), so W*W=C_R on the near subspace. By (4), with probability tending one, C_R is invertible there and ||C_R-I||op→0. Polar decomposition on this subspace gives W=J C_R^1/2 with J an isometry (if rank zero the assertion is vacuous). Hence

    Y_near=J C_R^1/2 X_near C_R^1/2 J^*.

On the event no closed eigenangle within epsilon/N of Theta, ||X_near||op<=C/epsilon. Its complement has probability <=C epsilon by exact common-origin intensity, for EVERY deterministic spectrum, no UI. For fixed epsilon>0 the op norm difference between Y_near and J X_near J^* is therefore o_P(1), by elementary positive square-root continuity near identity. Taking N→∞ and then epsilon↓0 gives o_P(1) unconditionally. Extend J to an arbitrary unitary identifying the two finite N-spaces (or include decoupled zero external channels); X_near is extended by zero on the far subspace. By min-max for selfadjoint matrices,

    min over consistent ordered eigenvalue lists max_i |s_i-t_i| ->0 in probability.   (5)

Indeed Y differs from J X_near J* by o_P(1), and X differs from X_near by C/R, so their sorted complete eigenvalue lists are within that error. This avoids controlling individual scattering derivative trajectories or requiring gap separation. No microscopic count second moment or spectral minimum gap assumption occurs.

## 3. Weak local point-process equivalence under the same origin

Define the actual closed process xi_N(Theta)=sum_i δ_{N principal(theta_i-Theta)} on R (with conventional factor 2pi if unfolding to unit density), and boundary scattering process sigma_N(Theta)=sum_j δ_{aN principal(psi_j(Theta))}. Use the same convention for 2pi on both. The latter is the spectrum near1 of the actual short-memory unitary S(e^-iTheta), not of a Haar or randomized feedback matrix. For every fixed continuous compactly supported test f on R,

    <f,xi_N(Theta)> - <f,sigma_N(Theta)> ->0 in probability.                 (6)

Proof: for eigenvalues of either Cayley list with |t|>=c>0, the corresponding signed principal small angle rescaled by its dimension scale equals 2/t+o(1) uniformly in |t|>=c, since N→∞ and aN→∞. Define g(t)=f(2/t) for t≠0 and g(0)=0. This is bounded uniformly continuous, vanishes on a neighborhood of zero (compact support of f); its limit at both signed infinities is f(0). For sufficiently large N the exact rescaled-angle tests can differ from g only by uniformly o(1) on |t|>=c and both vanish at |t|<c for c small enough depending support. By (5), values of g on matched lists differ uniformly o_P(1). To avoid multiplying by N, the number of entries relevant to either side is bounded, on the op-closeness good event, by # old |t_i|>=c/2. These are precisely a fixed O(1/N) old angle window and their count is tight by exact intensity (expectation O_f(1)), without count UI. Hence the sum difference is o_P(1); same argument handles exact-angle approximation. This proves (6). A finite collection and then a countable convergence-determining dense test family imply equivalence of the two sequences of local point-process laws in the weak/vague topology (and tightness of either gives tightness of the other). In particular full weak Sine₂ for the scattering process along a subsequence is equivalent to weak Sine₂ for the literal closed U along that subsequence. It says nothing about unbounded squared-count moment or canonical V without extra UI.

## 4. Scientific meaning and exact limitations

When the native open map is deep FUP-contracting, S(z) from (2) of d8b47e8 has a true short physical return memory to ell=log^{1+o(1)}N with arbitrarily small superpolynomial tail. The short-memory S(z) is exactly unitary on the circle, total Wigner-Smith delay averaged is N, and the congruence gives a weak microscopic spectral reduction to a boundary scattering problem at the physical effective scale aN, provided the genuine transformed aperture relative QE (4). This is a structural open-to-closed spectral renormalization of the frozen system, not a parametric randomization. It can coexist with arbitrary spectral symmetries; the actual phase correlation in the scattering matrix is still to be proved. Indeed for scalar Q=qI, 0<q<1, the open contraction has arbitrarily short stable memory but S(z)=(zU-qI)(I-q zU)^-1 is just a Möbius functional calculus of any U. Short memory alone cannot imply universality. The genuine physical aperture and signed return phases are essential.

No growing-q or repeated independent renormalization theorem is asserted; in particular aN smaller than N does not imply the external matrix dimension is literally aN (many weak effective channels may remain). One cannot import generic random-matrix or random quantum-graph theorems without their hypotheses. Actual fixed BGS J₂ and common-origin Sine₂ remain open. This new formulation is intended to expose the direct missing boundary scattering spectral estimate with only short open-time memory and an exact deterministic Cayley relation.
