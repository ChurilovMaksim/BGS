# Quantitative adjoint-Casimir obstruction for all growing native Lie covariance layers

**Status.** This is a sharp conditional dimension contradiction for the actual covariance family of `native_growing_independent_lie_covariance_layers_common_tangent.md` (bc4b321369751fa6b16afc9bcac209ae513540194cbda43d770d19c1d5c685f0). It identifies a concrete necessary near-zero eigenvalue scale of a mixed physical-adjoint/infinitesimal Casimir, using a matrix-space square-root density and not just the weaker coarea projection. A spectral gap on that Casimir with power exponent below 7/10, or a full-support covariance ellipticity bound with exponent below 2.7 in normalized matrix coordinates, would contradict the extensive frame. These are explicit remaining native estimates, NOT established facts about the actual fixed map. The exact all-loop group density at each fixed N is not a quantitative gap substitute.

## 1. The scalar-orthogonal Hellinger generator witness

Use the growing family Y_i, final seed Y_* and its actual Heisenberg-budget restarted covariance X_* of bc4b3213 §4. Let H be the complex Hilbert space of traceless matrices with tr_N Hilbert norm, dimension D=N²−1; its real Hermitian form is understood. Write H_B=[B,·] selfadjoint on H for Hermitian B, and U_g=Ad_g for an actual physical label representative. We test symmetric real matrix-Hilbert superoperators Q and their complexifications, with ordinary Frobenius norm denoted ||·||_F. Use any trace-one covariance Z that is pointwise dominated by N^o times Y_*, in particular any convex mixture over the entire growing family Y_i and the refreshed R_i of bc4b3213. These satisfy this domination with the same factor 2^(m_N+1)=N^o.

Define the nonnegative mixed Dirichlet form

    C_Z(Q)=E_(true nu) ||U_g Q U_g*−Q||_F²
              + E_(B covariance Z) ||[H_B,Q]||_F².                     (1)

The second expectation is quadratic in the physical Hermitian field, so it only depends on the specified covariance. Its kernel certainly includes I_H. No assertion that this is a physical uncontrolled transition channel is required.

The exact restart entropy gives at every base E_(mixed law) ||U_g sqrt(X_*) U_g*−sqrt(X_*)||_F² <=C alpha logN with alpha=N^(-1+gamma). Apply directly (rather than coarea) the same spectral chord estimate as a61d20f1 §4 to the auxiliary Gaussian exp(i a_* B_*) component, a_*=N^-3/20. Gaussian tail control uses Tr X_*=1 and uniform bounded matrix variance of B_*. It yields

    E_(B covariance Y_*) ||[H_B,sqrt(X_*)]||_F²
        <= C a_*^(-2) alpha log N+N^-10 <= N^(-7/10+gamma+o(1)).      (2)

Here the large-angle tail bound has no d or ambient dimension factor because sqrt(X_*) has Frobenius norm one; use ||[H_B,sqrt(X_*)]||²<=16||B||op². Actual ν-label part of (1) is <=C alpha logN. Positive covariance domination gives the same right side of (2) up to N^o for any Z just specified, uniformly over its weights and all growing layer choices.

On good bases, the actual Ward form T has dim K<=N^(1+tau) for any fixed tau<1, with K=1_[0,1](T), and Tr((I−K)X_*)<=N^-gamma/2 by the integrated Ward bound. Then

    Tr sqrt(X_*)/sqrt(D)
      <= sqrt(dim K/D) + sqrt(Tr((I−K)X_*)) = o(1).

Indeed write Tr sqrt(X_*)=Tr(K sqrt(X_*))+Tr((I−K)sqrt(X_*)); apply ordinary Frobenius Cauchy with each projection and note ||K sqrt(X_*)||_F²=Tr(K X_*), and analogously for its complement. This estimate needs no commutation of K and X_*. Hence the scalar-centered

    Q_0=sqrt(X_*)−(Tr sqrt(X_*)/D) I_H

