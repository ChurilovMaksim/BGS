# The true one-pulse law at subexponentially rare W6 alignments, in weighted total variation

Inherit the original fixed model, full actual unsigned W6 weights \(b_X=|\beta_{N,m}(X)|\) including proper repeats, \(N<m<2N\) along all odd \(N\), any fixed nonnegative Hölder physical sensor \(V\) vanishing precisely on the diagonal, \(\Delta>0\), finite ground types \(u\in\mathcal G\), their exact canonical anchors, and \(A_u,B_u,a_u(K),a(K),\mu_m,D_m,Z_m(K)\) of the critical theorem (CP, SHA256 ab159e0cdfd7dd0e2ce56dfa4c0b0d9590e98b256963a7f7d3f579be94c22f6d). For \(r=r_{N,m}\to\infty\), \(\log r=o(m)\), choose cooling \(K\) with
\[
                        r m a(K)\longrightarrow \lambda_0\in(0,\infty).                     \tag{1}
\]
Uniformity means along every such sequence and for arbitrary bounded rootwise tests; this is not obtained by multiplying CP's additive \(o(1)\) error by \(r\).

For each date \(t\) and type \(u\), let \(v_{m,t}^u\in G_m\) be the actual torus displacement obtained by periodically repeating the canonical finite integer carry word of that one ground homoclinic with its anchor at \(t\) and taking its unique periodic real Green response modulo the lattice. This is not a two-sided infinite trajectory used in place of a true periodic root. Write \(w_{u,t}(X)=\exp[B_u(L^t X)-KA_u(L^tX)]\). For any test \(|H_m(X,Y)|\le1\) (complex, \(m\)-dependent and not necessarily continuous or reroot-invariant),
\[
 \left|
 \frac1{D_m}\sum_{X\ne Y} b_X b_Y e^{-K E_m(X,Y-X)} H_m(X,Y)
 -\sum_{u,t}\sum_{X\in G_m}\mu_m(X) w_{u,t}(X)H_m(X,X+v_{m,t}^u)
 \right|=o(r^{-1}).                                                         \tag{2}
\]
In particular \((Z_m-D_m)/D_m=(1+o(1))m a(K)\). The conditional law given a true noncoincidence is \(o(1)\)-close in variation to the following model. Pick \(u\) with probabilities \(a_u(K)/a(K)\), pick a date uniformly on \(\mathbb Z/m\), and draw a **genuine periodic base** with probability proportional to \(\mu_m(X)w_{u,t}(X)\). Set \(Y=X+v_{m,t}^u\). The approximation of the base in this joint law is not by a continuous distribution; such a total-variation replacement would be false. Consequently the single replica's Laplace factor for arbitrary penalties \(0\le h_{u,t}\le1\) is
\[
  1+\sum_{u,t}(h_{u,t}-1)a_u(K)+o(1/r),                                  \tag{3}
\]
where the no-pulse penalty is one and arbitrary penalties in \([0,1]\) can be used outside the true singleton and zero sectors. E.g. for \(r\) independent repetitions of this paired positive statistic, arbitrary deterministic individual penalties \(h_{\ell,u,t}\), logarithms of their joint factors equal \(\sum_{\ell,u,t}(h_{\ell,u,t}-1)a_u(K)+o(1)\), uniformly. This last assertion is for a *product of the paired measures*, not by itself a theorem about a permutation union or the unrestricted signed microscopic point process.

**Proof.** By CP (1), with \(z=e^{-K\Delta}\), \(c K^{-p}z\le a(K)\le Cz\) for large \(K\). The same lower bound holds for every \(a_u\), after enlarging \(p\) and decreasing \(c\), by the common Hölder ball estimate at each of the finitely many actual minima. Hence \(K\asymp\log(mr)\), \(K=o(m)\), and \(r m z=O(K^p)\). Let \(F_{u,K}=w_{u,0}/z\), \(F=\sum_u F_{u,K}\); \(F\) is bounded independently of \(K\) and its fixed Hölder norm costs \(O(1+K)\). By CP §2's nonnegative relative comparison of \(\mu_m\) to \(Q_m\) and the true stability-weighted equidistribution bound,
\[
 \int z F_{u,K}\,d\mu_m=(1+O(1/N))\,[a_u(K)+O(z(1+K)e^{-c_0m})]
                      =(1+o(1))a_u(K).                                   \tag{4}
\]
The exponentially decaying absolute error is indeed negligible **relative** to \(a_u(K)\), since \(a_u\ge cK^{-p}z\) and \(K=o(m)\). By exact invariance (4) holds at each date, with identical actual expectation. In particular for \(T=z\sum_t F(L^t X)\), \(\int T\,d\mu_m=(1+o(1))ma(K)\).

