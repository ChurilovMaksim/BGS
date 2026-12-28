# Deterministic near-critical depolarization in the full ordinary winding box of the native holonomies

Use the literal kicked cat, coupling \(\tau=10^{-80}\), \(N=41^n\), its zero-characteristic unitary \(U\), \(\lambda=3+2\sqrt2\), \(B=L^{-T}\), and \(H=\log\lambda\). Write \(\operatorname{tr}_N=N^{-1}\operatorname{Tr}\), \(\|X\|_{p,N}=(\operatorname{tr}_N|X|^p)^{1/p}\) and \(\|X\|=\|X\|_\infty\). Write \(V_a\) for the canonical ordinary Weyls of the zero fibre, and \(W_l=W_l(0)\) for the *actual* homoclinic holonomy loops of TRACE1253, indexed by all integer windings, not the ordinary Weyls. Put \(Q_R=[-R,R]^2\cap\mathbb Z^2\), \(K=1+10^{-62}\), \(\epsilon_0=10^{-65}\).

**Deterministic depolarizer.** Take any real \(b_N\to\infty\) with \(b_N\le N^C\) for some fixed finite \(C\), and \(R=\lfloor b_N N^K\rfloor\). Use *uniform counting* on the entire unweighted box \(Q_R\), with no choice of subset or optimizer. Uniformly for all physical matrices \(A,D\), including arbitrary \(N\)-dependent ones,
\[
 \left|\mathbb E_l\operatorname{Tr}(AW_l)\overline{\operatorname{Tr}(DW_l)}-\operatorname{tr}_N(AD^*)\right|
 \le C'\Delta_N\|A\|\|D\|,\qquad
 \Delta_N=N^{-\epsilon_0}+\frac{\log(2+b_N)}{\sqrt{b_N}}.                         \tag{1}
\]
In particular the actual channel \(\Phi_R(X)=\mathbb E_l W_l X W_l^*\) satisfies
\[
 \sup_{\|X\|\le1}\|\Phi_R(X)-\operatorname{tr}_N(X)I\|_{1,N}\le C'\Delta_N.          \tag{2}
\]
For any physical unitary \(Z\), the actual average of \(\|[W_l,Z]\|_{2,N}^2\) equals \(2(1-|\operatorname{tr}_N Z|^2)+O(\Delta_N)\), **uniform in \(Z\)**. This includes \(Z=U^m\) simultaneously for every clock. These are operator-norm tests in (1), and an operator-norm to normalized trace-norm channel bound in (2), **not** a Hilbert--Schmidt Gram operator-norm or diamond-norm theorem. In particular substituting \(Z=U^m\) identifies a genuine physical commutator observable with the untreated scalar to the stated absolute error: it does not evaluate that scalar or sum the errors as \(o(1)\) across a Heisenberg band.

