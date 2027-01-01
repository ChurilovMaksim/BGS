# Endogenous genuine curvature Hamiltonians can diffuse the same native tangent for polynomial depth

**Scope.** Conditional on an extensive actual common-horizontal Heisenberg frame as in `native_survivor_tangent_excludes_all_associative_plateaux.md` (fc04716234b98d30b2beda7d93435885e5f8fd16cdd7e238f4b06be823c2e9c7), we obtain a new spectral coarea inverse: the same mesoscopic tangent projection can be approximately invariant both under the original genuine polynomial holonomy labels and under the **infinitesimal adjoint generators of a diffuse Gaussian of genuine rotated rare curvature**. Its mean squared generator Grassmann leakage is polynomial, at relative scale approaching N^(-3/10). This is much longer than the logarithmic count of explicit bracket leaves, and uses no chosen compact group or bounded basis. The auxiliary Hamiltonian rotations are mathematically legitimate collective test matrices on the actual state: they are *not* asserted to be realizable physical long winding labels. No asymptotic unheated spectral law is inferred.

## 1. Genuine diffuse seed with exactly bounded matrix variance, no Casimir clipping

Use the actual base-x normalized state Psi_x of the extensive hypothetical rank-r horizontal frame, positive form T and threshold K=1_[0,1](T) as in f6c4f4db and fc047162. The normalized physical trace is tr_N. The calibrated rare rectangle D(x) has t=tr_N D²>=c N^epsilon, M=||D||op<=C N^(1e-8), and integrated squared additive Ward defect <=N^(-4/5+o(1)). The genuine all-base strong one-body design h has approximation q<=N^-10 on positive contractions. Define the same trace-one genuine covariance on real traceless Hermitians

    X0= E_h |h D h*><h D h*| /t.

Its operator norm is at most N^(-epsilon+o(1)) by the rare trace-norm bound in f6c4f4db. Its normalized matrix variance is

    S0=E_h h D² h*/t,    ||S0−I||op <= q M²/t = o(N^-9).                  (1)

Its actual Ward trace integral E0=integral Tr(T X0) dx is <=N^(-4/5+o(1)); rotation by a fixed actual common label costs the integrated state defect N^(-1+o(1)) times M²/t, smaller than the preceding bound, as in f6c4f4db/fc047162. To distinguish an auxiliary Gaussian from the actual physical gates, let B0 be the centered real matrix Gaussian with covariance X0 (use X0^(1/2) of a standard fixed-coordinate real Gaussian), so EB0²=S0 and E||J(B0)Psi_x||²=Tr(TX0). Its law depends only on the actual D and genuine label law h, not on the unknown horizontal frame at x. Formula (1) is exact up to the stated design error and needs no clipping.

Let a=N^(-1/10). On the actual physical space define the auxiliary rotations b=exp(i a B0). By the exact four-slot representation identity R_b=exp(i a J(B0)), with conjugate slots differentiated with their actual signs,

    ||(R_b−I)Psi_x||² <= a² ||J(B0)Psi_x||².

This follows from the real scalar bound |e^(iy)−1|<=|y| by spectral calculus, with no operator-norm loss. Thus the integrated mean squared collective defect of b is <=N^(-1+o(1)). The law is symmetric because B0 is centered Gaussian. Take a fixed positive mixture nu' of this law and the symmetric genuine label law nu of fc047162 (the original actual broad law, Lie-dispersion law and anchors all retain fixed positive weights). The **only** new gates are the auxiliary exponentials of the rigorously specified genuine seed. The mixed law at x has integrated mean collective squared error <=N^(-1+o(1)).

## 2. A native Ward-preserving mixed walk of N^(1−gamma) steps

