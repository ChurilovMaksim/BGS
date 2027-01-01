# Native same-observable dispersion forces independent Gaussian bracket noncollapse, with diffuse covariance and relative closure

**Status.** This repairs the correlated Gaussian-mean obstruction that remained in `native_horizontal_casimir_gaussian_repeated_lie_words_and_noncollapse.md` and the weighted multi-scale closure. It uses a Jacobi/trace argument to convert the actual native cut-independent same-observable Lie dispersion into subpower-positive *independent* bracket energy for a nearly invariant diffuse covariance of bounded matrix variance. On the exact restart tangent, a symmetric-word bilinear identity transfers that lower energy to a seed-versus-long-prefix independent bracket; its absolute polynomial leakage thus becomes genuine *relative* closure, and its normalized covariance remains diffuse. This is not a rank lower bound beyond N or a dimension-uniform Lie normalizer rounding.

## 1. Independent-bracket lower bound from actual Lie dispersion, removing the quadratic Gaussian mean

Work at a fixed actual winding base, with normalized physical trace and real traceless Hermitian matrix Hilbert space. Let Y be any trace-one covariance with matrix second moment S_Y<=C I for a fixed C (equivalently, E B²<=CI for a centered real Gaussian B with covariance Y). Let g have the **actual** uniform native Lie-dispersion label law of `full_lie_dispersion.md` (76a0c93f...), so its representatives at this base obey

    E_g ||i[A,gAg*]||²_(2,N) >= kappa_N ||A||_(2,N)^4

for every traceless Hermitian A, with kappa_N<=1 and kappa_N=N^(-o(1)) in the lower-bound sense. Denote by

    h=E_g ||Ad_g sqrt(Y) Ad_g*−sqrt(Y)||_F²

its actual matrix-space Hellinger noninvariance. We prove

    eps=E_(independent B,C~G(Y)) ||i[B,C]||²_(2,N)
       >= c kappa_N²/log(2N) − C' h.                                 (1)

Constants may depend on the fixed matrix variance bound but not N, rank, base or covariance spectrum.

For fixed g set B_g=gBg*. Let eps_g=E_(independent C,B)||[C,B_g]||²_(2,N). Couple a Gaussian of covariance Ad_g Y Ad_g* and one of covariance Y by applying their positive square roots to the same real standard Gaussian coordinate vector. Their expected squared Hilbert distance is exactly h_g=||Ad_g sqrt(Y) Ad_g*−sqrt(Y)||_F². Draw C independently of this coupling; the bounded matrix variance gives E||[C,Delta]||²_(2,N)<=4||S_Y||op E||Delta||²_(2,N), by the two-term triangle of products and cyclic trace. Thus eps_g<=2eps+C h_g and E_g eps_g<=2eps+C h.

Now D_g(B)=i[B,B_g] uses the **same Gaussian** twice; let M_g=E_B D_g(B). In general, the mean can be large despite a small two-copy covariance. Write B=sum_i z_i B_i with deterministic Hermitian coefficients and independent standard real z_i. Then D_g=sum_ij z_i z_j Q_ij for Q_ij=i[B_i,gB_jg*]; mean subtracts sum_i Q_ii. Exact fourth moments give

    E||D_g−M_g||²_(2,N)
      =sum_ij ||Q_ij||²_(2,N)+sum_ij <Q_ij,Q_ji>_(2,N)
      <=2 sum_ij ||Q_ij||²_(2,N)=2 eps_g.                               (2)

To bound the crucial mean, use Jacobi. For independent C~G(Y),

    ||[C,D_g]||_(2,N) <= 2||B||op [||[C,B]||_(2,N)+||[C,B_g]||_(2,N)].

For fixed C and g, either bracket in square brackets is linear Gaussian in B. Its fourth norm moment is bounded by three times the square of its second moment, by diagonalizing the real Gaussian covariance in the real Hilbert space of complex outputs. The independent matrix-Gaussian op moment proof in aa64f4a9 gives E||B||op^4 <= C log²(2N). Conditional probability Cauchy on B thus bounds the mean square of the displayed Jacobi estimate by C log(2N) times the conditional sum of bracket squared norms. Averaging C and applying Jensen to the mean over B yields

    E_C ||[C,M_g]||²_(2,N) <= C log(2N) (eps+eps_g).                    (3)

This controls the mean even if the random same-Gaussian commutator is almost deterministic. Trace cyclicity now gives the decisive additional identity and bound

    ||M_g||²_(2,N)
       = E_B <M_g, i[B,B_g]>_(2,N)
       <= (E_B ||[M_g,B]||²_(2,N))^(1/2) (E_B||B_g||²_(2,N))^(1/2)
       <= C sqrt(log(2N)(eps+eps_g)).                                  (4)

The second factor is one because Y has trace one. The first is (3), since C and B have identical marginal law. No assertion that M_g lies in a fixed Lie algebra, or has small operator norm, is needed. Equations (2),(4) and Jensen over the genuine g-law prove

    E_(g,B)||D_g||²_(2,N) <= C [eps+h+sqrt(log(2N)(eps+h))].

Actual uniform Lie dispersion applied conditionally to every realized B and Jensen on its unit mean squared norm gives the lower bound kappa_N for the left side. If eps+h>=1 then (1) is immediate; otherwise the square-root term dominates and solving gives (1). In particular when h is polynomially small under the true dispersion law, eps>=N^(-o(1)) in the same lower-bound sense. This conclusion is for independent Gaussian leaves, irrespective of how much of the original same-leaf response came from its mean. A Gaussian merely chooses a bilinear test covariance; the independent bracket squared norm and bracket second moment depend only on the two covariance matrices, hence transfer to any independent real Hermitian laws with those same second moments.

