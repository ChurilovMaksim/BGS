# Literal 41-tower character scattering and failure of near oldform intertwining

**BGS-TRACE-1064.**

Use the original zero-character \(U_N=K_NM_N\), \(K_N=e^{iN\tau A_N}\), \(N=41^n\), \(\tau=10^{-80}\). Let \(d=41^j\), with j a fixed nonnegative integer, \(n\ge2j\), \(d|\tau|\le 1/300\), \(D=N/d\), and \(m=N/d^2\). The bare lower oldform embedding is
\[
 (J_jf)(x)=d^{-1/2}{\bf1}_{d\mid x}\,f(x/d\bmod m).
\]
Its ordinary normalization is unitary onto its image. We establish quantitative full one-step transport among all \(d^2\) oldform characters, and obstruction to replacing the literal kick by a lower-dimensional unitary along this natural tower. This does not control spectral spacings.

## 1. Tower characters and exact Weyl block orthogonality

Use periodic modular Weyls \(T_v\), so \(T_uT_v=e_N(\omega(u,v)/2)T_{u+v}\), \(e_N(s)=e^{2\pi is/N}\). The large-label subgroup \(\{T_{D h}:h\in(\mathbb Z/d)^2\}\) is an honest commuting group: \(D^2/N=m\) is integer, which also removes the midpoint cocycle in the periodic convention. Let
\[
 P_\alpha=d^{-2}\sum_{h\bmod d} e_d(-\omega(h,\alpha))T_{Dh}.
\]
They are mutually orthogonal projections of rank m, since the nonidentity Weyls have trace zero. The trivial character \(P_0\) is \(J_jJ_j^*\): invariance under the large position character enforces \(d\mid x\), and invariance under the large translation enforces periodic repetition \(x/d\bmod m\). Bare metaplectic covariance sends \(P_\alpha\) to \(P_{S\alpha}\) (periodic Weyl coordinate convention), and \(M_N J_j=J_j M_m\) after the standard choice of scalar phase. An exact unit phase in the latter identity is immaterial.

For a Weyl label v, \(T_{Dh}T_v=e_d(\omega(h,v))T_vT_{Dh}\), so \(T_vP_\alpha=P_{\alpha+\bar v}T_v\), with the bar denoting reduction modulo d. Moreover
\[
 m^{-1}\operatorname{Tr}(P_\alpha T_v^*T_wP_\alpha)=0
 \quad\text{unless }w-v\in D(\mathbb Z/N)^2 ,
\]
by expanding the character projector and using Weyl orthogonality. When v=w the value is 1. We only apply this to labels in the central square \(\|v\|_\infty<D/3\), where the surviving congruence forces equality, so no alias cross terms remain.

## 2. Exponential no-alias tail and the literal block matrix

Expand \(K_N=\sum_v\kappa_v T_v\) in the centered Weyl square. The actual finite generator has label support \(\|v\|_\infty\le9\), and \(\|A_N\|_{\rm op}\le2\). By the literal Taylor series and the support of \(A_N^r\),
\[
 \left(\sum_{\|v\|_\infty\ge D/3}|\kappa_v|^2\right)^{1/2}
 \le \sum_{r\ge\lceil D/27\rceil}\frac{(2N|\tau|)^r}{r!}
 \le C e^{-cD}.
 \tag{1}
\]
Indeed a residue outside the square cannot be reached by any lift of a sum of r labels with \(9r<D/3\), and normalized HS of each power is at most \(2^r\). Finally \(2N|\tau|\le D/150\), so the ratio bound and \(r!\ge(r/e)^r\) give the last estimate, uniformly in the stated d range. No WKB tail estimate is needed.

