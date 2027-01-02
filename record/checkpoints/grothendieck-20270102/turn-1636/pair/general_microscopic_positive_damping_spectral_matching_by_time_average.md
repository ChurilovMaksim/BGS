# Microscopic damping is spectrally scalar under a quantum time-average condition

**General theorem.** This is a weak local spectral-law stability statement with no semiclassical assumption, no local count UI, and no spectral separation premise. The native application below concerns the physical near-common q contour; it does not prove a signed trace form-factor comparison or the remaining Sine₂ premise.

Let U_N be unitary on dimension N, B_N Hermitian with $\|B_N\|\le M_N$ (positivity not needed), $b_N=N^{-1}\operatorname{Tr}B_N$, and
$$B_{N,L}=\frac1L\sum_{t=0}^{L-1}U_N^t B_N U_N^{-t}.$$
Suppose integers L=L_N satisfy
$$L^2M_N^2/N\longrightarrow0,\qquad N^{-1}\|B_{N,L}-b_N I\|_{\rm HS}^2\longrightarrow0.\tag{1}$$
Let
$$T_N=e^{-B_N/N}U_N+R_N,\qquad \|R_N\|=o(N^{-1}).$$
If $\lambda_j(T_N)$ are counted with algebraic multiplicity and $e^{i\theta_j}$ are U_N's eigenvalues, then there exists a permutation σ such that
$$\sum_j |\lambda_j(T_N)-e^{-b_N/N}e^{i\theta_{\sigma(j)}}|^2=o(N^{-1}).\tag{2}$$
In addition
$$\frac1N\sum_j\big(-N\log|\lambda_j(T_N)|-b_N\big)^2=o(1).\tag{3}$$
Consequently the uniform-common-origin weak microscopic angular point-process laws of T_N and U_N have identical subsequential limits; their radial micro-coordinate after subtracting b_N concentrates at zero. No assertion about pair-moment UI or canonical signed trace energy follows from this matching.

## 1. Exact time-average coboundary and small similarity

Let
$$C_N=\sum_{t=0}^{L-1}(1-(t+1)/L)U_N^t B_N U_N^{-t},\qquad X_N=-C_N.$$
Finite telescoping gives the exact identity
$$U_N X_N U_N^{-1}-X_N=B_N-B_{N,L},\qquad \|X_N\|\le LM_N.$$
Similarity by the actual invertible $e^{X_N/N}$ gives
$$S_N=e^{-X_N/N}T_Ne^{X_N/N}
=e^{-B_{N,L}/N}U_N+O_{\rm op}(L^2M_N^2/N^2)+o(N^{-1})
=e^{-B_{N,L}/N}U_N+o_{\rm op}(N^{-1}).\tag{4}$$
For the first equality expand the three exponentials once, with norm remainder bounded by $C(LM_N/N)^2$; the exact linear term is $-X_N-B_N+U_NX_NU_N^{-1}=-B_{N,L}$. The R_N contribution is multiplied by uniformly bounded similarity factors, which tend to one in norm by (1). This does not require the entries of B to have small off-diagonal covariance individually.

Put $Z_N=e^{-b_N/N}U_N$, a scalar times the unitary, hence normal. Since $|b_N|\le M_N$, scalar functional calculus on Hermitian $B_{N,L}$ gives
$$\|S_N-Z_N\|_{\rm HS}\le \frac{e^{M_N/N}}{N}\|B_{N,L}-b_NI\|_{\rm HS}+\sqrt N\,o(N^{-1})=o(N^{-1/2}).\tag{5}$$
This is stronger than a pointwise small normalized average but weaker than an operator-norm o(1/N) perturbation; nonnormal spectral matching still requires justification.

## 2. Radial log-majorization and the strict Schur triangle

