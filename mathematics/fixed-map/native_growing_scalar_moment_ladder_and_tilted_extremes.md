# A growing-order, relative scalar moment ladder for every physical compatible return

Keep the genuine \(X_m,V_\xi,y_\xi=N^{-1}\operatorname{Tr}V_\xi,\nu,L,\lambda\) of *A power saving in the complete compatible scalar fourth and higher moments of the literal kicked cat* (source SHA256 8b385907b77fa3b7547cabfed97341004cb2ee78c9918078e0352277d975f989). Here \(N=41^n,\tau=10^{-80}\), \(aN\le m\le bN\), with \(0<a<b<\infty\) fixed, and \(\mathbb E\) is uniform on the full group of genuine compatible twists at this single clock. All constants are for the fixed physical map and corridor. Set
\[
  M_s=\mathbb E |y_\xi|^{2s},\qquad A_s=\mathbb E|\operatorname{Tr}V_\xi|^{2s}=N^{2s}M_s .
\]
They are positive by the exact second moment. There is no Weyl mark or clock average in these observables.

**Theorem.** There are fixed \(c_*,c,D>0\) such that for every sufficiently large \(N\), at every admitted \(m\), simultaneously for all real \(1\le s\le c_*\log\log N\),
\[
 {A_{s+1}\over N^2 A_s}={M_{s+1}\over M_s}
     \le \exp[-c e^{-D s}\log N].                                                    \tag{1}
\]
Moreover under the genuine \(2s\)-power tilt \(d\mathbb P_s=|y|^{2s}d\mathbb P/M_s\),
\[
 \mathbb P_s\{|y_\xi|\ge \exp[-c e^{-Ds}\log N]\}
      \le \exp[-c e^{-Ds}\log N].                                                     \tag{2}
\]
The right sides can be bounded by \(\exp[-c'(\log N)^{3/4}]\) on a possibly shorter fixed positive multiple of \(\log\log N\). For integer orders the proof gives the stronger unweighted tail bound divided by \(M_s\) in (12). In particular there is a power saving in *each adjacent* fixed-order moment ratio, also a genuine increasing-order ratio gain, not just one absolute fourth-moment saving reused at all orders. Iterating (1) multiplies the successive gains. No order comparable to \(N/\log N\), CUE moments, individual zero twist, or single-character BGS assertion follows.

## 1. Emission of the product and convolution law

From the preceding theorem (4),(10), take the same \(R=\lfloor N^\kappa\rfloor\), with uniform error \(R^3\epsilon_N=o(1)\). The actual whole field around any \(\xi\) has approximation \(y_{\xi+u_m(l)}=F_\xi(l)+O(\epsilon_N)\), \(|l|_\infty\le4R\), where \(F_\xi(l)=\int e(l\cdot x) f_\xi(x)\,d\nu(x)\), \(|f_\xi|\le 1\) and \(F_\xi(0)=y_\xi\). For integers \(r\ge1\) let \(\mu_r=\nu^{*r}\) on the structural torus. The sum map from \(r\) independent structural coordinates pushes \(f_\xi(x_1)\cdots f_\xi(x_r)\,\nu^{\otimes r}\) to \(f_{\xi,r}\mu_r\) with \(|f_{\xi,r}|\le1\) by domination. Consequently \(F_\xi(l)^r=\int e(l\cdot x)f_{\xi,r}(x)d\mu_r(x)\). This is an analytical representation of the power of the *same* true scalar, not independent quantum returns. Both normalized original factors have modulus at most one, so
\[
 |y_{\xi+u_m(l)}^r-F_\xi(l)^r|\le r\epsilon_N .                                     \tag{3}
\]
Also \(\widehat\mu_r(k)=\widehat\nu(k)^r\) exactly. TRACE1297 provides a fixed \(k_*\ne0\) and \(z=\int e(k_*\cdot x)d\nu(x)\) with \(0<|z|<1\): strict fixed-map entropy gap rules out Haar, and full support rules out unit modulus. Write \(b_0=-\log|z|>0\), \(a_r=|z|^r\).

## 2. A quantitatively singular cutoff for every convolution power in the range

The point that \(\mu_r\) need not itself have a known Gibbs presentation is important. We construct its cutoff on its original \(r\)-fold product and compare with ordinary Haar on one structural torus. We use only the two fixed Gibbs laws on the single mixing Markov code for \(L\): the geometric law pushing to \(\nu\), and the maximal-entropy law pushing to Haar. The rank-one normalized Hölder transfer bounds and bounded cylinder distortion for these fixed potentials are the inputs proved/used in TRACE1221 §1, TRACE1303 and the fixed Markov coding there. Constants in what follows are for these two single-coordinate laws, **not** dimension-dependent transfer gaps for product potentials.

Here is the required relative separation estimate. For either coding law \(\rho\), any finite block event \(E\) of length \(h\) and future event \(F\) starting \(g\) symbols after its end,
\[
 \rho(E\cap \sigma^{-(h+g)}F)\le (1+C\vartheta^g)\rho(E)\rho(F),\qquad 0<\vartheta<1. \tag{4}
\]
Indeed for a normalized one-sided Hölder transfer \(\mathcal R\), \(\|\mathcal R^h1_E\|_{\rm Höl}\le C\rho(E)\), with constant independent of \(h\). For one cylinder the single allowed predecessor word contributes its potential exponential times the first-symbol admission indicator. Its supremum is at most \(C\rho(E)\) by the Gibbs bound; the variation on common tail prefixes divided by that same bound decays geometrically in the prefix length, by summing the Hölder variations of the \(h\)-step potential backwards from the seam. The first-symbol indicator costs only a constant at the zero-prefix scale. For a union of cylinders sum the bounds. The normalized rank-one gap applied for \(g\) more steps gives a sup error at most \(C\vartheta^g\rho(E)\) about the mean \(\rho(E)\). Integration over \(F\) proves (4), also for finite disjoint blocks of the two-sided stationary law by shifting the initial date. Iteration compares a specified string of \(J\) length-\(h\) blocks with independent block marginals, in upper density, by \((1+C\vartheta^g)^{J-1}\): an intersection of earlier blocks and free gaps is still a union of cylinders on their full span. Thus for \(r\) independent copies any joint block-table event has probability at most \(\exp(Cr\vartheta^g J)\) times its probability under independent columns of blocks (within each column use the ordinary \(r\)-fold marginal). This follows first for individual cylinder assignments and then by summing; it does not assume that the event factors.

Put \(T=\lfloor\log R/(6\log\lambda)\rfloor\). Choose \(u=\lceil C_1(1+r)\rceil,\ g=\lceil C_2(1+r)\rceil\), with fixed large constants. A centered length-\((2u+1)\) cylinder has geometric diameter \(\le C\lambda^{-u}\) by the two-sided linear estimate in the preceding source §3. Choose one representative in each cylinder. The value of \(e(k_*\cdot(x_1+\cdots+x_r))\) changes by at most \(C r\lambda^{-u}\le a_r/64\) under this replacement, and the same is true for the one-coordinate Haar test. Choose \(C_2\) large enough for \(C r\vartheta^g\le c_1 a_r^2\), with \(c_1>0\) small as needed below. Sample at dates \(t_j=j(2u+1+g)\) in \([0,T]\), starting at zero; their count \(J\ge c\log R/(1+r)\) for \(r=O(\log\log N)\). For the underlying torus point define
\[
 Y_r(x)=J^{-1}\sum_j\Re\{(\bar z/|z|)^r e(k_*\cdot L^{t_j}x)\}.                      \tag{5}
\]
Its mean is \(a_r\) under \(\mu_r\) by invariance and independence in the sum map, and zero under Haar. After the cylinder approximation these means and every sampled value incur at most \(a_r/64\). Under independent sampled columns the centered bounded real variables obey the elementary Hoeffding tail \(2e^{-c_2 a_r^2J}\) at threshold \(a_r/6\) (bounded-variable exponential Markov). Applying (4) and taking \(c_1<c_2/2\) gives, with fixed \(d>0\),
\[
 \mu_r\{Y_r<3a_r/4\}+\operatorname{Leb}\{Y_r\ge a_r/2\}
       \le C e^{-q_r},\qquad q_r=d\,e^{-2b_0r}{\log R\over1+r}.                     \tag{6}
\]
The Haar part uses (4) for just one coordinate. This gives a quantitative non-Haar witness under convolution at all admitted orders; no uniform singularity claim for arbitrarily many convolutions is assumed.

Let \(g_r\) be the convolution on the torus of \(1_{\{Y_r\ge a_r/2\}}\) with the normalized nonnegative product Fejér kernel of degree \(R\). Since \({\rm Lip}(Y_r)\le C\lambda^T\le CR^{1/6}\), a cube of radius \(cR^{-1/2}\) around a point with \(Y_r\ge3a_r/4\) lies inside the retained set for all \(r\le c_*\log\log N\) and sufficiently large \(N\). The lost kernel mass is \(O(R^{-1/2})\); \(0\le g_r\le1\). Writing \(g_r=\sum_{l\in Q_R}c_l e(l\cdot x)\) yields
\[
 \int (1-g_r)d\mu_r\le C(e^{-q_r}+R^{-1/2}),\qquad
 \sum_l |c_l|^2\le C e^{-q_r},\qquad \sum_l|c_l|\le CR .                              \tag{7}
\]
Here the small norm uses the Haar measure of the retained set and \(g_r\le1\), not a Fourier concentration property of a nonexistent density \(d\mu_r/dx\).

## 3. Uniform control of large differences

The fixed-law conclusion (10) of 8b385907, from exact homoclinic quasi-invariance TRACE1429 and sparse jump coding, implies for \(1\le t\le \varepsilon_0\log R\) (some fixed small \(\varepsilon_0\))
\[
 \log\!\big(1+\#\{l\in Q_{4R}:|\widehat\nu(l)|>e^{-2t}/8\}\big)
  \le C_3(t+1)\big[1+\log(\log R/(t+1))\big] .                                      \tag{8}
\]
For \(R\) large this is direct from at most \(C(t+1)\) marked positions in \(C'\log R\) and a fixed alphabet; choose \(\varepsilon_0\) small so the binomial bound increases through that range. The fixed additive constants are absorbed by \(t+1\).

Choose \(D=2b_0+6\) (increasing it harmless), and fixed \(\eta>0\) sufficiently small; set \(t_r=\eta e^{-Dr}\log R\). For integers \(1\le r\le 2c_*\log\log N\), choose \(c_*>0\) so small that \(t_r\gg(\log N)^{3/4}\) and \(t_r\le\varepsilon_0\log R\). The following inequalities hold simultaneously, after decreasing \(\eta\) and then enlarging the uniform \(N\) threshold:
\[
 4rt_r+C_3(t_r+1)[1+\log(\log R/(t_r+1))]+10t_r + O(1)\le q_r/2,\qquad
 rt_r\le \tfrac14\log R .                                                           \tag{9}
\]
Indeed \(t_r+1\le2t_r\) and \(\log(\log R/t_r)=Dr+\log(1/\eta)\); after division by \(q_r\) the costs are bounded by a fixed constant times \(\eta(1+\log(1/\eta))(1+r)^2 e^{-(D-2b_0)r}\), uniformly. Both \(q_r\) and \(t_r\) diverge uniformly. The use of a sparse *large spectrum* instead of a uniform Fourier-decay assertion is what permits the increasing-order range.

## 4. Packing the true traces under a high-moment tilt

Let \(E_r=\{\xi:|y_\xi|\ge e^{-t_r}\}\). At such a point the value of the emission at zero has magnitude at least \(e^{-rt_r}\). Equation (7) permits its replacement by the cutoff integral against \(f_{\xi,r}\); (3) and \(\sum|c_l|\le CR\) permit the replacement of all its Fourier components by the actual shifted \(r\)-powers. The error is \(C(e^{-q_r}+R^{-1/2}+rR\epsilon_N)\le e^{-rt_r}/2\) by (9) and \(R^3\epsilon_N=o(1)\). Cauchy therefore gives
\[
 \sum_{l\in Q_R}|y_{\xi+u_m(l)}|^{2r}\ge c\,\exp(q_r-2rt_r)\qquad(\xi\in E_r).        \tag{10}
\]
At any other center pack the labels whose shifted points belong to \(E_r\), with pairwise \(|\widehat{\mu_r}(l-l')|\le e^{-2rt_r}/8\). Their \(f_{\xi,r}\)-Fourier magnitudes exceed \(e^{-rt_r}/2\) by (3). The same Gram inequality as 8b385907 §4 bounds packed cardinality by \(8e^{2rt_r}\). Every other label differs from a packed label by zero or a label with \(|\widehat\nu|>e^{-2t_r}/8^{1/r}\), contained in the set of (8). Thus the number of admitted indices about any center, including repetitions of a twist, is at most
\[
 C \exp\{2rt_r+C_3(t_r+1)[1+\log(\log R/(t_r+1))]\}.                                \tag{11}
\]
Summing (10) over \(E_r\), translating in the genuine finite group and using (11) gives the strong no-normalization-loss conclusion
\[
 \mathbb P(E_r)\le e^{-q_r/2}M_r .                                                    \tag{12}
\]
The constants are absorbed by (9). In particular the \(r\)-tilted probability of \(E_r\) obeys the same exponential bound since \(|y|\le1\). On the complementary set \(|y|^{2r+2}\le e^{-2t_r}|y|^{2r}\). Thus \(M_{r+1}/M_r\le e^{-2t_r}+e^{-q_r/2}\le e^{-t_r}\) throughout the growing integer range.

For real \(s\) take \(r=\lceil s\rceil\). For \(X=|y|^2\in[0,1]\), both \(M_{s+1}/M_s=\mathbb E_s X\) and \(\mathbb P_s(X\ge v)\) at a fixed threshold \(v\) are nondecreasing in \(s\): after reweighting, \(X^{r-s}\) has nonnegative covariance with either increasing test, by integrating the product of their same-sign increments over two independent copies. Hence the integer bounds apply at the weaker threshold \(\exp(-t_r)\); \(t_r\ge c e^{-Ds}\log N\) with a fixed \(c>0\). This proves (1),(2) on the stated interval, including the floor/ceiling buffer.

**Limit of the result.** The indicator in (2) is tested under the true high-moment tilt, not just the unweighted grid, and the denominators are actual preceding moments. Even iterating (1), the quantitative saving supplied per rung is summable as a function of its order; this is not a factorial moment asymptotic and gives no bound on a prescribed point in an exponentially large compatible group. The discriminating mean \(a_r=|z|^r\) explains why (6) does not survive to orders comparable to the single-character interpolation scale. The full fixed-\(\tau\) unmarked canonical statistic remains unresolved.
