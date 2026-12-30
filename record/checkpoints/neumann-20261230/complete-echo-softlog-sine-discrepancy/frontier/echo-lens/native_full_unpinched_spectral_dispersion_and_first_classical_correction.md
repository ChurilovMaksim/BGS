# The full static Planck perturbation: uniform true eigenstate dispersion and the first dynamical correction to its cross-spectrum

Keep the exact full, unprojected \(V=e^{ihH}U\) of 31159233, where \(H\) is the same centered real Gabor field at every step. Write \(\eta=\eta_{h,0}\) for its genuine overlap-weighted spectral displacement measure on the radian circle, and \(\Theta=h^{-2}|1-e^{i\theta}|^2\eta\). Part I controls the marked spectral dispersion from *every predetermined family of original eigenvectors*, even allowing them all different recenterings. Part II recovers the classical periodic-root stability traces from the **first nonconstant annealed correction**, absent in the leading uniform angular response. Neither a large unmarked microscopic crowding bound nor an unweighted Sine limit follows. No projection of \(H\), intermediate measurement, resampled noise or fitted reference spectrum is involved.

## I. Noninfinitesimal true dispersion of every chosen original family

For any orthonormal family \(U\phi_j=e^{i\varphi_j}\phi_j,\ 1\le j\le r\le N\), let \(\nu_j^V\) be the actual spectral probability measure of \(V\) in the *original* state \(\phi_j\). Define the root-mean-square chordal width with independent optimal centers
\[
  D^2={1\over r}\sum_{j=1}^r\inf_{\alpha_j}
    \int|e^{i\theta}-e^{i\alpha_j}|^2\,d\nu_j^V(\theta)
    ={2\over r}\sum_j(1-|\langle\phi_j,e^{ihH}\phi_j\rangle|).
\]
There are absolute \(c,C>0\), uniformly in the chosen true eigenstates, for all large odd \(N\):
\[
 \begin{split}
 {\bf P}(D\le\delta |h|)&\le
      \min\{1,(C\delta)^{c r}+2N e^{-c/h^2}\},\\
 {\bf P}(D\ge K |h|)&\le e^{-c K^2 r}\qquad(K\ge C).
 \end{split}                                                               \tag{1}
\]
In particular at the physical \(h^2=\lambda/N\), fixed positive \(\lambda\), this dispersion has genuine **mesoscopic RMS scale** \(N^{-1/2}\), rather than \(1/N\), even after separately optimizing all the angles. The probability of widths \(\le\delta/N\) is at most \((C\delta/\sqrt{\lambda N})^{cr}+2Ne^{-cN/\lambda}\) if the first term is at most one. These are quadratic marked widths, not a claim that a positive fraction of the probability lies \(N^{-1/2}\) from its center: rare angular tails can supply the width.

To prove this fix any unit vector \(\phi\). For two independent real draws \(X,Y\) from the spectral measure of the *given* Hermitian matrix \(H\) in \(\phi\),
\[
 1-|\langle\phi,e^{ihH}\phi\rangle|^2
       ={\bf E}_{X,Y}(1-\cos[h(X-Y)]).
\]
It is at most \(h^2\operatorname{Var}_\phi H\) for any realization, and at least \(c h^2\operatorname{Var}_\phi H\) if \(|h|\|H\|_{\rm op}\le1/16\) by the elementary two-sided cosine estimate. Here \(\operatorname{Var}_\phi H=\|(I-|\phi\rangle\langle\phi|)H\phi\|^2\). The quantities \(1-|z|^2\) and \(2(1-|z|)\) differ by at most a factor two. Form the single joint real Gaussian vector \(Y_J=((I-P_j)H\phi_j)_j\), with complex entries viewed as real, \(P_j=|\phi_j\rangle\langle\phi_j|\). Its covariance \(\Sigma\) has largest eigenvalue at most one by the true full Hilbert--Schmidt covariance bound \(q_d\le1\) and \(\sum\|(I-P_j)A\phi_j\|^2\le\operatorname{Tr}A^*A\). Its trace is between \(c_0r\) and \(C_0r\) by the two true row mass bounds (5) of 0dbb27fc in any completion of the orthonormal family. This does not require the columns to be independent.

