# Log-scale mixing gives a single diffuse genuine curvature covariance with self-bracket closure in the actual small tangent

**Status.** Conditional on the extensive genuine horizontal frame and the exact restart result `native_restarted_tangent_captures_curvature_and_weighted_bracket.md` (a61d20f11c27432edc17227f149a6f00916d0b3001de0f4997452e8a10ae4f62), we construct one trace-one diffuse covariance Z of genuine normalized curvature matrices under the already specified analytical test rotations, with physical matrix variance I+o(N^-9), genuine native adjoint Hellinger invariance of power accuracy, and the following self-bracket property at the same actual small projection P:

    Tr((I−P)Z)=o(1),
    E_(independent B,C with covariance Z) ||(I−P) i[B,C]||²_(2,N)
       = O(N^(-gamma/8)+log log N/log N)=o(1).                         (1)

Unlike the prior seed-versus-restarted covariance result, both inputs now have one identical covariance Z. The theorem remains an absolute weighted closure in a common actual low-rank tangent, not an exact Lie-algebra rounding or relative bracket rank lower bound. No claim is made that the analytical Gaussian rotations are the literal uncontrolled native quantum map.

## 1. Every geometric prefix inherits top-projector seed capture

Keep the same a=N^-1/10, alpha=N^(-1+gamma), X_j=L^j X0, X=alpha sum_(j>=0)(1−alpha)^j X_j and chosen P=P_s, with P_4s its stronger threshold, beta=N^-gamma/8. At the selected bases of the restart theorem, both P_s and P_4s capture at least 1−beta of X and X0. For every integer J>=1 the exact splitting of the absolutely convergent restart sum is

    X = alpha sum_(0<=j<J)(1−alpha)^j X_j + (1−alpha)^J L^J X.

