# Geometric restart repairs eigenprojection seed containment at the actual Heisenberg coarea scale

**Scope.** Under the same extensive genuine horizontal frame hypothesis as `native_endogenous_gaussian_hamiltonian_polynomial_depth_tangent_diffusion.md` (6f2e45f73231a2f4eebdba8ac2a0998829e0267b2e1c41fe321a2d6ca2d23293), replace the fixed-depth covariance by its geometrically restarted mixture. A Ky Fan inequality now guarantees that a selected approximately invariant tangent projection contains almost all of the original genuine rotated-curvature covariance, as well as almost all of the restarted covariance. No covariance eigengap or projection onto a hypothesized Lie algebra is needed. A second weighted divided-difference argument yields approximate bracket closure when one input is the genuine seed and the other is the restarted covariance. This is a new actual seed-and-generator normalizer inverse, not full BGS or dimension-uniform Lie rounding.

## 1. Restarted true-test diffusion and exact entropy budget

Use the source's same trace-one genuine covariance X0 of A_h=hDh*/sqrt(t), flat matrix variance S0=I+o(N^-9), actual Ward trace integral E0<=N^(-4/5+o(1)), and original true/analytic symmetric lazy law L_x of §2. In particular its Gaussian auxiliary rotation exp(i a B0) has scale a=N^-1/10 and genuine integrated collective squared defect N^(-1+o(1)). Let 0<gamma<min(.01,epsilon_*/100) be fixed, where epsilon_* is the actual rare Wilson variance exponent. Set alpha=N^(-1+gamma). Define at each base the positive trace-one matrix

    X = alpha sum_(j>=0) (1−alpha)^j L_x^j(X0).                           (1)

This is norm convergent at every finite N, satisfies X=alpha X0+(1−alpha)L_x X, preserves the operator bound ||X||op<=N^(-epsilon_*+o(1)) and flat matrix variance I+o(N^-9). Its average auxiliary depth is (1−alpha)/alpha<N^(1−gamma). The Ward estimate of 6f2e45f7 §2 applies at **every** finite depth j, without a cap besides nonnegative sums (the inequality I−M^j<=j(I−M) holds for all j). Tonelli and the geometric mean thus give

    integral Tr(T X) dx <= C [E0+ N^(-1+o(1))/alpha] <= N^(-gamma+o(1)). (2)

This retains all actual input spectral and Ward estimates, with no finite-length truncation of (1). The test orbit at each base is independent of the unknown horizontal frame; only the hypothesis controls its defects.

By entropy concavity applied to the restart equation, and 0<=S(X0),S(X)<=2log N,

    S(L_x X)−S(X) <= alpha/(1−alpha) (S(X)−S(X0)) <= C alpha log N.