On the complexified normalized matrix space use U_g=Ad_g and the lazy covariance diffusion

    L_x(X)=(X+E_(nu') U_g X U_g*)/2,       X_j=L_x^j(X0).

It preserves positivity, trace one and the initial covariance operator norm bound. It also preserves (1) for the matrix second moment of its Gaussian law, because the seed and every conjugate have the same uniform operator sandwich around I. Use independent letters drawn on a single frozen base for each test word w. The collective lazy mean M_x=(I+E_(nu') R_g)/2 is selfadjoint positive (symmetric law) with 0<=M_x<=I, even though the same physical Hilbert space is not the one on which L_x acts. Exact independence of the *auxiliary draws* gives E R_w=M_x^j. Thus

    E_w ||(R_w*−I)Psi_x||² =2 <Psi_x,(I−M_x^j)Psi_x>
                            <=2j <Psi_x,(I−M_x)Psi_x>.

After integration this is O(j N^(-1+o(1))). For an independent Gaussian A0 with covariance X0, the actual signed four-slot identity and (1) imply for every deterministic auxiliary state vector v

    E ||J(A0)v||² <=4 sum_slots E <v,(A0²)_slot v> <= C ||v||².

The same holds for v=(R_w*−I)Psi_x conditional on w. Pulling J(w A0 w*) through the collective representation, and then squaring the two-term triangle, gives

    integral Tr(T X_j) dx <= C [E0+j N^(-1+o(1))].                     (2)

This improves the naive long-product op-norm error and does not invoke independence of uncontrolled native physical histories. For any fixed 0<gamma<min(.01,epsilon/100), j<m=floor(N^(1−gamma)), (2) is <=N^(-gamma+o(1)). In particular the true large-K leakage is at most that by the defining spectral inequality of T. The integrated dimension bound integral dim K<=N^(1+o(1)) remains from f6c4f4db.

## 3. Spectral coarea with both the original group and the endogenous Lie generators

The finite entropy increment identity for the same lazy symmetric diffusion, proved in f6c4f4db and fc047162, yields some common index j<m satisfying

    integral h_x dx <= C log N/m <= N^(-1+gamma+o(1)),
    h_x=E_(nu') ||U_g sqrt(X_j) U_g*−sqrt(X_j)||_F².

The proof uses positive density matrices on the matrix Hilbert space and makes no demand that a test law be a physical uncontrolled word. On base mass 1−o(1), h_x<=N^(-1+3gamma), Tr(TX_j)<=N^(-gamma/2), and dim K<=N^(1+tau) for any prescribed fixed tau>0. Write P=1_(X_j>s) and d=rank P. In the base/coarea probability dx d ds, the same spectral rank, energy, and Grassmannian identities of f6c4f4db give, on joint mass 1−o(1),

    N^(epsilon/2)<=d<=2N^(1+tau),
    Tr(TP)/d <= N^(-gamma/4),
    E_(nu') ||U_g P U_g*−P||_F²/d <= N^(-1/2+3gamma).                  (3)

For clarity the first bound uses ||X_j||op and its total trace at the lower end; at a good dim K base, rank >2N^(1+tau) costs at least half the relative leakage into I−K. Relative Ward energy has mean Tr(TX_j) by layer cake. For Grassmann cost the coarea integral is <=2 sqrt(h_x) before Markov, so the threshold N^(-1/2+3gamma) loses at most O(N^(-3gamma/2)) on good bases. Therefore one can select such P measurably for most bases. This is the same full polynomial-time coarea Hellinger exponent as fc047162 even after adding the analytic Hamiltonian draws.

The nu part of (3) immediately gives true original gate leakage. To extract infinitesimal additional invariance, let H_B=[B,·] on the complexified normalized matrix Hilbert space. It is selfadjoint there, Ad_(exp(i a B))=exp(i a H_B), and ||H_B||op<=2||B||op. Diagonalizing H_B, with eigenvalues lambda_i, gives the two exact Frobenius formulas

    ||exp(i a H_B)P exp(−i a H_B)−P||_F²
        =sum_ij |e^(ia(lambda_i−lambda_j))−1|² |P_ij|²,
    ||[H_B,P]||_F²=sum_ij |lambda_i−lambda_j|² |P_ij|².                 (4)

Whenever ||B||op<=1/(4a), all the corresponding scalar phase differences have magnitude at most one, so the first expression is >=c a² times the second expression. On the other hand for every B and rank-d projection P, ||[H_B,P]||_F²/d<=4||H_B||op² <=16||B||op². By the elementary Gaussian Hermitian moment proof in aa64f4a9 (now use S0<=2I and probability tail via Markov), for every fixed D>0,

    E[||B0||op² 1_(||B0||op>1/(4a))]<=N^(-D)

for sufficiently large N: choose a sufficiently large fixed even moment, using E||B0||op^(2p)<=N C^p(2p−1)!!, and a=N^(-1/10). This is uniform in the base and P. Integrate (4) first using the Gaussian component of (3), then use the tail estimate. Hence at every selected base,

    E_B0 ||[H_B0,P]||_F²/d <= C N^(-3/10+3gamma).                      (5)

Equivalently the Hermitian real Lie insertion i[B0,C] acting on a tr_N-unit isotropic test C in the range P leaks into the complementary operator space in mean squared normalized physical norm at most half the right side (for a selfadjoint H_B, ||[H_B,P]||_F²=2||(I−P)H_B P||_F²). This interpretation uses the generator on the complexification and its real Hermitian tangent convention; both Frobenius norms are identical. The initial Gaussian covariance can alternatively be written E_h |hDh*><hDh*|/t, so the same exact quadratic leakage bound holds for the **actual normalized rotated rectangle generator law**, not merely the Gaussian surrogate used to implement finite auxiliary rotations: both have identical second moments. This is the covariance reason to use the Gaussian, and the final bound is a true linear generator test of the actual rare curvature.

## 4. Boundary toward a compact Lie model

Thus the extensive actual frame would furnish a genuine small, curvature-carrying, simultaneously adjoint-stable and infinitesimally generator-stable tangent at polynomial precision. The word length m can approach N^(1−gamma), in contrast to a direct iterated bracket norm estimate that permits only logarithmic counts of leaves; the Ward budget here follows the lazy collective *unitary* diffusion and the exact isotropic physical variance. The same mechanism would add any finite family of independently specified genuine or rigorously tested auxiliary Hermitian fields of uniformly bounded matrix variance and appropriately power-scaled integrated Ward energy; this follows by mixing their symmetric exponential laws once, but no such fields are needed for (5).

We have **not** shown that P contains the initial X0 covariance, that it is itself a Lie algebra, that its underlying exact generated compact group has dimension <=2N^(1+tau), or that (5) controls the distance to the true connected normalizer with the tiny errors needed by native Bott. The subspace need not admit rounding simply from (3),(5). In particular the newly permitted polynomial-depth rotations are not a physical replacement for the literal fixed map. The remaining target is a true rank expansion or quantitative Lie-algebra rounding that uses these simultaneous actual infinitesimal and physical tests.