Normalize a block HS norm by \(m^{-1/2}\). For each \(\alpha,\beta\), the retained finite block has squared norm exactly the sum of \(|\kappa_v|^2\) over the relevant coset \(\bar v=\beta-S\alpha\), since the individual partial Weyls in §1 are orthogonal. The operator-tail contribution to this norm is at most \(\sqrt{N/m}\,Ce^{-cD}=Cd e^{-cD}\), and adding back the dropped coset mass affects only a smaller squared error. Thus
\[
 \frac1m\|P_\beta U_N P_\alpha\|_{\rm HS}^2
  =\sum_{v\equiv\beta-S\alpha\ (d)}|\kappa_v|^2
       +O(d e^{-cD}).                                        \tag{2}
\]
Apply the independently obtained actual one-kick characteristic bound \(|\chi_N(w)|\le C_\tau(1+\|w\|_{\rm cen})^{-1/21}\), with \(\chi_N\) the symplectic Fourier transform of \(p_v=|\kappa_v|^2\). (The estimate used here is only for the finitely many macroscopic \(w=D h\); qualitative decay of those same coefficients would give the fixed-d conclusion.) Exact finite Fourier inversion modulo d gives
\[
 \sum_{v\equiv r\ (d)}p_v
   = d^{-2}\sum_{h\bmod d} e_d(-\omega(h,r))\chi_N(Dh)
   = d^{-2}+O_\tau(D^{-1/21}),
 \tag{3}
\]
because the norm of every nonzero \(D h\) modulo N is at least D. Equations (2)–(3) give uniform transition among all the actual tower character blocks. For the probability matrix \(m^{-1}\|P_\beta U_N P_\alpha\|_{\rm HS}^2\), both sums are exactly one, by unitarity, and the entrywise difference from the uniform matrix is quantitatively small for fixed d. This describes one actual step, not powers of the classical matrix without inserting projective dephasing.

## 3. Quantitative obstruction to bare oldform renormalization

The oldform retained squared norm satisfies \(m^{-1}\|J_j^*U_NJ_j\|_{\rm HS}^2=d^{-2}+o(1)\). Hence for **every** lower-dimensional unitary \(V_m\)
\[
 \|U_NJ_j-J_jV_m\|_{2,m}^2
   =2-2\Re \operatorname{tr}_m(V_m^*J_j^*U_NJ_j)
   \ge 2-2/d-o(1).
\]
Even allowing a general lower-dimensional matrix gives a squared error at least \(1-d^{-2}-o(1)\) through the component perpendicular to \(\operatorname{Ran}J_j\). Thus the exact bare \(M_NJ_j=J_jM_m\) cannot be promoted to an approximate literal renormalization intertwiner on any of these natural rungs, even in normalized HS. At \(d=41\) this already gives order-one errors. Also, if an orthonormal family of exact or approximate physical eigenvectors satisfies \(\|(I-P_0)\psi_a\|\le\varepsilon\) and \(\|(U_N-\lambda_a)\psi_a\|\le\delta\), its cardinality is at most
\[
 \frac{m(d^{-2}+o(1))}{(1-2\varepsilon-\delta)_+^2}
\]
when the denominator is positive: \(\|P_0U_NP_0\psi_a\|\ge1-2\varepsilon-\delta\) and sum over a. Neither statement excludes crowded spectral phases in unlocalized vectors. Uniform classical block probabilities do not replace the actual coherent amplitude returns.

Prior source check: the oldform tower and exact Weyl compression are known for other prime towers, and Cartan prefix Bessel/relative scattering concerns selected return blocks on the 41 tower, not this full literal physical one-kick character transition. Targeted searches did not locate this full-block result or the resulting normalized-HS nonintertwining for actual \(U_N\). No external priority, higher-time Markov property, or microscopic spectral conclusion is asserted.

## 4. Growing depths and exact coarse average

The character-averaged whole transition profile has an exact identity without any no-alias assumption:
\[
 \frac1{d^2}\sum_\alpha \frac1m\|P_{S\alpha+r}U_NP_\alpha\|_{\rm HS}^2
   = \sum_{v\equiv r\ (d)}|\kappa_v|^2 .
 \tag{4}
\]
Indeed within any block cross terms survive only for \(v-w=D h\); their projector trace is an \(\alpha\)-independent unit phase times the character at h of \(S\alpha\). The average over \(\alpha\) kills every nonidentity h. The equality applies to arbitrary \(d=41^j\le\sqrt N\) and is about the indicated residual \(r\), not the true diagonal \(P_\alpha\)-to-itself average.