Since each L^J X is an average of unitary conjugations of X, Ky Fan gives Tr(P' L^J X)<=Tr(P'X) for either P'=P_s or P_4s. The preceding identity therefore implies

    sum_(j<J) (1−alpha)^j Tr((I−P') X_j)
       <= Tr((I−P')X) sum_(j<J)(1−alpha)^j <= beta sum_(j<J)(1−alpha)^j.

In particular the prefix mean Y_J=J^(-1)sum_(j<J)X_j satisfies for J<=alpha^-1

    Tr((I−P_4s)Y_J) <= C beta,      0<=Y_J <= C X/(alpha J).            (2)

The second statement is positive order from the original restart series and the bound (1−alpha)^(J−1)>=c. Each Y_J retains flat physical matrix variance S_J<=2I and scalar trace one, ||Y_J||op<=N^-epsilon_*+o. Its law can be realized by independent uniform j<J, a lazy mixed test word w of j steps, and the genuine h seed A_h, giving matrix Ad_w A_h. Centered Gaussian laws of these covariances also exist and preserve all quadratic comparisons. The rotated seed law itself is a genuine normalized curvature field under test words, not Gaussian as a necessity. The bound (2) is exact finite reasoning, with no eigengap and no dimension factor.

## 2. Weighted generator action of a shorter prefix on the full restarted square root

For a normalized Hermitian seed covariance X0, H_b=[b,·] is selfadjoint on complex normalized matrix space. Since E_(A_h) A_h²=S0<=2I, the two-norm estimate on ordinary matrices gives E_(A_h) H_(A_h)^2 <=8 I on that matrix space. Consequently for every deterministic matrix-Hilbert superoperator Q,

    E_h ||[H_(A_h),Q]||_F² <= C ||Q||_F².                              (3)

Indeed sum the two Frobenius squares of H Q and Q H using E H²<=8I. The estimate holds for any Q including a difference of two conjugate square-root densities; no rank factor is present.

The lazy mixed conjugation operator L is a positive selfadjoint contraction on ordinary superoperator Frobenius space, by the symmetric word law and lazy identity. Thus for an independent j-step word w and V=sqrt X,

    E_w ||U_w* V U_w−V||_F²=2<V,(I−L^j)V>_F
       <=2j<V,(I−L)V>_F <= C j h_x.

By covariance of the Lie action, [H_(Ad_w A_h),V] is a unitary conjugate of [H_(A_h),U_w* V U_w]. Use (3) and independence of h and w to split the latter difference relative to [H_(A_h),V]. The weighted generator estimate (7) of the restart result and h_x<=C alpha logN then imply, after uniform j<L averaging,

    E_(b with covariance Y_L) ||[H_b,sqrt X]||_F²
       <= C (a^(-2)+L) alpha log N + N^-10.                           (4)

The displayed expectation is quadratic in b, so any real Hermitian law of covariance Y_L has the same value. This includes the actual rotated seed law or its Gaussian representation. It also provides explicit polynomial-depth infinitesimal-normalization tests that depend only on the already actual seed and auxiliary words.

For an independent C with covariance Y_J, split C into P_4s and its complement. The low part has mean squared norm <=C beta by (2), and independence with b and its matrix variance <=2I bounds the squared commutator with that part by C beta. For the high part use positive order Y_J<=C X/(alpha J) from (2) and the eigenvalue ratio lambda_high>4s vs lambda_low<=s, exactly as §4 of the restart source. This yields

    E_(b~Y_L,C~Y_J) ||(I−P) i[b,C]||²_(2,N)
       <= C [beta + ((a^(-2)+L) log N)/J + N^-10/(alpha J)].           (5)

It holds for L,J<=alpha^-1. For all L,J there is also a uniform absolute upper bound C by the independent flat matrix variances and total covariance traces one. Both (2) and (5) are uniform at the selected bases. If L>J, exchange b and C (the absolute bracket leakage does not depend on sign) to always use the larger scale in the denominator of (5). This ordering is the key to recovering self-bracket closure after mixing.

## 3. One common covariance, random log scale only as an algebraic test choice

For sufficiently large N choose u uniform on [(log N)/3,2(log N)/3], J=floor(exp u), and define

    Z=E_u Y_J.

This is a finite mixture since J takes finitely many integer values; its law is fixed independently of the horizontal frame and the selected tangent. J<=N^(2/3)<alpha^-1 since gamma<.01. By (2), Z has flat physical matrix variance, trace one, operator norm at most N^-epsilon_*+o, and Tr((I−P_4s)Z)<=C beta. Its actual Ward trace integral is <=C(E0+N^(2/3) N^-1+o)=N^-1/3+o by the original lazy physical estimate.

For two independent uniform log scales u,v, their absolute difference D has probability density bounded by 6/log N on its range [0,(log N)/3]. The ratio of smaller to larger integer J is <=2e^-D for N large, and a^-2/J<=C N^-2/15. For the cross leakage (5), average the minimum of the uniform constant bound and C log N times this ratio. Splitting D at e.g. 2log log N gives

    E min(1,C log N e^-D) <= C log log N/log N

by the density bound on the near-scale strip and the small far-scale factor. The term N^-10/(alpha J) is negligible. Thus the independent pair drawn with this **same mixture covariance** Z has the squared leakage bound (1), with no separate conditioning or unexplained loss in the ratio of scales. Indeed the expected squared norm of any bilinear bracket is separately quadratic in each independent input, so it depends only on the two covariances, not on whether the scale-mixture law, Gaussian G(Z), or another independent real Hermitian realization with covariance Z is chosen. Equation (1) therefore also holds for two independent Gaussians G(Z), even though their individual draws are not log-scale labeled.

## 4. Polynomial true-label Hellinger stability of Z

For completeness, near-invariance of this single covariance under the original genuine holonomies follows without a spectral-gap assumption. At each base the finite entropy increment for X_j gives sum_(j<J) h(X_j)<=C log N, where h(Y)=E_(nu')||U_g sqrt(Y)U_g*−sqrt(Y)||_F². For finite mixtures of positive trace-one matrices Y_i with weights w_i, take the block-row matrix M=[sqrt(w_i) sqrt(Y_i)]_i, so MM*=sum_i w_i Y_i. Repeat for M' made of sqrt(w_i) U_g sqrt(Y_i) U_g*. The elementary rectangular square-root estimate gives

    h(sum_i w_i Y_i) <=2 sum_i w_i h(Y_i).

Its proof is the same absolute-value dilation used earlier, and avoids a new matrix-affinity theorem. Apply first to Y_J, then to the finite mixture Z. It follows at every base that

    h(Y_J)<=C log N/J,     h(Z)<=C N^-1/3 log N.                        (6)

In particular the actual holonomy sublaw inherits this bound. This establishes that Z is a single diffuse, nearly native-adjoint-invariant covariance with self-bracket closure in the common genuine small tangent, weighted rather than assumed Lie structure. The rate in (1) is only logarithmic because close log scales are rare rather than excluded; no polynomial absolute closure bound for an arbitrary equal-scale pair is inferred. We have not shown that the bracket covariance significantly increases effective rank, that brackets stay in range(Z) rather than the containing P, or that an exact compact model is obtained at native Bott precision. Those are the remaining substantive requirements.
