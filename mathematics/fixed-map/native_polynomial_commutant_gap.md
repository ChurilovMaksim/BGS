# A polynomial commutant gap for the original Hamiltonian and Floquet operator

**Claim:** `BGS-TRACE-1096`.

Consider the literal fixed-pin map and conventions of the [finite Hamiltonian observation theorem](actual_hamiltonian_delay_finite_exceptions.md). Its finite critical set, finite off-diagonal equal-observation relation and regular singleton are established there. Write H for a finite set of signed delay functions defining both sets, and F for the original smooth Anosov map. All matrix traces and Hilbert–Schmidt norms are normalized.

## 1. Cut Weyl coercivity and polynomial low-frequency bound


Let \(X\) commute with \(U_N\), \(\|X\|_{2,N}=1\), \(\operatorname{tr}_N X=0\). Let \(B_0\) be the finite set of projections of the off-diagonal defects and the critical set \(C\). Choose a fixed real smooth \(0\le\chi\le1\) vanishing near \(B_0\), and \(X^\chi=\operatorname{Op}_N(\chi)X\operatorname{Op}_N(\chi)\). For either coordinate character \(e_\ell(x)\), the smooth function
\[
 \chi(x)\chi(y)(e_\ell(x-y)-1)
     =\sum_{j\in\mathcal J} c_{\ell,j}(x,y)\,[g(F^j x)-g(F^j y)]
\]
has smooth coefficient functions. Off the equality relation this is ordinary division by the sum of squares. Near the regular diagonal, the mean-value matrix of \(H(x)-H(y)\) has full column rank and smoothly solves for the local difference coordinates; other equality points are disjoint from the cutoff supports. A finite smooth partition of unity joins these divisions.

On the HS matrix space quantize a torus product harmonic by left Weyl on \(x\) and right Weyl on \(y\), giving opposite symplectic phases on the two copies. Products of two fixed smooth symbols differ from product quantization by \(O(N^{-1})\) in HS-operator norm by absolute Fourier moments. Since \(X\) commutes \(U\), all exact conjugates \(A_j=U^{-j}A_NU^j\) have \(\|[A_j,X]\|_{2,N}=\|[A_N,X]\|_{2,N}\); fixed-time Egorov gives \(A_j=\operatorname{Op}_N(g\circ F^j)+O(N^{-1})\) in op norm (the stronger native \(O(N^{-2})\) also suffices). Quantize the preceding division and products. With \(T_\ell\) the two basic Weyls, it gives
\[
 N\|(T_\ell X^\chi T_\ell^*-X^\chi)\|_{2,N}
       \le C_\chi(1+N\|[A_N,X]\|_{2,N}).
\]
These two difference operators are **exactly diagonal on the centered discrete Weyl coefficients**; their multipliers have modulus \(2|\sin(\pi w_i/N)|\ge4|w_i|/N\). Thus for the actual discrete Weyl projection \(\Pi_{\le R}\) in both centered coordinate magnitudes,
\[
 \|(I-\Pi_{\le R})X^\chi\|_{2,N}
 \le C_\chi R^{-1}(1+N\|[A_N,X]\|_{2,N}).                 \tag{Q1}
\]
No upgrade from anti-Wick diagonal concentration to Fourier tightness is assumed: (Q1) is the explicit Fourier estimate.

