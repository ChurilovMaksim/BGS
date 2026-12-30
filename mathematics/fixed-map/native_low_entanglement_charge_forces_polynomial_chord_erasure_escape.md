# Small chord covers force entanglement in every approximately charged native operator

Work on the literal \(41^n\) tower of 2af4bb07. For a nonzero matrix \(X\) normalize \(\|X\|_2^2=\mathrm{Tr}X^*X=1\); put \(\sigma_X=XX^*\), let \(p_i\) be its eigenvalues in decreasing order, and set
\[
 P_X(d)={|\mathrm{Tr}(W_d^*X)|^2\over N},\quad
 S_X=-\sum_i p_i\log p_i,\quad r_{\epsilon}(X)=\min\{r:\sum_{i>r}p_i\le\epsilon\}.
\]
Thus \(P_X\) is the true unmeasured Weyl chord probability, \(S_X\) is the bipartite entropy of the vectorized physical operator, and \(r_\epsilon\) is its squared-HS smooth rank. Write \(\rho=\max(N^{-1/2},R/N)\). There are fixed tiny \(\epsilon_0,c,\alpha,a>0\) such that at \(0\le R\le aN\) the following hold.

* If the **one-body** marginal obeys \(\|U_N\sigma_X U_N^*-\sigma_X\|_1\le c_1/\log N\), then every union \(S\) of \(M\ge1\) arbitrary radius-\(R\) label balls satisfies \(P_X(S^c)\ge c\) whenever
\[
 r_{\epsilon_0}(X)(M+1)\le\rho^{-\alpha}.                         \tag{1}
\]
In particular, one may impose the sufficiently small entropy budget \(S_X+\log(M+1)\le c'\log(1/\rho)\), with a possibly smaller fixed \(c'>0\), in place of (1). The marginal assumption is automatic for every normalized matrix in a **genuine adjoint phase arc of radius \(c_2/\log N\)**, or any HS quasimode \(\|QX-e^{i\theta}X\|_2\le c_2/\log N\). The theorem controls all coherent combinations in an admitted arc that obey the indicated rank/entropy budget, not only individual matrix units. The same holds with the right marginal by adjointing and reflecting all centers.
* For **any** \(X\), any translated interval of \(L=\lceil C_1\log N\rceil\) dates, \(X_j=Q^{t+j}X,\ 1\le j\le L\), and arbitrary moving libraries \(S_j\) with at most \(M\) balls each, one has
\[
 L^{-1}\sum_{j=1}^L P_{X_j}(S_j^c)\ge c
 \quad\text{if}\quad L\,r_{\epsilon_0}(X)(M+1)\le\rho^{-\alpha}.   \tag{2}
\]
Centers and libraries may depend on the states and on the whole path. Again an entropy budget \(S_X+\log L+\log(M+1)\le c'\log(1/\rho)\) suffices.
* Contrapositively, a traceless or nontraceless true charge quasimode whose chord mass lies at least \(1-c/2\) in \(M\) such balls has \(S_X\ge c'\log(1/\rho)-\log(M+1)\) after adjusting constants, and a quantitative tail beyond the corresponding rank cutoff. At \(R=N^{1-\gamma}\), fixed \(0<\gamma<1/2\), this can force an extensive-in-\(\log N\) amount of operator entanglement. Full-rank unitaries are not excluded by the rank guard. Neither true eigenangle crowding nor a BGS law is implied.

## Choi measurements recover the genuine smoothed chord law

Let \(P_x^g=|W_xg_N\rangle\langle W_xg_N|\) be the actual rank-one coherent projectors. For normalized \(X\) the joint positive Gabor law
\[
 {\cal A}_X(x,y)=N^{-2}|\langle W_x g_N,XW_y g_N\rangle|^2
\]
is the product coherent measurement of the normalized pure vectorized matrix (conjugate the second frame). Its two marginals are the actual discrete Husimis of \(XX^*\) and \(X^*X\), since \(\sum P_x^g=NI\). These marginals **need not be independent**. However the exact distribution of the difference \(x-y\) is \(P_X*\kappa_g\), where \(\kappa_g=\nu_{g,g}\) has the true Gaussian tail in 2af4bb07. Indeed with \(\chi_k(d)\) defined by \(W_dW_kW_d^*=\chi_k(d)W_k\), finite Weyl orthogonality gives \(N^{-1}\sum_x\overline{\chi_k(x)}P_x^g=\overline{m_g(k)}W_k\), \(m_g(k)=\langle g,W_k g\rangle\). The Fourier moment of the difference is therefore
\[
 |m_g(k)|^2\,\operatorname{Tr}(X^*W_kXW_k^*).
\]
Since \(\chi_d(k)=\overline{\chi_k(d)}\), expanding \(X\) in the normalized Weyls shows that the second factor is \(\widehat P_X(k)\); the first is \(\widehat\kappa_g(k)\). This proves the claimed finite law. Replacing it by a product of the two Husimis could erase real entanglement and is not done.

## The entropy cost of the other shore is small for genuinely or approximately low rank

Consider a classical variable \(W\) drawn from the soft forward \(q\)-word law conditional on the left outcome \(x\), using one fixed translated partition in 2af4bb07. If the matrix has rank at most \(r\), then
\[
 I(W:y)\le\log r .                                                   \tag{3}
\]
Here is an elementary finite proof avoiding an external quantum information theorem. At any positive-probability right outcome \(y\), the conditional left state is the unit vector proportional to \(XW_y g_N\), in \(E=\mathrm{ran}(X)\). Its projector is dominated by \(P_E\); hence its whole conditional soft-word law is pointwise bounded by \(r\) times the word law \(u\) of the reference density \(P_E/r\), because the left measurement and the stochastic draw of \(W\) both preserve positive order. Thus \(D(\Pr(W|y)\|u)\le\log r\), where \(D\) is ordinary finite relative entropy. The identity
\(\sum_y p_yD(p_{W|y}\|u)=I(W:y)+D(p_W\|u)\), with \(D\ge0\) by the scalar log inequality, proves (3). Null outcomes need not be conditioned on.

For general \(X\), Schmidt truncation to rank \(r=r_{\epsilon_0}(X)\), followed by renormalization, gives a unit \(X'\) with \(|\langle X,X'\rangle_{\rm HS}|^2\ge1-\epsilon_0\). The corresponding normalized pure Choi states have half trace distance \(\le\sqrt{\epsilon_0}=\zeta\). Therefore the joint probability laws of \((W,y)\) have TV distance at most \(\zeta\) under the exact product measurement and the same subsequent classical word sampling. Conditional entropy continuity here depends only on the alphabet \(K^q\) of \(W\), **not** the \(N^2\) possible values of \(y\): if two laws on \((W,Y)\) are TV distance \(d\), decompose them as \((1-d)p_0+dp_1\), \((1-d)p_0+dp_2\) by their pointwise common part. Entropy conditional on \(Y\) lies between the mixture of the conditional entropies and that mixture plus \(h_2(d)\), by revealing versus forgetting a binary component index. Since each conditional entropy lies in \([0,q\log K]\), the two conditional entropies differ by at most \(d q\log K+h_2(d)\). The same holds for unconditional \(H(W)\). Thus
\[
 I(W:y)\le \log r +2h_2(\zeta)+2\zeta q\log K                     \tag{4}
\]
for a sufficiently small fixed \(\zeta\), and the approximating \(X'\) need not obey any invariance hypothesis.

## Decoding a soft word using the right measurement and one integer

Treat the stationary case as one date, and the moving case by choosing a uniformly random date \(J\in\{1,\ldots,L\}\) before the true joint measurement. The left marginal is the Husimi of the admitted density (single \(\sigma_X\)), or of \(L^{-1}\sum_jQ^{t+j}\sigma_X\), whose one-step trace defect is at most \(2/L\). Choose \(C_1\) large so 2af4bb07 (E) applies in both cases. As there, use \(q=\lfloor\kappa\log(1/\rho)\rfloor\) and a fixed library of \(K\)-letter grids; choose a grid with mean enlarged boundary-hit mass \(p_*\) as small as needed, and let \(W\) be its soft word. Its entropy is at least \(bq\). In the moving case, revealing the date costs at most \(\log L\), and the conditional mutual information between \(W\) and \(y\) given that date is bounded by the same (4): each \(X_j\) has unchanged singular values. Thus \(I(W:y,J)\) costs at most \(\log L\) plus the right side of (4). In the single-date case set \(L=1\) in this information accounting.

Write \(\delta\) for the mean chord mass exterior to the chosen libraries. By the exact difference-law identity and the Gaussian-tail estimate, except on probability at most \(\delta+p_*\), the left point lies in the translate by \(y\) of one of the \(M\) date-dependent balls, enlarged by \(D\sqrt N\) for fixed sufficiently large \(D\). Conditional on \((y,J)\), store the covering-ball index or an uncovered symbol, at cost at most \(\log(M+1)\). The hard orbit itinerary of the resulting **translated** center predicts the soft word on the covered event away from the boundary. The normalized enlargement is at most \((1+D)\rho\); the reduced \(q\) and small \(a\) as in 2af4bb07 guarantee its orbit images remain inside the fixed prediction margin. The averaged one-letter error is at most \(\delta+2p_*\), since the unconditional left marginal for the selected grid supplies the second boundary error. Fano's elementary error bound, followed by concavity on the small-error range, yields, if \(\delta\le p_*\),
\[
 bq\le H(W)\le \log L+\log r+\log(M+1)+
     2h_2(\zeta)+2\zeta q\log K+
     q[h_2(3p_*)+3p_*\log(K-1)] .
\]
First choose the fixed partition translation/boundary budget and \(\zeta\) small relative to \(b,K\), then decrease \(\alpha>0\) and \(a>0\) so the information bound contradicts \(bq\) under (1) or (2), even after the floor in \(q\). This proves the two asserted fixed positive leakage bounds. The rate \(b\) from 2af4bb07 remains fixed while these boundary budgets are chosen. For the von Neumann entropy formulation, remove all weights \(p_i<e^{-S_X/\epsilon_0}\); their total is \(\le\epsilon_0\) by Markov's inequality for \(-\log p_i\), and at most \(e^{S_X/\epsilon_0}\) weights remain. At \(S_X=0\) the state is already rank one. Thus \(\log r_{\epsilon_0}\le S_X/\epsilon_0\), proving the entropy versions with adjusted constants.

Finally, \(\|Q\sigma_X-\sigma_X\|_1\le2\|QX-e^{i\theta}X\|_2\) by the mixed Schatten inequality and unit HS norm, and the spectral theorem gives the same RHS bound (up to factor two) for every vector in the stipulated genuine adjoint arc. This justifies applying a one-body marginal entropy theorem to a genuinely coherent adjoint charge. The argument does **not** identify \(X\) with a classical phase density. The elementary mutual-information bound is a tool; the new assertion is its physical consequence for true operator chord localization. Direct source: definitive native entropy/finite Gaussian construction 2af4bb07, with its TRACE1109 dependency.
