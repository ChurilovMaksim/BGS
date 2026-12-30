# Phase-band and time-domain Weyl observability without intermediate measurements, all the way to macroscopic radius

This is the definitive strengthening of the preliminary Gaussian-square argument af7efbc9. Fix the literal odd-level kicked map \(Q=\mathrm{Ad}\,U_N\). Let \(u_N(d)=\min_{z\in\mathbb Z^2}|d+Nz|\), \(H_R\) be the orthogonal projection onto ordinary finite Weyls \(u_N(d)\le R\), and \(\Pi_\perp\) discard the scalar/Bell Weyl. No averaging of the map, initial state, dimension or clock is assumed.

There exist system-only \(a,C,c>0\), \(a<1\), such that for every sufficiently large native \(N\), **every** \(2\le R\le aN\), \(L=\lceil C\log N\rceil\), and every integer \(t\),
\[
 {1\over L}\sum_{j=t+1}^{t+L}Q^{-j}(I-H_R)Q^j
 \ \ge\ c\,\omega\,\Pi_\perp,\qquad
 \omega={\log(N/R)\over\log N}.                                    \tag{1}
\]
The right side is *linear*, not quadratic, in the logarithmic scale ratio. Thus each true traceless state spends a positive proportion of logarithmic dates a definite distance outside \(N^\beta\) for each fixed \(\beta<1\). Even for a fixed sufficiently small **macroscopic** \(R=aN\), its summed exterior mass over the logarithmic window is bounded below independently of \(N\). For any spectral arc of \(Q\) of radius \(\Delta\le c_1\sqrt\omega/L\), its traceless spectral projection \(E\) satisfies
\[
 E(I-H_R)E\ \ge\ c_2\,\omega E.                                    \tag{2}
\]
This covers every vector in every genuine narrow charge band, including all exact eigenoperators and all traceless stationary operators. The assertions concern full unmeasured trajectories and not just ones postselected to survive tests. They do not determine true unmarked spectral spacings.

## Native hard comparator in an ordinary polynomial-weighted Hilbert space

Use a fixed hard no-wrap projection \(P_0\) onto \(0<|d|_*\le r_0 N\) in the adapted norm of TRACE1324, so it contains every nonscalar \(u_N(d)\le a_0 N\) for some \(a_0>0\). Put \(S=P_0Q P_0\) with zero extension outside that aperture on the traceless space. For some \(p>0,\ 0<r<1,\ C_0\), there are positive diagonal weights \(q=q_{p,N}\) such that
\[
 \Vert q S^kq^{-1}\Vert\le C_0 r^k,\quad q(d)+q(d)^{-1}
 \le C_0(1+u_N(d))^p.                                              \tag{3}
\]
For clarity, the small fixed macroscopic **hard** aperture itself need not satisfy the all-macroscopic-tail hypothesis for a *full soft* noise law. Here are the exact inputs establishing (3) without making that substitution. The finite native exponential-weight hard matrices from TRACE1324 converge in trace norm to \(B_\infty\), whose traceless spectral radius \(\rho<1\) bounds all their limiting eigenvalues; hence all the true hard eigenvalues lie in \(|z|<r\) for large \(N\) when \(\rho<r<1\). In the polynomial conic blocks of TRACE1325, “Polynomial conic weights and admitted blocks” and “Disallowed high tails”, the proof first bounds the **hard** high-high compression in this precise no-wrap aperture by \(D\chi^{-p}+\delta_p(K)+o_N(1)\), \(\delta_p(K)\to0\) for the low cutoff \(K\to\infty\). No exterior soft tail occurs because all those entries are zero. Choose fixed \(p,K\) to make it \(<r/4\). Fixed rows and columns converge in norm to their classical polynomial-weighted counterparts by the same fixed-label convergence and summable disallowed tails, since hard cutoffs equal one on each fixed label eventually. The cross blocks to the finite low projection thus converge in norm; the high-block resolvents on \(|z|=r\) are uniformly bounded and converge strongly by their Neumann series. The resulting finite low Schur matrices converge uniformly on that circle. Their limiting determinant has no zero there: compare the identical limiting Schur matrices obtained from growing **classical hard** finite compressions, whose finite matrices are similar to the exponential weighted truncations converging in trace norm to \(B_\infty\), as in TRACE1325's proof. More explicitly their Schur determinants converge uniformly on compact sets in \(|z|>r/4\) and are nonzero at large \(z\), so any limiting zero away from the closed radius-\(\rho\) disk would force such classical eigenvalues by Rouché, contradicted by the trace norm convergence. Exact finite block inversion bounds \((z-qSq^{-1})^{-1}\) uniformly around \(|z|=r\). Cauchy integration gives (3). The polynomial weights outside the aperture can be set to one. This is not an unweighted power bound for the full bare unitary or an application of an exponential similarity with exponentially large endpoints.