The lazy entropy-Hellinger estimate of f6c4f4db therefore gives the genuinely basewise bound

    h_x=E_(nu') ||U_g sqrt(X) U_g*−sqrt(X)||_F² <= C alpha log N.         (3)

No common-index entropy pigeonholing is now needed.

## 2. Ky Fan dominance of the seed in *every* top spectral projection

Let P_s=1_(X>s) and d_s=rank P_s. For any unitary U on the matrix Hilbert space, Ky Fan's finite trace maximum property gives Tr(P_s U X U*)<=Tr(P_s X), including cuts at repeated eigenvalues. The proof is elementary: in the eigenbasis of X the diagonal entries of an arbitrary rank-d_s projection lie in [0,1] and sum to d_s, so their scalar weighted sum against descending eigenvalues is at most the top d_s sum. Thus Tr(P_s L_x X)<=Tr(P_s X), and the restart equation yields

    Tr(P_s X0) = alpha^(-1)[Tr(P_s X)−(1−alpha)Tr(P_s L_x X)]
               >= Tr(P_s X).                                         (4)

This is stronger than mere positive order X>=alpha X0 and has no alpha^-1 loss. It holds for every spectral top projector, irrespective of how degenerate or slowly decreasing the eigenvalues are.

There is a positive coarea mass of cutoffs that capture almost all X *even after raising their threshold by a fixed factor*. Let its positive eigenvalues be lambda_1>=...>=lambda_r>0. For any 0<beta<1 choose k minimal with sum_(j<=k)lambda_j>=1−beta. For s<lambda_k/4, P_(4s) contains the first k eigenvalues, so Tr(P_(4s) X)>=1−beta. In the exact coarea probability d_s ds, the mass of 0<=s<lambda_k/4 is

    sum_j min(lambda_j,lambda_k/4) >= (1/4) sum_(j>=k)lambda_j >= beta/4.

The last inequality follows from the minimality of k, also if k=1. Endpoint equality has zero ds measure. Hence by (4) the same cutoffs have Tr(P_(4s) X0)>=1−beta, too. The factor four is useful for the next divided-difference step.

## 3. Simultaneous capture, Ward and genuine infinitesimal-normalizer estimates

For any fixed tau>0, restrict to bases of mass 1−o(1) where Tr(TX)<=N^(-gamma/2) and dim K<=N^(1+tau), using (2) and the true f6c4f4db dimension bound. Under coarea probability d_s ds, small rank d_s<N^(epsilon_*/2) has mass <=N^(-epsilon_*/2+o(1)); large rank d_s>2N^(1+tau) has mass <=2Tr((I−K)X)<=2N^(-gamma/2). Relative Ward energy >N^(-gamma/4) has mass <=N^(-gamma/4) by Markov. The mean relative Grassmann squared defect under nu' is <=2sqrt(h_x) by the exact weighted spectral-coarea estimate in f6c4f4db, hence the defect threshold N^(-1/2+3gamma) has bad mass <=N^(-5gamma/2+o(1)) by (3). Set beta=N^(-gamma/8). All these bad masses sum to o(beta), uniformly on the good base sets, and can be discarded within the cutoff set of mass >=beta/4 furnished above. Choose s measurably from the finite spectral intervals of both X and its 4-threshold family, keeping the desired inequalities. For every selected P=P_s, d=rank P,

    N^(epsilon_*/2)<=d<=2N^(1+tau),   Tr(TP)/d<=N^(-gamma/4),
    E_(nu) ||Ad_g P Ad_g*−P||_F²/d <= C N^(-1/2+3gamma),
    E_h ||[H_(A_h),P]||_F²/d <= C N^(-3/10+3gamma),                   (5)
    Tr(P_(4s) X)>=1−N^(-gamma/8),   Tr(P_(4s) X0)>=1−N^(-gamma/8).     (6)

The generator bound follows exactly as §3 of 6f2e45f7, retaining the Gaussian scale a and cutoff tail with polynomial margin; the final expression is quadratic in the seed generator so it is identical for real Gaussian B0 of covariance X0 and genuine normalized rotated A_h. The original true holonomy law nu and no part of its prescribed fixed labels was altered; only the analytical test law includes the auxiliary Gaussian exponentials. Since P_(4s)<=P, (6) in particular says that the infinitesimal-invariant P contains almost all trace mass of both **actual generator covariance** X0 and rotated restart covariance X. This fixes the genuine noncontainment boundary of the preceding fixed-depth result.

## 4. Weighted seed bracket closure with the same P, not only isotropic tests

Let H_b=[b,·] on the complexified normalized matrix Hilbert space. Apply the exact spectral chord conversion of 6f2e45f7 directly to sqrt(X) instead of P. The same proof in the eigenbasis of H_b gives on ||b||op<=1/(4a),

    ||[H_b,sqrt(X)]||_F² <= C a^(-2) ||Ad_(exp(i a b)) sqrt(X) Ad_(exp(i a b))*−sqrt(X)||_F².

On the complement, the simple operator norm bound ||[H_b,sqrt(X)]||_F²<=16||b||op², since Tr X=1, and the same Gaussian moment tail control apply. Consequently (3) yields the full weighted Hellinger generator estimate

    E_h ||[H_(A_h),sqrt(X)]||_F² <= C a^(-2) alpha log N + N^-10
                               <= N^(-4/5+gamma+o(1)).              (7)

Again Gaussian and genuine normalized A_h give identical quadratic second moments; no higher-moment matching is required for this transfer.

Take independent A_h and any centered random Hermitian C with covariance X, for instance the Gaussian G(X) or the real normalized rotated D from the auxiliary geometric restart orbit. Decompose C=C_hi+C_lo by the matrix-Hilbert projection P_(4s); (6) gives E||C_lo||²_(2,N)<=beta. Since E A_h²=S0<=2I and independence is explicit, E||[A_h,C_lo]||²_(2,N)<=8 E||C_lo||²_(2,N). For high inputs and output outside P_s, the X-eigenbasis expression compares each incoming eigenvalue lambda_j>4s to each outgoing lambda_i<=s. Then (sqrt(lambda_j)−sqrt(lambda_i))²>=lambda_j/4. Thus for every b, exactly

    ||(I−P_s) H_b P_(4s) sqrt(X)||_F² <= 4 ||[H_b,sqrt(X)]||_F².

The left side is the squared mean leakage of [b,C_hi] for covariance X. Taking b=A_h and using (7), the two pieces and the norm triangle yield

    E_(h,C) ||(I−P) i[A_h,C]||²_(2,N) <= C [N^(-gamma/8)+N^(-4/5+gamma+o(1))].  (8)

This is approximate bracket closure of the **actual seed versus its own entire restarted diffuse covariance**, in true physical normalized HS. It is not inferred just from the isotropic P test of (5), which could lose a factor d||X||op. All constants are free of that factor. Note the distinct scope of (8): the original seed and restarted covariance draw must be independent. No estimate for an arbitrary bracket of two restarted covariances or for the same correlated seed and orbit follows from this weighted comparison alone. Nor is an exact Lie rounding or a dimension contradiction obtained. Nevertheless the actual tangent now both contains and is almost normalized by its genuine rare curvature generators, with a second jointly weighted closure property, at the same near-Heisenberg coarea scale. This is the new inverse information that a future dimension-uniform rounding or rank-growth argument can exploit.