**Suppression of almost central windings at the same exponent.** Even for \(R=\lfloor cN^K\rfloor\) with any *fixed* \(c>0\), and all \(s\ge0\),
\[
 \frac{\#\{l\in Q_R:\ \|[W_l,V_{e_1}]\|_{2,N}^2+\|[W_l,V_{e_2}]\|_{2,N}^2\le s^2\}}{|Q_R|}
 \le C_c (s+N^{-1})^2.                                                            \tag{3}
\]
Here the two elementary coordinate labels form the ordinary unimodular Weyl pair. For either one alone, the analogous bound is \(C_c(s+N^{-1})\). This is an upper tail bound on the measure of almost-commuting true loops, not a lower bound for each winding; in particular \(W_0=I\). It sets a genuine upper limit on a uniform superlinear winding centrality horizon.

## 1. Uniform physical contraction marks on compatible packets

Fix a clock \(m\asymp N\). Write \(X_m=\operatorname{Fix} B^m\), \(d_m=|X_m|\), and \(V_{\xi,m}\) for the genuine return on the fibre \(E_\xi\) in the physical common gauge. For \(M=\sum_{a\in\mathcal R_N} m_a V_a\), where \(\mathcal R_N\) are centered lattice representatives, take \(M_\xi=\sum_a m_a V_a^\xi\) in the same canonical coordinate frame used for TRACE1254. In the fractional Weyl chart \(T_\xi\), conjugation back to \(E_0\) multiplies the coefficients by \(e(a\cdot z)\), with \(z=\pm J\xi/N\) up to the fixed coordinate convention. Here \(e(x)=e^{2\pi i x}\). These unimodular multipliers preserve normalized HS norm exactly, but need not preserve operator norm. We use a sharper bound than the crude coefficient sum \(N\|M\|_{2,N}\).

In one direction, with real \(t\) reduced modulo \(N\), the multiplier \(e(at/N)\) on centered residues has the discrete inverse Fourier coefficients
\[
 d_j(t)=N^{-1}\sum_{|k|\le(N-1)/2} e(k(t-j)/N),\qquad
 \sum_{j\bmod N}|d_j(t)|\le C\log(2N).                                            \tag{4}
\]
At an integer \(t\) this is a translated delta; otherwise the geometric sum gives \(|d_j(t)|\le\min(1,C/\operatorname{dist}(t-j,N\mathbb Z))\). Summing over the centered distances proves (4). The multipliers with integer j are implemented by conjugation by ordinary Weyl unitaries (the symplectic coordinate permutation is bijective also for composite \(N\)). Taking the product in the two coordinates and the triangle inequality yields
\[
   \sup_\xi\|M_\xi\|\le C\log^2(2N)\|M\|,\qquad
   \operatorname{tr}_N(M_\xi D_\xi^*)=\operatorname{tr}_N(MD^*).                    \tag{5}
\]
Here charts differ by unitary conjugations and the stated chart may be selected at each point. No trace-norm/HS-to-operator embedding factor is used.

Let \(q=\lfloor\lambda^{m/2}/(100N^K)\rfloor\) and \(\mathcal F_q=E_q\otimes E_q\) be the mass-one product Fejer kernel. Consider
\[\mu_M=d_m^{-1}\sum_{\xi\in X_m}|\operatorname{Tr}(M_\xi V_{\xi,m})|^2\delta_\xi .\]
Then uniformly in every torus center,
\[
    (\mathcal F_q*\mu_M)(x)=\operatorname{tr}_N(MM^*)+O(N^{-\epsilon_0})\|M\|^2.     \tag{6}
\]
Here is why the near-critical scalar input `e97f243a` can be used *simultaneously for all matrices*, not entrywise with an \(N^2\) Schur loss. Its centered-residue Taylor cap is applied at each unmarked step, before Fourier extraction. For a terminal cross mark \(V_a X V_d^*\) and a twist Fourier coefficient \(r\), the native TRACE1254/1255 unique integer relift now has closing source \(a-d+NJr\) in the consistent convention, as the original marked factor supplies both its Weyl difference and its corresponding character. For *all* centered \(a,d\) and all \(|r|_\infty\le q\), the size of this source is \(O(N(1+q))\) in the adapted norm. Thus the same two-step Green argument of `e97f243a` §§1–3, with at most a fixed enlargement of its cutoff time, forces all such selected loops through the **same** \(R_0=C_D\log(2N)\) aperture at the same \(h\ge10^{-63}\log_\lambda N\) central consecutive steps. The mark is only at the terminal seam, not on this central interval. Reinsert the same central projections in the cut physical product on every twist. For every \((a,d)\) the Fourier coefficients in the common box agree exactly with the corresponding cut unprojected ones. By linearity this still holds for the full single mark \(X\mapsto M_\xi X M_\xi^*\). The true-cut errors in both products are estimated after forming that mark, at most \(C_D N^{-D}\sup_\xi\|M_\xi\|^2\). No sum of the exponentially many Fourier errors, or of \(|m_a m_d|\), is taken. In the projected product the scalar component before the mark is exactly the identity projection onto \(I/\sqrt N\) in ordinary HS; its trace against the mark is precisely the constant in (5). For the non-scalar component use the trace norm of the common low-rank middle block estimated in `e97f243a` §§2–3, then the operator norm of the terminal mark, which is \(\|M_\xi\|^2\). Before convolution the remainder is bounded by
\[
   C(1+R_0)^{50}4^{-h}\,\log^4(2N)\,\|M\|^2 .
\]
There is a strict exponent margin \(10^{-63}\log4/H>10^{-65}\). Finally convolve just once with the positive finite-grid kernel of exact normalized mass one. This proves (6) in its stated norm. The same proof works with two different physical marks, or by polarization.

## 2. Transfer to uniform integer windings, with a square in the original coordinates

It suffices to take one even reference period in \([N,2N]\), e.g. \(m=N+1\). For this paragraph write \(j=m/2\), \(P=U^j\), \(c_m=\lambda^{-m/2}/(1-\lambda^{-m})\), and \(G=P_s^B-P_u^B\), the difference of the real spectral projections. The exact centered lift of the dual shift at the middle date is
\[
   v_m(l)=-B^{m/2}(B^m-I)^{-1}l=c_m G l,\qquad d_m=c_m^{-2}.                        \tag{7}
\]
Indeed on the two eigenlines the multipliers are \(+c_m,-c_m\). Let \(\Omega=c_m G[-R,R]^2\) in the small chart around zero, a parallelogram of fixed eccentricity, with characteristic side \(h_*=c_m R\). Because \(R\le N^{K+C}\) and \(m\ge N\), reduction to the torus is injective on the whole parallelogram. Every compatible twist in it is the image of exactly one \(l\in Q_R\): on its small lift the inverse is the integer vector \(-(B^m-I)B^{-m/2}\xi\). Boundary points can be included on all sides. Its normalized counting mass is \((2R+1)^2/d_m\), equal to its area times \(1+O(R^{-1})\), since \(|\det G|=1\).

For clarity the sharp approximation needed in this application is *absolute* uniformly over unit operator-norm marks, even when \(\operatorname{tr}_N(MM^*)\) is small. The bound (6) implies \(\mu_M\)-mass at most \(C q^{-2}\|M\|^2\) for every axis-parallel square of side \(1/q\), by the central positive lobe and covering (constant covers small N). The one-dimensional smoothed-indicator argument in §4 of `e97f243a` then gives, for any axis-parallel square of side \(u\) with \(qu\ge1\),
\[
 \mu_M(S)/u^2=\operatorname{tr}_N(MM^*)+O\!\left(N^{-\epsilon_0}+\frac{\log(2+qu)}{qu}\right)\|M\|^2 .
\]
Indeed the only measure bound used in the endpoint strips is that same upper square mass. Tile the plane around \(\Omega\) by squares of side \(u=\sqrt{h_*/q}\). Take the inside and covering square unions. Their area difference is \(O(h_*u+u^2)\) because the parallelogram has fixed eccentricity. Applying the square estimate before summing and using positivity gives its absolute analogue on \(\Omega\), with error relative to its area \(O(\Delta_N)\|M\|^2\), since \(q h_*\asymp b_N\to\infty\). The same sandwich, or the exact count in (7), applies to uniform probability. For \(R=\lfloor c N^K\rfloor\) with fixed \(c>0\) we use only the upper bound \(\mu_M(\Omega)\le C_c\|M\|^2\,|Q_R|/d_m\) by the small-square covering; no assertion of an exact sharp-box limit at constant inflation is needed.

In this exponentially small chart \(T_\xi^*M_\xi T_\xi=M+O(N|\xi|)\|M\|\) in operator norm by the elementary phase error times \(\sum|m_a|\le N\|M\|_{2,N}\). By the actual midpoint identity TRACE1255 (7),
\[
  T_\xi^* V_{\xi,m} T_\xi=P W_{l,m}(0) U^m P^*,\qquad
  \|W_{l,m}(0)-W_l\|\le C(\tau|l|+|l|^2/N)\lambda^{-m/2}.                         \tag{8}
\]
To read an arbitrary \(A\), take \(M=P U^{-m} A P^*\). Cyclicity makes the trace in (8) equal to \(\operatorname{Tr}(A W_l)\) up to exponentially small error times \(\|A\|\), uniformly for the full polynomial box, even after squaring. Its normalized HS square is that of \(A\). These estimates and the preceding sharp-count comparison give (1) first on the diagonal; scale both nonzero inputs separately to unit operator norm and use the exact complex polarization identity for the mixed version. They also give the fixed-inflation upper bound
\[
 \mathbb E_{l\in Q_{\lfloor cN^K\rfloor}} |\operatorname{Tr}(A W_l)|^2\le C_c\|A\|^2.       \tag{9}
\]

## 3. Channel norm and location of the actual noncentral transition

For contractions \(A,D\), put successively \(M_a=V_a\), \(M'_a=A^* V_a D^*\) in (1) and average the result over the \(N^2\) ordinary Weyl indices. Normalized Weyl Parseval gives, for any \(X,Y\),
\[
 N^{-2}\sum_a\operatorname{Tr}(V_a X)\overline{\operatorname{Tr}(V_a Y)}=\operatorname{tr}_N(XY^*).
\]
By cyclicity the second factor uses \(Y=D^*W_l A^*\); the average left side of (1) is \(\mathbb E_l\operatorname{tr}_N(W_l A W_l^* D)\). The average main term is \(N^{-2}\sum_a\operatorname{tr}_N(V_a D V_a^* A)=\operatorname{tr}_N D\,\operatorname{tr}_N A\) by the exact ordinary Weyl twirl. The error stays \(O(\Delta_N)\) because every source test is a contraction. Dualizing over \(D\) gives (2). For a unitary anchor take \(A=Z,D=Z^*\) and expand the square of its commutator; complex conjugates have the same real part. No factor of \(N\) appears in either application of the normalized trace.

For (3) write \(W_l=\sum_a w_a(l)V_a\), \(w_a(l)=\operatorname{tr}_N(V_a^*W_l)\), so \(\sum_a|w_a(l)|^2=1\). By (9), \(\mathbb E|w_a(l)|^2\le C_c/N^2\) for *every* \(a\). For each elementary generator the exact squared commutator is the expectation in this mass of \(|1-e(\pm a_i/N)|^2\) for the corresponding coordinate. If their sum is \(\le s^2\), at least three quarters of its mass lies in frequencies where the sum of the two squared phase distances is \(\le4s^2\) (at \(s=0\) the support lies in their common zero). For \(0<s<1/4\) these are confined to \(O((1+Ns)^2)\) centered residues by the elementary sine lower bound. On averaging, (9) yields (3); larger \(s\) give the bound after adjusting the absolute factor. The one-coordinate argument uses \(O(N(1+Ns))\) labels. In particular at the radius \(cN^K\), the fraction of loop windings with these two defects tending to zero vanishes, regardless of how slowly the threshold tends to zero.

For comparison, TRACE1313 does prove simultaneous near-centrality on some strictly superlinear box \(|l|\le C_0N^{1+\epsilon}\) for every fixed \(C_0\). Here is a quantitative distinction between its **proved scale** and possible true dynamics. Its proof chooses \(\chi<\kappa<H\), \(1/2-\kappa(1/2+\eta)/H>0\), \(\epsilon<\eta/4\), hence its \(\epsilon<(H-\chi)/(8\chi)\). By TRACE1307's literal pressure jet (and the companion `native_literal_entropy_dimension_deficit.md`),
\[
 H-\chi=\frac{62677248488\pi^2}{64000000}\,\tau^2+e,\qquad |e|<2.5\cdot10^{-184} .
\]
The leading value is approximately \(9.66561949258\cdot10^{-157}\); the strict coarse bounds \(19331<62677248488\pi^2/32000000<19332\), \(H>1.7\) give \((H-\chi)/(8\chi)<10^{-157}\). That upper bound constrains parameters of the *specific lower-corridor proof*, not the optimal radius of actual classicality. Independently, (3) excludes *actual uniform* elementary near-centrality on any entire \(cN^{1+10^{-62}}\) box, while (2) gives quantitative depolarization on any slowly inflated such box. Neither result fixes the intervening exponent or the unmarked canonical \(V_N\).