## Analytic finite speed on the actual modular label lattice

Set \(F(d)=1+u_N(d)\). There are \(\sigma_0>0\) and \(K_0>1\) such that for \(0<\sigma\le\sigma_0,\ h\ge0\),
\[
 \big\|\,e^{\sigma K_0^{-h}F} Q^h e^{-\sigma F}\,\big\|\le1.        \tag{4}
\]
Only the original finite-frequency Hamiltonian and unitary bare Weyl relabel are used. Indeed the bare relabel increases \(F\) by at most a fixed factor \(K_b\), including at modular folds, since the underlying toral integer linear map is Lipschitz for shortest distance. Its unimodular phases do not change the norm. During the kick \(f'(t)=\Gamma f(t)\) with skew-Hermitian \(\Gamma\), the finitely many allowed jumps \(d\to d+u\) have coefficients bounded by \(C F(d)\) by the true sine generator, \(|N\sin(\pi\omega(u,d)/N)|\le C_u u_N(d)\), including aliases in the ordinary gauge. For these jumps \(|F(d+u)-F(d)|\le|u|\), \(F(d+u)\asymp F(d)\). Consequently, for \(0\le\sigma\le\sigma_0\) and \(z=e^{\sigma F}f\),
\[
 \left|\Re\langle z,(e^{\sigma F}\Gamma e^{-\sigma F}-\Gamma)z\rangle\right|
 \le C\sigma\langle z,Fz\rangle .
\]
This follows termwise by \(|e^{\sigma(F(d+u)-F(d))}-1|\le C_u\sigma\) and \(2|z_d z_{d+u}|\le |z_d|^2+|z_{d+u}|^2\), summing the fixed jumps and using neighboring comparability. Along the shrinking radius \(\sigma'(t)=-C\sigma(t)\), differentiating the squared norm includes \(2\sigma'\langle z,Fz\rangle\); unweighted \(\Gamma\) contributes zero. The norm is thus nonincreasing throughout the finite kick. The signed orientation of the fixed kick only changes the harmless absolute constant. Combining one kick with the bare factor and iterating proves (4). A bound at **fixed** radius through all dates was not asserted.

Choose a small fixed \(\kappa>0\) with \(\kappa\log K_0<1/2\), and then choose \(a\in(0,a_0)\) sufficiently small independently of \(N\). Put \(g=\log(N/R)\), \(h=\lfloor\kappa g\rfloor\), so \(g\ge\log(1/a)\), \(h\asymp g\); choose \(a\) to make this lower bound on \(h\) as large as any fixed contraction constants below require. Since \(K_0^h\le (N/R)^{1/2}\), on traceless vectors (4) gives for \(0\le k\le h\),
\[
 \|(I-P_0)Q^k H_R\|
 \le \exp\{\sigma_0(1+R)-\sigma_0 K_0^{-h} a_0 N\}
 \le C e^{-c\sqrt{NR}}.                                            \tag{5}
\]
In particular choose \(\sqrt a<a_0/2\) so \(R\le (a_0/2)\sqrt{NR}\) even at the largest permitted radii. By \(Q-P_0QP_0=(I-P_0)Q+P_0Q(I-P_0)\), telescope and use the contractivity of \(S\) to obtain
\[
 \|(Q^h-S^h)H_R\|_\perp\le C h e^{-c\sqrt{NR}}.                   \tag{6}
\]
This is a finite quantum estimate for arbitrarily folded labels. It does not impose a continuum leading-order Egorov cutoff \(N^{2/3}\), or pay for the number of input labels.

## Sparse testing, removal of every test, and phase localization

Take \(J=2+\lceil C_3[1+\log(2+R)/h]\rceil\), with large fixed \(C_3\). Then \(J\asymp1+\log(2+R)/g\), \(Jh\asymp\log N\). By (3) and \(\|S\|\le1\),
\[
 \Vert(S^h H_R)^J\Vert_{\perp}
 \le C(1+R)^{2p}(C_0 r^h)^{J-1} <1/4 .
\]
The polynomial weight is paid **only twice in the entire word**: leave the first \(S^h\) as an ordinary contraction; insert \(q^{-1}\) next to the first \(H_R\), \(q\) next to the last \(H_R\), and use that all interior \(H_R\) commute with \(q\). The choice of \(a\) makes \(h\) large enough for \(C_0r^h\le r^{h/2}\); \(C_3\) absorbs both endpoint factors. From (6) and ordinary factor contractivity,
\[
 \Vert(Q^hH_R)^J\Vert_\perp\le1/2                                   \tag{7}
\]
for all large \(N\), since \(Jh\,e^{-c\sqrt{NR}}=o(1)\) uniformly. When \(R\) is macroscopic, \(J=O(\log N)\), not fixed.

To remove the tests without a spurious factor \(J\), the following elementary finite projection bound is useful. For arbitrary orthogonal projections \(P_i\) and a unit vector \(v\), put \(v_0=v,\ v_{i+1}=P_i v_i,\ e_i=(I-P_i)v_i\). Then \(\sum\|e_i\|^2=1-\|v_J\|^2\), \(v-v_J=\sum e_i\), and \(\langle v,e_i\rangle=\langle(I-P_i)v,e_i\rangle\). Cauchy therefore gives
\[
 1-\|v_J\|\le\Re\langle v,v-v_J\rangle
 \le \left(\sum_i\|(I-P_i)v\|^2\right)^{1/2}(1-\|v_J\|^2)^{1/2}.
\]
Thus if \(\|v_J\|\le1/2\), the **unmeasured** sum is at least \((1-\|v_J\|)/(1+\|v_J\|)\ge1/3\), independently of the number and order of the tests. Apply this bound in the interaction picture \(P_i=Q^{-ih}H_R Q^{ih},\ 0\le i<J\), whose chronological product norm is bounded by (7). For every unit traceless \(w\),
\[
 \sum_{i=0}^{J-1}\|(I-H_R)Q^{ih}w\|^2\ge1/3.                       \tag{8}
\]
Apply (8) to \(w=Q^{t+1+b}v\) for all residues \(0\le b<h\). Those grids partition exactly the first \(Jh\) consecutive dates in (1). Extend by nonnegative terms to the uniform \(L=\lceil C\log N\rceil\ge Jh\). Their sum is at least \(h/3\), and \(h/L\ge c\omega\). Scalar and traceless parts reduce each summand, with zero on the scalar, proving (1).

For a unit vector in the arc in (2), centered at \(e^{i\theta}\), the spectral theorem gives \(\|(Q^j-e^{ij\theta})v\|\le j\Delta\). By the HS direct-sum triangle, the square root of the mean occupation on the first \(L\) dates is at most \(\|(I-H_R)v\|+L\Delta\). Inequality (1) bounds that same square root below by \(\sqrt{c\omega}\), which gives (2) for suitably small \(c_1\). All statements are lower bounds; no optimality of the constants or claimed failure at larger radii is needed.

**Direct sources.** TRACE1324 genuine hard native Fredholm convergence, TRACE1325 genuine hard conic high block and finite low Schur argument, literal application and normalization as in TRACE1328. The elementary projection estimate is proved directly, not claimed as a new abstract inequality. The new conclusions concern observation of the original closed unitary across all vectors, a uniform phase band and near-macroscopic to macroscopic label scales; they are not a proof of BGS.