We need the uniform estimates
\[
       \sup_m\int e^{3T}d\mu_m<\infty,\qquad
                  r\int T^2 e^{2T}d\mu_m\longrightarrow0.                \tag{5}
\]
If \(r\ge K^{2p+1}\) then \(0\le T\le C m z\le C K^p/r=o(1)\) deterministically. Multiply the first moment (4) by that sup bound to get the second claim. In the complementary range \(\log r\le(2p+1)\log K\) implies \(K=O(\log m)\) and \(r m z=O((\log m)^p)\). Apply the exponential-moment proof of CP §2 with the *inflated* fugacity \(z'=r z\), with the original \(F_{u,K}\) unchanged. Its quantitative inputs are exactly \(mz'=O(\log^p m)\), \(K=O(\log m)\), \(mz'\mu F=rma(K)=O(1)\): sliding blocks of length \(\lfloor\sqrt m\rfloor\), single positive test norm \(e^{o(m)}\), Gibbs cylinder length \(O(\log m)\), and the conditional small excess \(e^{Jd_m F^+}-1\), where \(d_m=Cmz'/\lfloor\sqrt m\rfloor\) and \(Jd_m=o(1)\). They give \(\int e^{c rT}d\mu_m=O_c(1)\) for every fixed \(c>0\). Since \(r\to\infty\), this implies \(r\int T^2e^{2T}d\mu_m=O(1/r)\). The branches prove (5) along the full regime, not just for \(r\) logarithmic in \(m\).

Choose \(R=\lceil C_R\log(2+K)\rceil\), so \(R=o(K),R=o(m)\) and \(\delta_R=C(1+K)\lambda^{-\alpha(R/2-2)}=o(1)\). The letter \(\lambda>1\) here is the fixed hyperbolic eigenvalue, not the limiting activity \(\lambda_0\). Apply CP §3's true bit-cell decomposition to **nonempty** carry words only. The identically zero displacement in (2) is excluded; its beta modulus ratio is exactly one, never \(1+O(1/N)\) paid against mass 1. No-long-gap nonempty words contribute \(O(e^{Cm-Kv_0m/R})=o(1/r)\) since \(K/R\to\infty\) and \(\log r=o(m)\). Nonground clusters have the gap \(g>0\) and uniform activity upper \(b_K=C e^{-K(\Delta+g/2)}\); the bound \(Cmb_K e^{mb_K}\int e^{e^{\delta_R}T}d\mu_m\) is \(o(1/r)\) by (5) and \(rmb_K\le CK^p e^{-Kg/2}\to0\). The positive mass of all-ground words with at least two clusters is at most \(C\int(e^{\delta_R}T)^2 e^{e^{\delta_R}T}d\mu_m=o(1/r)\): the unique typed schedule injects into a product of site choices, and selecting two foreground sites overcounts all non-singletons. The bound also covers any penalties on those actual words.

The remaining nonempty words consist of exactly one ground type \(u\) at some actual date \(t\). CP §3's strict seam margin makes these words exactly the distinct \(v_{m,t}^u\), all of them true for large \(m\) (each periodic self-copy is \(m\) dates away). Their weights relative to \(\mu_m\) agree with \(w_{u,t}\) within relative \(1+O(1/N+\delta_R)\), using the actual full beta modulus. The total price is \(O((1/N+\delta_R)\int T\,d\mu_m)=o(1/r)\), not \(O(1/N)\) in absolute normalized units. Exact singleton matching plus all rejected mass proves (2) uniformly. Normalize (2) by its one-pulse mass and use (4), the finite type set and exact cyclic invariance to obtain the conditional distribution. Apply the same expansion to a marked mass (weight 1 on zero); its ratio to the full mass has (3), since the denominator is \(1+O(1/r)\). The product log statement follows from the uniform error and the \(O(1/r)\) first-order summand, with total quadratic cost \(O(1/r)\).

In particular, at the exact all-replica center \(mr a(K_{m,r})=1\) and \(K=K_{m,r}+s/\Delta\), the CP Laplace-ratio argument gives \(\lambda_0=e^{-s}\) for each fixed \(s\). Formula (2) does not assert that a single replica has macroscopic leakage in this regime: its unconditional nonzero mass is of order \(1/r\).