is trace zero, real symmetric, and ||Q_0||_F²=1−o(1). Subtracting the scalar has no cost in (1). Thus on base mass 1−o(1), the mixed scalar-orthogonal Casimir has Rayleigh upper bound

    inf_(Q=Q*, real; Tr Q=0; ||Q||_F=1) C_Z(Q)
         <= N^(-7/10+gamma+o(1)).                                     (3)

This excludes an eventual uniform lower bound N^-c with any fixed c<7/10−gamma, under the extensive-frame hypothesis. The witness is a single common Q_0 for all the indicated Z and mixtures. It lies in the correct scalar-orthogonal real symmetric sector; there is no mistaken use of a one-copy physical matrix gap instead of this operator-space Casimir.

## 2. An explicit dimension-uniform full Lie Casimir lower bound without a representation census

Let A_1,...,A_D be any tr_N-orthonormal real traceless Hermitian basis. For every scalar-orthogonal matrix-Hilbert superoperator Q we prove

    sum_i ||[H_(A_i),Q]||_F² >= 2 D/π² ||Q||_F².                       (4)

This is enough at the desired dimension scale. The Haar-log argument is the same finite Casimir mechanism as TRACE1605, `native_all_degree_logarithmic_digit_lie_frame.md` §1 (there for collective tensor powers); we record it here for the adjoint endomorphism space rather than claiming that general inequality as new. To see it, draw Haar U on U(N), choose its principal Hermitian logarithm A (angles in (−π,π]), and center Abar=A−tr_N A I. This choice is conjugation covariant outside the Haar-null cut eigenvalue event, and ||Abar||²_(2,N)<=π². The conjugation action on complex traceless matrices is irreducible: a nonzero invariant complex subspace is invariant under commutators with all matrices by unitary differentiation and complexification, hence is a Lie ideal of sl_N, which is simple (as follows by elementary matrix-unit commutators). Thus by Schur the real normalized-Hermitian covariance of Abar is a scalar multiple of identity, of size E||Abar||²_(2,N)/D<=π²/D. The same irreducibility says the Haar average of (Ad_U)Q(Ad_U)* equals (Tr Q/D)I_H. For Tr Q=0,

    E_U ||(Ad_U)Q(Ad_U)*−Q||_F²=2||Q||_F².

On the other hand Ad_U=exp(i H_(Abar)); the exact Duhamel identity differentiating its conjugation on Q and integrating over unit time bounds the squared left integrand by ||[H_(Abar),Q]||_F². Average and use the exact isotropic covariance of Abar just proved to get

    2||Q||_F² <= (π²/D) sum_i ||[H_(A_i),Q]||_F².

This is (4), holding for arbitrary complex superoperators too. Haar is used only as a self-contained finite representation-theoretic **proof of the universal Casimir bound**; no Haar physical clock, frame or surrogate spectrum is used in the actual native test of §1.

If a real covariance Z satisfies Z>=lambda I_H as a matrix-space positive form, then quadratic positivity in its generator coefficients and (4) imply

    E_(B covariance Z)||[H_B,Q]||_F² >= (2D/π²)lambda ||Q||_F²

on scalar-orthogonal Q. Combine with (3) to obtain the following necessary actual basewise condition under the extensive frame:

    lambda_min(Z) <= N^(-27/10+gamma+o(1))                               (5)

for every growing-layer convex mixture Z described in §1. In particular any one of these covariances with full traceless-support ellipticity lambda_min>=N^(-2−delta) for fixed delta<7/10−gamma on a positive mass of bases would be impossible: the full-measure good-base set of (3) intersects it and contradicts (5). More generally the mixed gap condition stated after (3) does not require full support and could be proved for the true available test generator law directly. Condition (5) is a real mathematical spectral conditioning target: merely proving exact full support at each N cannot supply it.

The above makes the remaining necessary gap quantitative, with a much stronger exponent than coarea relative Grassmann extraction. It still does not establish a lower bound for that gap on the literal map: a proper compact Lie model can leave exact nonscalar superoperator commutants, and a near-Lie model can leave almost invariant ones. An actual rank expansion, uniformly conditioned native generator construction, or quantitative model rounding is essential. No unheated Sine2, signed Half or V_N limit follows from this conditional criterion alone.