A second native input is the scalar low-Weyl bound on every centered commuter:
\[
 \|\Pi_{\le 3R}X\|_{2,N}\le C_\tau\sqrt{(1+\log R)/J}+o(1),
 \qquad R=N^\alpha,\quad J=\lfloor c_\tau\log N\rfloor,        \tag{Q2}
\]
for sufficiently small fixed positive \(\alpha,c_\tau\). To check this, let \(a\) be the trigonometric symbol of \(\Pi_{\le3R}X\), so \(\|a\|_2=\|\Pi_{\le3R}X\|_{2,N}\), \(\int a=0\), and \(\|a\|_{C^k}\le C_k R^{k+1}\|a\|_2\). Native exponential area mixing of the actual Anosov map (the same input used in TRACE-1044) bounds centered correlations by \(\min(1,C R^{2k+2}e^{-c|t|})\|a\|_2^2\). Its sum is \(O(1+\log R)\|a\|_2^2\), hence the classical \(J\)-average has \(L^2\) norm at most the right factor in (Q2) times \(\|a\|_2\). Fixed derivative logarithmic Egorov is uniform here with error \(O_\tau(N^{-1}e^{C J}R^{C'})=o(1)\|a\|_2\) by choosing \(c_\tau,\alpha\) small. Normalized-HS torus quantization of the average differs in norm from its classical \(L^2\) norm by \(o(1)\|a\|_2\): the Fourier aliases outside the central square are bounded by the \(C^4\) seminorm times \(O(N^{-2})\). Pair this averaged operator with \(X\), using exact commutation and the center truncation identity \(\langle\operatorname{Op}(a),X\rangle=\|a\|_2^2\); dividing by \(\|a\|_2\) gives (Q2).

A smooth fixed cutoff cannot create substantial low Weyl mass from frequencies beyond \(3R\). Truncate the two cutoff factors at frequencies \(R\); the discarded Fourier \(\ell^1\) tail is \(o(1)\), while the exact Weyl product shows that the resulting truncated product can contribute to \(\Pi_{\le R}\) only from centered source frequencies \(\le3R\) (there is no modular alias because \(3R<N/2\)). Hence
\[
 \|\Pi_{\le R}X^\chi\|_{2,N}
 \le C_\chi\|\Pi_{\le3R}X\|_{2,N}+o(1).                   \tag{Q3}
\]

## 2. A native polynomial stationary commutant gap

For operators with \(\|X\|_{\rm op}\le B_*\), choose fixed cutoff \(\chi\) near one except in a tiny-area neighborhood of \(B_0\). The omitted normalized-HS norm is at most \(C B_*\|1-\chi\|_{L^2}+o(1)\) by exact HS bounded multiplication and fixed Weyl trace calculus, so \(\|X^\chi\|_2\) is uniformly bounded below. Equations (Q1)–(Q3) then yield the power gap as below, without entropy. This bounded-operator-norm version can also use merely a.e. observation separation: dense actual orbits hit the unique-max regular chart, equality forces their partners into the same local observation chart, and the union of finitely many preimages of that regular chart has arbitrarily large area. A smooth cutoff there, supported in a finite union of such preimages, gives finite immersion and pair separation on its support.

For **unrestricted** commuters, use the primary entropy theorem [Nonnenmacher, *Entropy of Chaotic Eigenstates*, Thm. 7(ii), §5.2 example (3)](https://arxiv.org/pdf/1004.4964#page=5). It explicitly covers a smooth Hamiltonian-time exponential composed with a quantized hyperbolic toral symplectomorphism satisfying the checkerboard condition; our \(S\equiv I\pmod2\), ordinary zero-boundary metaplectic, and \(e^{iN\tau \operatorname{Op}_N(g)}\) are precisely this class (an irrelevant scalar and inversion orientation preserve eigenstates). In dimension \(2\) the bound is \(h_{\rm KS}(\mu)\ge\int\log J^u\,d\mu-\lambda_{\max}/2\) for any semiclassical eigenstate limit. The actual near-cat derivative and unstable cone bounds give uniform positive RHS, e.g. \(\log 5.7-\tfrac12\log 8>0\) with the unstable adapted equivalent metric; the metric changes the integrated unstable Jacobian by a coboundary only. In particular no eigenstate subsequential semiclassical measure is supported on the finite periodic set \(B_0\).

It follows that some **fixed** smooth cutoff \(\chi\), vanishing near \(B_0\), has \(\langle\psi,\operatorname{Op}_N(\chi^4)\psi\rangle\ge c_*>0\) uniformly over all native eigenstates for large \(N\). Otherwise choose successively smaller neighborhoods and a diagonal sequence of eigenstates for which the cutoff expectation tends to zero; weak positive semiclassical limits would concentrate on \(B_0\). Positive anti-Wick cutoffs give the same criterion, differing by \(o(1)\) in norm for fixed smooth symbol. Since \(XX^*\) commutes with \(U\), its normalized state is a positive eigenstate mixture (at any multiplicity diagonalize the density on the eigenspace), and the same cutoff lower bound holds for its position-phase marginal.

Suppose along a subsequence \(N\|[A_N,X]\|_2\le\epsilon R\). For small fixed \(\alpha<1\) this implies \([A_j,X]\to0\) for every fixed \(j\). Use the positive doubled anti-Wick measure of \(X\) as in TRACE-1070; for fixed smooth \(a,b\), its moments are \(\operatorname{tr}_N(\operatorname{AW}(a)X\operatorname{AW}(b)X^*)\). It has mass one with first marginal the state \(XX^*\). Any weak limit \(\Gamma\) is supported on the literal delay equality relation, because \(\int|g_j(x)-g_j(y)|^2\,d\Gamma=\lim\|[A_j,X]\|_2^2=0\), by fixed symbol products and AW/Weyl equivalence. Therefore
\[
 \lim \|X^\chi\|_{2,N}^2
   =\int \chi(x)^2\chi(y)^2\,d\Gamma
   =\int\chi(x)^4\,d\Gamma_1\ge c_* ,
\]
since every off-diagonal equality pair projects into \(B_0\). This is only the cutoff **mass** argument; frequency control is supplied separately and exactly by the Weyl commutator calculation (Q1).

Choose fixed \(\alpha>0\) still smaller so (Q2)–(Q3) make the low-frequency norm of \(X^\chi\) less than \(\sqrt{c_*}/4\), while (Q1) makes its high-frequency norm less than \(\sqrt{c_*}/4\) by choosing \(\epsilon>0\) sufficiently small. This contradicts the preceding cutoff mass. Thus for this literal pinned map there are constants \(c,\alpha>0\), with no asserted numerical onset, such that
\[
 \boxed{\quad
   \gamma_N=\inf_{\substack{[X,U_N]=0,\ \operatorname{tr}_NX=0\\
                           \|X\|_{2,N}=1}}
            \|[A_N,X]\|_{2,N}^2 \ge c\,N^{-2+2\alpha}
       \quad\text{for all sufficiently large native } N .
 \quad}
\]
The bounded-op version holds independently of the entropy citation, with its own constants. An immediate exact all-clock consequence is
\[
 \operatorname{tr}_N(A_N U_N^m A_N U_N^{-m})
 \le \operatorname{tr}_N A_N^2-\tfrac12\gamma_N(1-|q_m|^2),
\]
apply the gap to the centered \(U_N^m-q_m I\); the zero-residual case requires no normalization. It is an upper echo deficit, not an upper bound on \(|q_m|\) or microscopic occupancy. It also gives polynomial quantitative locking for the exactly Pell-matched lift if the exact-root Hamiltonian defect is \(o(N^{-5/2+\alpha})\), via the normalized root-spacing inequality in the separate lift barrier. No stability of high angular moments under arbitrary HS perturbations is inferred.