## 2. Symmetric-word bracket-energy transfer to separated scales, with no possible equal-scale loss

Use all definitions of the actual restart and multiscale sources a61d20f1 and d46860f6. Let X_j=L^j X0, Y_J=(1/J)sum_(j<J)X_j and J=floor(N^1/2). Its genuine native-label Hellinger defect is <=C logN/J (indeed for the full mixed symmetric law) by §4 of d46860f6. Matrix variance is I+o(N^-9). Its Hellinger defect under the explicit dispersion sublaw is thus polynomially small (that sublaw has fixed mass in the mixed law). Apply (1) uniformly at every base to Y_J to obtain

    E_(independent B,C with covariance Y_J)||i[B,C]||²_(2,N)
        >= c kappa_N²/log(2N) = N^(-o(1)).                            (5)

Define F(X,Y) on positive covariance matrices to be this independent bracket energy with the two potentially different covariances (not necessarily trace one). It is separately linear in X,Y by expansion in any real tr_N-orthonormal Hermitian basis and symmetric by antisymmetry of the bracket. It is exactly invariant under simultaneous physical adjoint conjugation, since i[gBg*,gCg*]=g i[B,C]g*. For any unitary U=Ad_g this gives F(U X U*,Y)=F(X,U*Y U). The actual frozen-base mixed lazy law is symmetric, so

    F(LX,Y)=F(X,LY),   F(X_j,X_k)=F(X0,X_(j+k)).

This is an exact bilinear covariance identity, not an independence statement about uncontrolled physical trajectories. Write f_m=F(X0,X_m)>=0. Then

    F(Y_J,Y_J) = J^-2 sum_(0<=j,k<J) f_(j+k)
               <= J^-1 sum_(0<=m<2J) f_m = 2 F(X0,Y_(2J)).            (6)

This transfers the independent same-prefix lower mass to an independent seed and a **longer** prefix that has the polynomial separated-scale leakage proved in d46860f6 §2. In detail the actual seed is A_h=hDh*/sqrt(t), covariance X0=Y_1; C is sampled from the independent geometric prefix law Y_(2J) (uniform j<2J, independent j-step auxiliary test word and true h seat). For rank-d selected P=P_s, (5) of d46860f6 with L=1 and long length 2J gives

    E ||(I−P) i[A_h,C]||²_(2,N) <= C [N^(-gamma/8)+N^(-3/10) log N],
    E ||i[A_h,C]||²_(2,N) >= c kappa_N²/log(2N).

The harmless N^-10/(alpha 2J) term was absorbed. Thus for this genuine independent bracket layer there is **relative** leakage N^(-gamma/8+o(1)) into the actual small tangent P. This uses a power separation of depths, not the absolute logscale self-bracket bound; no claim that the latter's logarithmic error is small relative to kappa_N was needed.

## 3. Diffuse positive bracket covariance and inherited flat refreshed law

For general independent real Hermitian fields B,C, write their second-moment covariances X,Y and physical matrix second moments S_X,S_Y. Let Omega=E|i[B,C]><i[B,C]| on matrix Hilbert space. For any deterministic unit Hermitian Z_0,

    <Z_0,Omega Z_0> = E_B E_C |<i[Z_0,B],C>|²
                    <= ||Y||op E_B ||[Z_0,B]||²_(2,N)
                    <= 4 ||Y||op ||S_X||op.

Trace cyclicity gives the first equality up to a harmless sign inside the modulus; no centered-assumption needed. Interchanging X,Y yields the corresponding minimum bound. On the actual independent seed-prefix layer both initial covariance norms <=N^-epsilon_*+o and matrix variances <=2I, hence ||Omega||op<=N^-epsilon_*+o. By (5),(6) its trace W is >=N^-o and <=C, and so its trace-one normalization has effective rank at least N^(epsilon_*-o(1)) and trace almost entirely in P. Its matrix second moment is bounded by C/W: use (i[BC-CB])*(i[BC-CB])<=2(BC)*BC+2(CB)*CB and independent product conditional expectations, with S_X,S_Y<=2I. Thus a normalized diffuse actual bracket law has subpower matrix variance, not operator-norm-bounded realizations.

If desired, it can be flattened into a further genuine diffuse seed by independently conjugating the normalized bracket by the actual strong broad design h'. The positive second moment then lies within C q/W of I in op norm (q<=N^-10). Its operator covariance norm does not increase under the convex average of actual adjoint conjugates. For integrated Ward error first compute that of the independent Gaussian representation of X0,Y_(2J); by (8),(9) of aa64f4a9 or the elementary one-bracket inequality and independence, it is at most C logN times the sum of input integrated Ward energies, and (2) of 6f2e45f7 bounds the prefix input by N^-1/2+o. The physical independent rotated seed laws have the exact same bracket second moment, so the same squared Ward estimate transfers. Divide by the uniform subpower lower W. Rotate under h' using the actual collective state discrepancy as in 6f2e45f7 with independent normalized bracket covariance and subpower matrix variance; integrated extra Ward cost is N^-1+o. The flattened seed therefore still has diffuse covariance and genuine Ward trace integral <=N^-1/2+o. This last refreshing operation is a specified analytical curvature-field test, not an imposed random physical kick.

The result removes a genuine abstract inference gap: actual same-observable Lie dispersion plus polynomial adjoint near-invariance gives nonzero independent brackets, even in the presence of a coherent Gaussian mean. Together with the exact symmetric-word identity it yields an actual relative weighted bracket closure whose covariance effective rank remains polynomial. The open problem is to amplify that rank above N, or establish uniform structural rounding of these common containing spaces; the argument does not assert such amplification just from nonzero trace energy.