Let $s_j$ be the singular values of S_N and write $\xi_j=-N\log s_j$, $\rho_j=-N\log|\lambda_j(S_N)|$. All are real and finite for large N: (4) gives singular values bounded between $e^{-M_N/N}-o(1/N)$ and $e^{M_N/N}+o(1/N)$, both close to one, and each eigenvalue modulus lies between minimum and maximum singular value. The standard singular-value Hoffman–Wielandt/Mirsky inequality applied to (5) gives
$$\sum_j(s_j-e^{-b_N/N})^2=o(N^{-1}).$$
The logarithm has derivative uniformly bounded on that near-unit interval, so $\sum_j(\xi_j-b_N)^2=o(N)$. Weyl multiplicative majorization (products of the k largest eigenvalue moduli are at most the products of the k largest singular values, with equality for k=N) gives ordinary additive majorization of the vectors of real logarithms, and hence also of their negatives. Karamata for the convex function $(x-b_N)^2$ then gives
$$\sum_j(\rho_j-b_N)^2\le\sum_j(\xi_j-b_N)^2=o(N),\qquad \sum_j\rho_j=\sum_j\xi_j.\tag{6}$$
In particular this proves (3). These elementary majorization facts apply to arbitrary finite complex matrices; the product inequality follows directly by applying the operator norm bound to exterior powers and taking their spectral radius.

Let $S_N=V R V^*$ be any unitary Schur triangularization and $D_N=V\operatorname{diag}(\lambda_j(S_N))V^*$ its normal diagonal part. The exact Frobenius identity is
$$\|S_N-D_N\|_{\rm HS}^2=\sum_j s_j^2-\sum_j|\lambda_j(S_N)|^2
=\sum_j e^{-2\xi_j/N}-\sum_j e^{-2\rho_j/N}.$$
Expand the scalar exponentials to first order about b_N. Their linear sums cancel by the exact equality of total logs in (6). The remainder is bounded by $C N^{-2}(\sum_j(\xi_j-b_N)^2+\sum_j(\rho_j-b_N)^2)=o(N^{-1})$, since all logarithms have magnitude at most $M_N+o(1)=o(N)$. Thus $\|S_N-D_N\|_{\rm HS}=o(N^{-1/2})$. Triangle with (5) and the standard Hoffman–Wielandt theorem for the two normal matrices D_N and Z_N proves (2). Since S_N is similar to T_N, the eigenvalues are exactly the original ones. This step avoids an invalid use of normal-matrix eigenvalue matching directly on the damped nonnormal operator.

## 3. Weak microscopic law without UI

The eigenvalue moduli approach one uniformly. Therefore (2) implies squared angular distance sum o(N⁻¹), after matching the phases (use the elementary chord-to-angle inequality on radii in [1/2,2]). Let $\Delta_j=N\,\operatorname{dist}_{\rm cyc}(\arg\lambda_j,\theta_{\sigma(j)})/(2\pi)$, so $N^{-1}\sum_j\Delta_j^2=o(1)$. For any compactly supported Lipschitz local test f, periodicize its scaled lifts on the circle. The expected absolute difference of its microscopic linear statistic under a uniform common angular origin is bounded by
$$N^{-1}\sum_j \|f(\cdot+\Delta_j)-f\|_{L^1(\mathbb R)}\le \frac{C_f}{N}\sum_j \min(1,|\Delta_j|)=o(1).$$
The same estimate applies to a bounded Lipschitz angle-radial test after centering the radial coordinates by b_N: its difference is additionally bounded by a constant times the average truncated radial displacement from (3). Thus all compact continuous local tests (by Lipschitz approximation and fixed expected intensity 1) have the same weak subsequential point-process laws. This relies neither on pair uniform integrability nor a spectral gap between eigenangles. It does not bound a quadratic canonical trace statistic: rare high local counts can still carry nonvanishing energy.

## 4. Native near-common categorical q contour application