For \(0\le\lambda_\ell(\Sigma)\le1\), concavity gives \(\sum \log(1+2u\lambda_\ell)\ge\operatorname{Tr}\Sigma\,\log(1+2u)\). Thus \({\bf E}e^{-u\|Y_J\|^2}\le(1+2u)^{-c_0r/2}\); taking \(u=\delta^{-2}\) gives \({\bf P}(\|Y_J\|\le C\delta\sqrt r)\le(C'\delta)^{c_0 r}\). Similarly \(-\log(1-\lambda_\ell/2)\le C\lambda_\ell\) gives \({\bf E}e^{\|Y_J\|^2/4}\le e^{Cr}\), hence the upper tail. The uniform Gaussian operator tail \(2Ne^{-c/h^2}\) from 0e062f5b §3 pays for the exceptional event once; no such event is needed for the upper estimate. This proves (1).

## II. The true field probes the actual stability-weighted periodic trace

For \(m\ge1\) let \(G_m=\sum_{F^m x=x}|\det(I-D F^m(x))|^{-1}\) for the actual fixed classical map (an inverse-convention change does not change it). By the established physical weighted periodic theorem (T), \(G_m=1+O(e^{-c m})\). Use ordinary Fourier \(\widehat\mu(m)=\int e^{im\theta}d\mu\). For any fixed integer \(m\ge1\), at the actual \(h=\sqrt{\lambda/N}\), fixed \(\lambda>0\),
\[
 N\,{\bf E}\widehat\Theta(m) \longrightarrow G_m-1-\lambda/16,\qquad
 N({\bf E}\widehat\Theta(0)-1/2) \longrightarrow -1-7\lambda/120.          \tag{2}
\]
This is an annealed correction. The quenched probability limit in 31159233 only asserts \(\Theta\Rightarrow d\theta/(4\pi)\), and does not resolve an order-\(1/N\) bias in a single draw. The negative-frequency limiting coefficients are the conjugates.

For the proof put \(Q=\mathrm{Ad}\,U\) on the true Hilbert--Schmidt Weyl space. For the physical degree-two response
\[
 A_{l,N}={\bf E}\operatorname{tr}_N(H U^l H U^{-l})
     ={1\over N}\operatorname{Tr}_{\rm HS}(\Gamma Q^l),
\]
where \(\Gamma\) is the diagonal covariance multiplier in the normalized Weyls with eigenvalues \(q_d\) (its real Hermitian covariance extends complex-linearly). The equality follows by expanding the real field in its covariance axes; conjugation by \(U\) preserves the Hermitian real form, whose complexification has the same trace. By 0dbb27fc §1 the diagonal multiplier is \(v(d/\sqrt N)-{\bf1}_{d=0}+O(e^{-cN})\) in operator norm for \(v(x)=e^{-2\pi|x|^2}\); even the total unnormalized trace-ideal difference is \(O(N^2e^{-cN})\). Applying the *single-mark* true trace formula (5) in cbf0103e §3 with this fixed Schwartz \(v\), and subtracting the invariant scalar Weyl, gives
\[
 N A_{l,N}=G_l-1+O(e^{C l}/\sqrt N),\qquad 1\le l\le c_1\log N .           \tag{3}
\]
At \(l=0\) instead \(A_{0,N}=\sigma_N^2=1/2-1/N+O(e^{-cN})\). This exact removed scalar is distinct from the nonlinear term in (2).

To make the subprincipal expansion transparent, let \(F_{m,N}(h)={\bf E}\widehat\eta(m)={\bf E}\operatorname{tr}_N\prod_{j=0}^{m-1}e^{ihH_j}\), \(H_j=U^j H U^{-j}\); set \(F_{0,N}=1\), \(F_{-m,N}=\overline{F_{m,N}}\). These functions are even by true Gaussian sign symmetry. The exact quadratic coefficient of \(F_{m,N}\), by the ordered product and trace cyclicity, is
\(-m\sigma_N^2/2-\sum_{l=1}^{m-1}(m-l)A_{l,N}\) (either sign of date difference gives the same real two-field trace). For each fixed \(m\) its fourth coefficient tends to \(7m/240+m(m-1)/32\): the fixed-degree Wick comparison at distinct dates in 31159233 §2 reduces this finite fourth-degree polynomial *exactly in the limit* to the coefficient of order four in \(c(h)^m\), where \(c(h)=1-h^2/4+7h^4/240+O(h^6)\). There is no division of a possibly slow \(o(1)\) fixed-strength result. The sixth derivative of the finite product has expected normalized trace bounded by \(C(1+m)^6\) for all real \(h\) by the ordered derivative formula, unitarity, Schatten Hölder and the uniform sixth absolute trace moment. Taylor's integral remainder and evenness thus give at every fixed \(m\)
\[
 \begin{split}
 F_{m,N}(\sqrt{\lambda/N})
  &=1-{\lambda m\over4N}\\
  &\quad+{1\over N^2}\left[
    {\lambda m\over2}-\lambda\sum_{l=1}^{m-1}(m-l)(G_l-1)
     +\lambda^2\left({7m\over240}+{m(m-1)\over32}\right)\right]
       +o_{m,\lambda}(N^{-2}) .                                             \tag{4}
 \end{split}
\]
At clock one this agrees with the exact native single-potential characteristic function. The finite identity \({\bf E}\widehat\Theta(m)=(2F_{m,N}-F_{m+1,N}-F_{m-1,N})/h^2\) turns (4) into (2). In particular the \(m=1\) nonconstant response recovers the literal \(G_1-1=10\pi\tau+O(10^{13}\tau^2)\) computation of cbf0103e §4 in addition to the universal \(-\lambda/16\).

Consequently as tested against *each trigonometric polynomial*, the first correction \(N({\bf E}\Theta-\tfrac12\,d\theta/(2\pi))\) converges to the explicit signed measure
\[
 \left(\sum_{m\ne0}(G_{|m|}-1)e^{-im\theta}
           -1+{\lambda\over240}\right){d\theta\over2\pi}
                    -{\lambda\over16}\delta_0 .                              \tag{5}
\]
The series is absolutely convergent by the physical weighted periodic result. No uniform total-variation bound or convergence on arbitrary continuous tests of these *signed, amplified differences* is inferred from individual coefficients. There is a legitimate extension to sufficiently rapidly decaying fixed Fourier tests: for \(|m|\le c_2\log N\), (3) bounds \(|N A_{m,N}|\) uniformly on choosing \(c_2>0\) small. Using the exact (31159233 (6)) representation \(D_h^* V^m D_h U^{-m}\), \(D_h=\int_0^1e^{iuhH}H\,du\), its second derivative as a function of real \(h\) under normalized expectation is bounded by \(C(1+|m|)^2\) from the fourth absolute Gaussian moment. Its mean is even, so \(N|{\bf E}\widehat\Theta(m)-A_{m,N}|\le C\lambda(1+|m|)^2\). At all clocks its absolute coefficient is bounded by \({\bf E}\widehat\Theta(0)\le C\). Hence for fixed tests with Fourier coefficients \(O(e^{-b|m|})\), \(b c_2>1\), truncate at \(c_2\log N\), apply dominated convergence in the corridor and bound the discarded amplified tail by \(CN e^{-bc_2\log N}\). This does not reach localized microscopic windows in (5).

**Dependencies and boundaries.** 0dbb27fc for actual row transition/variance (and its full physical covariance); 0e062f5b §3 for the elementary physical operator-norm tail; 31159233 for fixed-date true contractions and fourth field moment (no external Liu input used here); cbf0103e §3 (5) for the genuine single-Schwartz-mark native periodic-root trace, §4 for optional clock-one number; original weighted periodic theorem (T) for the continuous series. No new external scientific contract. Equation (4) is a subleading mean of a two-spectrum matrix overlap at short clocks, not a conclusion for the original unweighted Heisenberg form factor \(V_N\).
