# Finite-shift phase coherence in attainable native semiclassical joinings

**BGS-TRACE-1071.**

Use the original fixed-\(\tau\) map and the normalized positive coherent-state coupling \(\Gamma^N_X\) of an operator \(X\) from §1 of the dynamical joining note. Choose the convention \(U_N^*\operatorname{Op}_N(a)U_N=\operatorname{Op}_N(a\circ F)+o(1)\) for fixed smooth tests in operator norm. Put \(c_j=\int g(F^j x)g(x)d\lambda(x)\), \(c_{\min}=-c_0+D_{\rm dyn}^2/2\). Dimensions are \(N=41^n\); clocks \(m_N\) are arbitrary signed integers.

Pass to any subsequence on which \(\Gamma^N_{U_N^{m_N}}\to\Pi\) and
\[
 q_{m_N+h}=\operatorname{tr}_N U_N^{m_N+h}\longrightarrow a_h
 \qquad(h\in\mathbb Z).
\]
Such further subsequences always exist by compactness, including simultaneous extraction over countably many \(h\). For each \(h\) let \(\Delta_h=(F^{-h},\operatorname{id})_*\lambda\), a measure on the actual classical propagation graph. Then
\[
       \Pi=\sum_{h\in\mathbb Z}|a_h|^2\Delta_h+(1-S)\Pi_{\rm rem},
       \quad S=\sum_{h\in\mathbb Z}|a_h|^2\le1,\quad
          \Pi_{\rm rem}\in J(F,\lambda)\ \text{if }S<1.          \tag{1}
\]
In particular all fixed-offset Hamiltonian echoes of the same original clock lie, along this subsequence, in the jointly represented family
\[
       C_{m_N+j}\ \longrightarrow\
       \sum_h |a_h|^2 c_{j-h}
               +(1-S)\int g(F^j x)g(y)\,d\Pi_{\rm rem}(x,y).
                                                                  \tag{2}
\]
The remainder term divided by \(1-S\) lies in \([c_{\min},c_0]\) for every signed \(j\); its actual common joining is the same at all \(j\), not independently chosen. If \(S=1\), every fixed-offset echo is completely determined by the scalar profile. Using any one or more measured scalar offsets in (2) gives an all-clock signed constraint, with omitted graph mass absorbed into an invariant remainder. A clock sequence with \(\sum_{h\in H}|q_{m_N+h}|^2\) near one for one fixed finite set \(H\) leaves little room for an off-graph component. No assertion is made for offsets \(h\asymp N\).

## Proof of graph localization

For \(V=U_N^{m_N+h}\), write \(V=qI+Y\). The exact trace pairing for two smooth classical tests is the sum of the \(YY^*\) residual pairing, a \(|q|^2\) diagonal pairing up to the fixed product estimate, and two cross terms tending to zero. Indeed each cross term reduces, by cyclicity and product with fixed smooth symbols, to a centered commutant pairing \(\operatorname{tr}_N(\operatorname{Op}_N(ac)Y^{(*)})=o(1)\), uniformly in \(m_N\), by classical ergodic averaging and fixed Egorov. Thus any limit \(\Pi_h\) of the quantum positive coupling of \(V\) dominates \(|a_h|^2\Delta_0\). Its remaining measure is positive. Both marginals of \(\Pi_h\) are exactly area in the limit, because \(V\) is unitary.

At the exact operator level the \(V_h=U_N^h U_N^{m_N}\) pairing differs from that of \(U_N^{m_N}\) only by conjugating the first test by \(U_N^{-h}\) on the left and \(U_N^h\) on the right. Fixed signed Egorov and anti-Wick equivalence therefore give \(\Pi_h=(F^h,\operatorname{id})_*\Pi\); pull back the diagonal component to obtain \(\Pi\ge |a_h|^2\Delta_h\). These distinct graph measures are mutually singular: any intersection corresponds to period \(|h-k|\) for \(F\), whose fixed set has zero area, since the native area dynamics are mixing. For any finite graph collection its dominated submeasures thus sum to a dominated submeasure; increase to the countable collection. Each graph and \(\Pi\) are invariant under \(F\times F\), and each has area marginals. Subtraction gives (1). Equation (2) is the coupling formula with \(g\circ F^j\) and \(g\). The pushforward of \(\Pi_{\rm rem}\) by \((F^j,\operatorname{id})\) remains an invariant area self-joining, giving both ends of the interval via the optimal cost and ordinary Cauchy.

## Extra scalar constraint and limitation

In fact the whole vector \(a_h\) is the Fourier profile of a function \(f\) with \(|f|\le1\) on the phase circle under Haar. Form \(\eta_N=N^{-1}\sum_a e^{im_N\theta_a}\delta_{\theta_a}\). Its total variation is dominated by the unweighted eigenphase measure \(\mu_N\), whose weak limit is Haar from the fixed nonzero short trace bounds. Weak limits of \(\eta_N\) have density \(f\) with \(|f|\le1\) by testing continuous functions and duality. Its Fourier samples are exactly \(a_h\) up to the positive-exponent convention. Parseval gives \(S=\|f\|_{L^2}^2\). If \(S=1\), \(f\) is unimodular. In that case with only finitely many nonzero \(a_h\) it must be a monomial: for two distinct extreme Fourier indices the corresponding largest nonzero difference coefficient in \(|f|^2\) is the product of those two nonzero coefficients, impossible for a constant modulus square. This phase constraint alone is generic and is not the native graph assertion. Neither result controls \(a_0\) for the exact sparse early Pell sequence or estimates the unresolved canonical unmarked energy.