Use the actual categorical phases $z_i=e^{iq_i/\sqrt m}$, q real, q1=0, m~N, and the same partition and symbols
$$f_q=\sum_i q_i\pi_i,\qquad v_q=\sum_{i<j}\pi_i\pi_j(q_i-q_j)^2.$$
Take $\max_i|q_i|\le(\log N)^\kappa$ for any fixed sufficiently small κ>0 (e.g. κ<1/32). The true conditioned scalar-marked band B_N(g_z) from 109ff3a6 satisfies
$$B_N(g_z)=\operatorname{Op}_N(g_z)U_N+o_{\rm op}(N^{-1}),$$
uniformly on this q range, since $t=\|g_z-1\|_W=O(N^{-1/2}\log^C N)$ and its uncorrected residual is O(h²+h t). A direct cumulant expansion in the same fixed Fourier algebra is
$$\log g_z=i f_q/\sqrt m-v_q/(2m)+O_W(m^{-3/2}\log^C N).$$
The logarithm is well defined near 1; q real makes the first two functions real. Ordinary Weyl quantization differs from exponentiating the Weyl matrix of this small logarithm by O(h log^C N/m): expand the exponential and use the exact Weyl product law with one fixed derivative moment per factor, then sum the factorial series on this norm-small family. Splitting the two matrix exponentials costs $O(m^{-3/2}\log^C N)$ by the elementary two-factor Duhamel or series estimate. Therefore
$$B_N(g_z)=e^{-B_N^{(q)}/N}\,U_N^{(q)}+o_{\rm op}(N^{-1}),$$
with the actual finite Hermitian observable $B_N^{(q)}=N\operatorname{Op}_N(v_q)/(2m)$ and the genuine unitary phase perturbation $U_N^{(q)}=e^{i\operatorname{Op}_N(f_q)/\sqrt m}U_N$. Ordinary quantization of real v_q is Hermitian; positivity is not needed for the theorem. Uniform norm bound $\|B_N^{(q)}\|\le C(\log N)^{2\kappa}$ follows by its AW comparison (the real-slice sup has this bound, ordinary-to-AW error h polylog).

To verify (1) on this family, choose $L=\lceil(\log N)^{1/2}\rceil$. The actual finite-time Egorov estimate for the fixed smooth map, through this sublogarithmic length, has error $O(h e^{CL}\log^C N)=o(1)$ in normalized HS for the smooth symbols $N v_q/(2m)$ (use the maintained fixed-order symbol composition, whose derivatives of $F^t$ cost $e^{Ct}$; no Planck-time extension). The small physical unitary phase perturbation is $O(\log^\kappa N/\sqrt m)$ in operator norm by functional calculus; over L times, replacing its iterates by those of U_N costs at most $O(L \log^{3\kappa}N/\sqrt m)=o(1)$ for these bounded observables. The actual fixed area-preserving mixing Anosov map has exponential correlations on a fixed Hölder class, from the same symbolic pressure/Gibbs input used in weighted_periodic_equidistribution.md. The observable sup is $O(\log^{2\kappa}N)$ and its fixed Hölder norm polylog, uniformly in q. Hence the area variance of its L-date average is $O((\log N)^{4\kappa}(\log\log N)/L)+o(1)$: split correlation lags at a sufficiently large multiple of loglog N to absorb the fixed polylog derivative norm, use the sup-square bound for shorter lags and exponential decay for longer ones. This is o(1) for the stated κ. Normalized Weyl HS/Parseval or the usual fixed-order trace-product identity transfers the variance to the actual quantum time average (the averaged symbol derivatives cost at most $e^{CL}\log^C N$, still subpower); the trace mean is the area integral up to arbitrary inverse powers from the Fourier alias tails. All estimates are uniform on the chosen q range and proportional clocks. Thus (1) holds with
$$b_N^{(q)}=\frac{N}{2m}\int v_q\,dx+o(1)=\frac{N}{2m}q^TK_Nq+o(1).$$

Applying (2)–(3) proves that the true complex scalar-marked band has the same common-origin weak angular local laws as the genuinely unitary weak phase perturbation $U_N^{(q)}$, after removing the deterministic scalar radial shift $b_N^{(q)}$. The positive diagonal Gaussian of a832d294 is consistent with this radial shift (its modulus-squared trace weight is $e^{-q^TK_Nq}$), but this comparison does not imply a Gaussian normalized **signed trace** law or spectral universality of $U_N^{(q)}$. In particular no random q averaging has been used to replace the fixed native U_N; evaluating the perturbed family or proving an applicable fixed-microscopic-time heat premise remains open.
