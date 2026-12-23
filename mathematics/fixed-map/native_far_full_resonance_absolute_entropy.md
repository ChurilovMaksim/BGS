# Full arithmetic resonance and sharp absolute far-pair entropy

**BGS-TRACE-1051.**

This supplements the actual FAR arithmetic theorem for literal \(U=KM\), \(N=41^n\), \(\tau=10^{-80}\), zero character. Keep physical m divisible by 40 and not by 41. The first result describes exactly the signed resonance of a prescribed forward-block permutation under uniform net grades. The second separates this and all long-block transfer methods from the absolute mass of general far fine pairs. Neither estimates the unknown signed complement of all such sectors.

## 1. Full arithmetic resonance has positive phase, with exact probability

Use the split coordinates of the generic area theorem, upper transported grade coordinates \((a_i,b_i)\), lower factors \(t_i a_i,t_i^{-1}b_i\), and the modular predecessor solutions \(f,f'\) for the b-vector. The two support submodules are
\[
 A=\{a:\ \sum a_i\equiv\sum t_i a_i\equiv0\bmod41\},\qquad
 B=\{b:\ \sum b_i\equiv\sum t_i^{-1}b_i\equiv0\bmod41\}.
\]
Let \(d_A,d_B\) be the ranks of their two rows over \(\mathbf F_{41}\). Inverse t is constant on the indices exactly when t is constant, so \(d_A=d_B=d\in\{1,2\}\). A and B have probabilities \(41^{-d}\) each under uniform vectors. On trace support, the physical pair phase is \(e_N(a^T(f-f'))\), with exact trace-product modulus \(41^2\). The choice of predecessor solutions changes \(f-f'\) only by a vector annihilating A, so the following is well-defined:
\[
  \mathcal R=\{b\in B:\ f-f'\in A^\perp\},
 \qquad
 A^\perp=\{z:\ a^T z=0\bmod N\ \forall a\in A\}.
\]
For \(b\in\mathcal R\) and \(a\in A\) the phase is exactly \(+1\), not merely positive on average. For every fixed \(b\in B\setminus\mathcal R\), the entire uniform sum of phases over a∈A is exactly zero by the finite character orthogonality identity.

Write \(\alpha,\beta\) for the two forward cyclic orders and \(c=c(\alpha^{-1}\beta)\). The full uniform signed expectation is exactly \(N^{c-k}\). In fact each independent uniform Weyl block on the two shores averages to \(P_\Omega\) (uniform Weyl conjugation is scalar conditional expectation), with any common cat factor preserving this projection. Sewing the resulting \(k\) projectors gives an \(N^{-k}\) factor and precisely \(c\) free scalar index cycles, hence \(N^{c-k}\). Therefore exact counting gives
\[
 \Pr_b(\mathcal R)=41^{d-2}N^{c-k},\qquad
 \Pr_b(\mathcal R\mid B)=41^{2d-2}N^{c-k},\qquad
 \Pr(a\in A,b\in\mathcal R)=41^{-2}N^{c-k}.
\]
These equalities account for all support and scalar normalization factors. The exact positive signed score on this resonance set is \(N^{c-k}\); there is no contribution on its complement after summing all a. For actual independent native block displacement laws the TV error \(O(kN^3 q_\tau^{\ell_{\min}})\), or the sharper good-clock version using the modulus \(41^2\), transfers both selected scores. Under fixed-cut separation and the true far/no-common deletions, use the same absolute-error budget as in the master theorem. This does not claim that varying-cut families can be once-counted without the separate collar argument.

The full arithmetic resonance is not the same event as a single designated quartet carrier test. If the tested transfer moves only the a-coordinate in the equal-displacement pair, then its corresponding scalar carrier vanishes on \(\mathcal R\). For the simultaneous **two-coordinate** transfer with vector Z of the equal-displacement theorem, only the Z coordinate coupled to an a-shift is forced zero by \(\mathcal R\); the other need not be zero because this shift criterion did not preserve the b-resonance. Nevertheless the entire full-vector \(Z\ne0\) slice has exact signed zero under uniform law by the joint η-shift. Hence the full-vector \(Z=0\) slice has the exact signed score \(N^{c-k}\), although it need not be pathwise positive and is not interchangeable with \(\mathcal R\).

## 2. Sharp absolute pair weight and the entropy deficit

Literal zero-character map \(U_N=K_NM_N\), \(\tau=10^{-80}\), \(N=41^n\). Let \(K_N=\sum_v\kappa_vD_v\) in the strict periodic modular Weyl basis, \(Z_\kappa=\sum_v|\kappa_v|\), and take good physical clocks \(5\mid m,\ 41\nmid m,\ m\asymp N\) (in particular the \(40\)-divisible ones). All pair statements below concern the exact **absolute** sum of the signed expansion of the ordinary squared trace. The omitted signed contribution and the full form factor remain open.

### A fixed nondegenerate mixed chart forces \(Z_\kappa\asymp_\tau N\)

Use the actual fixed-time stripped mixed column \(B_N(q,p)=e(-Npq)(K_Ne_p)(q)\) on the double \(N^{-1}\)-grid, with \(e_p(q)=e(Npq)\) and \(e(t)=e^{2\pi it}\). The complete-deck theorem (TRACE-837), equations (3)–(6) of `physical_full_deck_weyl_matrix_20261208.md`, gives
\[
  \|B_N-a_\tau e^{iN\Phi}\|_{\ell^2_{\mathrm{avg}}(q,p)}
       =O_\tau(N^{-1}),\qquad \|\Phi/\tau-g\|_{.17}<10^{-59},
\]
where \(a_\tau\) is fixed smooth and nowhere zero. Here the squared grid norm divides by \(N^2\). For the ordinary representative \(W(a,b)\), its stripped column is exactly \(e(ap+bq+ab/(2N))\). Thus the Weyl coefficient of \(B_N\) is its double-grid Fourier coefficient at \((b,a)\) times \(e(-ab/(2N))\). Passing to strict periodic modular \(D_v\) introduces one further unit scalar on each coefficient; use the same scalar below on the actual and localized vectors. No ordinary-half/modular-half phase identification is needed.

For a concrete two-dimensional regular chart, use angular variables \(u=2\pi q,\ P=2\pi p-\alpha\) of Appendix A(c) in `physical_one_mark_ridge_collective_20261208.md`. At \(u_0=2\pi/7,\ P_0=0\),
\[
 g(u,P)=V(u)+B(u)\cos P,\qquad
 B(u)=(1+\cos7u)(1-\cos u)/100 .
\]
Then \(g_{uP}=0,\ g_{PP}=-B(u_0)<-.0058\), since \(u_0>\pi/4\). Also
\[
 V''(u_0)=-49+49(1+\cos u_0)(.1+.01\sin u_0)\le-38.22,
 \qquad |B''|\le 1.14 .
\]
The Hessian of \(g\) is therefore strictly negative definite at this point. Cauchy applied to the displayed action bound transfers this with fixed margin to \(\Phi/\tau\). Choose a small convex outer chart on which the Hessian remains negative definite and bounded away from singularity, and a fixed nonnegative nonzero smooth cutoff \(\chi\) compactly supported inside it. The gradient map on the outer chart is injective and inverse-Lipschitz by integrating the definite Hessian along the line segment between two points.

Let \(c_\nu\) be the double-grid Fourier coefficients of \(\chi a_\tau e^{iN\Phi}\), including the exact same unit phases as the original Weyl coefficients. Uniformly in the centred deck frequency, \(\|c\|_\infty\le C_\tau/N\): by grid Poisson summation the central integral is a two-dimensional oscillatory integral with the linear slope \(2\pi\nu/N\) in a compact square. Near the image of the cutoff support, the unique critical point remains inside the larger chart, with uniformly invertible Hessian, so ordinary parametric stationary phase gives \(O_\tau(N^{-1})\); outside a slightly larger neighborhood of that compact gradient image the phase on the support is uniformly nonstationary. For every other alias a largest alias coordinate gives a derivative separated from zero by \(cN(1+|k|)\), since the real slope of \(\Phi\) is tiny; iterated integration by parts sums their contributions to \(O_{\tau,A}(N^{-A})\). All amplitudes and cutoffs are fixed before \(N\to\infty\).

Finite-grid Parseval and the column error now give
\[
 \sum_\nu\bar c_\nu\kappa_\nu
   = \operatorname{avg}_{q,p}\chi(q,p)|a_\tau(q,p)|^2+O_\tau(N^{-1})
   \longrightarrow \int\chi|a_\tau|^2>0.
\]
Thus \(Z_\kappa\ge c_\tau N\). Conversely \(Z_\kappa\le N\) by Cauchy and \(\sum|\kappa_v|^2=1\) on exactly \(N^2\) Weyl labels. This one-chart proof does not assume global absence of caustics or replace the literal coupling by a vanishing one.

### Exact support condition has a uniform positive probability

Put \(\rho_v=|\kappa_v|/Z_\kappa\). A physical fine word \(u=(u_0,\dots,u_{m-1})\) has Weyl net grade \(Y=\sum_{j=0}^{m-1}S^j u_j\), up to the consistent inverse/transpose convention, and exact trace modulus
\[
 |a_u|=41\,Z_\kappa^m\rho^{\otimes m}(u)\,
             {\bf1}_{Y\equiv0\bmod41}.
\]
Indeed \(S^5=I+41D\) with \(\det D=-4\); at the specified clocks the kernel of \(S^m-I\) is \((N/41)G_N\) and its image is \(41G_N\). Exact Weyl conjugation kills the trace outside the annihilator \(41G_N\), and makes its modulus constant on that image. Weyl Parseval \(\sum_Y|\operatorname{Tr}(D_YM^m)|^2=N^2\) gives the constant \(41\).

The probability \(p_{\rm supp}=\Pr_\rho(Y\equiv0\bmod41)\) is at least \(1681^{-200}\), uniformly even for an arbitrary \(\rho\). Reduce to \(G_{41}\) and use consecutive blocks of five. Since \(S^5=I\) and \(S-I\) is invertible there, \(\sum_{j<5}S^j=0\); requiring all five residues to agree gives the common five-block law \(\nu(0)\ge1681^{-4}\). Write \(m/5=41s+j\), \(0\le j<41\). Force the \(j\) leftovers to zero and the 41 independent \(s\)-block sums to agree; their total is then zero, while the agreement probability is at least \(1681^{-40}\) by power-mean, also when \(s=0\). The leftover cost is at worst \(1681^{-160}\). Exact normalized absolute pair weight is therefore the two independent \(\rho\)-words conditioned on their two respective supports, and the total ordinary pair variation is
\[
 41^2p_{\rm supp}^2 Z_\kappa^{2m}
          =\exp(2m\log N+O_\tau(m)).
\]
An external \(N^{-2}\) normalization leaves the exponent at this scale unchanged.

### Sharp absolute obstruction to offset libraries and exact tracks

For a fixed relative root \(h\) before support conditioning, the \(\delta_t=v_{t+h}-u_t\) are iid with mass
\[
 \pi(\delta)=\sum_u\rho_u\rho_{u+\delta}
     \le\sum_u\rho_u^2=Z_\kappa^{-2}\le C_\tau/N^2 .
\]
Thus any deterministic library of at most \(\exp((2-\varepsilon)m\log N)\) prescribed pairs \((h,\boldsymbol\delta)\), possibly across all \(m\) roots and depending on \(N,m,U_N\) but not on the random word pair, carries conditional absolute probability at most
\[
  1681^{400}\exp(-\varepsilon m\log N+O_\tau(m)).
\]
Equivalently each fixed-root offset law has conditional min-entropy at least \(2m\log N-O_\tau(m)\), its maximal leading scale. No independence is asserted after support conditioning; the constant denominator suffices.

At given cyclic starts a length-two fine match across shores costs \(Z_\kappa^{-4}\); \(m^2\) starts give probability \(O_\tau(N^{-2})\), also after conditioning. One length-40 fine tuple match costs \(Z_\kappa^{-80}\), giving the stronger \(O_\tau(N^{-78})\) in that test. At one cyclic alignment the grade-match indicators are iid before conditioning, each with probability \(Z_\kappa^{-2}\). A binomial union bound over any fixed fraction \(1-\delta_0>0\) of matched slots and all roots yields probability \(\exp(-2(1-\delta_0)m\log N+O_\tau(m))\) for distance at most \(\delta_0m\) from some rotation. Hence \(1-O_\tau(N^{-2})\) of the native absolute weight is genuinely far and has no common forward fine run of length two, while every library with a fixed entropy deficit captures a vanishing fraction of that weight. This does not lower-bound the remaining complex signed subtotal or exclude cancellation by mechanisms that do not use exact trajectories or prescribed offset libraries.