For an individual block at growing depths, truncate to the central region \(\|v\|_\infty\le 100|\tau|N\). The same Taylor proof as (1) gives normalized HS tail \(O(e^{-c_\tau N})\). In each surviving alias class modulo D there are at most \((1+200|\tau|d)^2\) retained labels. Cauchy in that alias class, orthogonality between classes, and the block error \(O(d e^{-c_\tau N})\) yield
\[
 \frac1m\|P_\beta U_NP_\alpha\|_{\rm HS}^2
 \le (1+200|\tau|d)^2
 \left[d^{-2}+C_\tau N^{-1/21}\right]+O_\tau(d e^{-c_\tau N}).
 \tag{5}
\]
For the improved absolute coset error used here, sum the native characteristic bound as
\(d^{-2}\sum_{h\ne0}(1+D\|h\|_{\rm cen})^{-1/21}
 \lesssim D^{-1/21}d^{-1/21}=N^{-1/21}\);
the sum over \(h\) is a two-dimensional lattice sum, not a worst-frequency bound. This applies for d growing in the tower as long as \(d\le\sqrt N\). In particular if \(d\to\infty\) but \(d\le N^{1/42-\eta}\) for fixed \(\eta>0\), every block retention is at most \(40000\tau^2+o(1)\). The oldform squared normalized HS distance to **any** lower unitary is therefore at least \(2-400|\tau|-o(1)\) on these genuinely growing-rung reductions, where the lower dimension is \(N/d^2\). This conclusion is independent of the exact metaplectic phase and has no implication for a different, non-canonical spectral embedding.

## 5. True diagonal retention and individual block bounds to growing depth

Use the previously established [complete one-kick Weyl matrix](physical_full_deck_weyl_matrix_20261208.md), Theorem 1, rather than a new oscillatory integral. Put a=Dh, b=Dk. By trace cyclicity, up to scalar Weyl phases,
tr_N(K* T_a K T_b*) = tr_N(T_a K T_b* K*) = T_{−a,−b}.
Here the complete-deck matrix on the right uses the Weyl convention of the cited theorem; the absolute bound is independent of the scalar convention. Thus every nontrivial pair has absolute value at most C_tau (1+D||h||_cen+D||k||_cen)^(-1/21).

The true diagonal retention is obtained from the single exact character twirl of (commuting) periodic projectors:
N^(-1) sum_alpha ||P_alpha U P_alpha||_HS² = d^(-2) sum_{h mod d} tr_N(K* T_{Dh} K T_{S Dh}*).
The (0,0) term is 1, and the lattice sum of the remaining pointwise bounds divided by d² is O_tau(N^(-1/21)), since D=N/d and d^(-2) sum_{h≠0} ||h||_cen^(-1/21) ≤ C d^(-1/21). This proves true diagonal retention d^(-2)+O_tau(N^(-1/21)) up to d≤sqrt N. Independently expanding both character projectors gives N^(-1)Tr(P_beta U P_alpha U*)=d^(-4)+O_tau(N^(-1/21)): the double sum over h,k in dimension four has the same averaged bound, and conjugation by M permutes the modular frequencies. As m=N/d², individual retention is d^(-2)+O_tau(d² N^(-1/21)), relatively uniform when d≤N^(1/84−eta). This is separate from the exact orbit-averaged coset identity (4).

If an actual orthonormal eigenvector family has ||P_{alpha(a)} psi_a||²≥.9 for some character alpha(a) assigned to each vector, then ||P_alpha U P_alpha psi_a||≥sqrt(.9)−sqrt(.1) by the unitary eigenvalue equation, and summing by character via Bessel bounds the family cardinality by a constant times the diagonal retention sum. For d=41^floor(n/2), d^(-2)≤41/N and the family has at most O_tau(N^(20/21)) vectors. This rules out a positive proportion of eigenstates localized in a single bare tower character. It does not bound phase clustering among vectors delocalized over those characters and it does not license a classical Markov iteration of the coherent blocks.
