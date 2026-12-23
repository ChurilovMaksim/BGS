# Drifting-offset product mass and arbitrary-shift native two-hop constraints

**BGS-TRACE-1075.**

Only the original \(U_N=e^{iN\tau A_N}M_N\), \(\tau=10^{-80}\), \(N=41^n\), and the native Hamiltonian \(A=A_N\) are used. Set \(q_m=\operatorname{tr}_N U^m\), \(C_m=\operatorname{tr}_N(AU^m A U^{-m})\) and
\[
 P_m=N^{-1}\sum_a\left|\sum_b|A_{ab}|^2 e^{im\theta_b}\right|^2
\]
in any fixed Floquet eigenbasis. Trace and HS norms are normalized. The area classical map \(F\) is in the convention \(U^{-1}\operatorname{Op}_N(a)U\sim\operatorname{Op}_N(a\circ F)\). Use the exact positive torus-Weyl coherent-state coupling \(\Gamma^N_X\) from the dynamical joining note. None of the following presumes microscopic spectral gaps or simplicity.

## 1. Native product mass from logarithmically drifting offsets

For \(|h_N|\le c_\tau\log N\), \(|h_N|\to\infty\), arbitrary signed \(m_N\), and any subsequence with \(t_N=|q_{m_N+h_N}|^2\to t\), every corresponding weak limit of \(\Gamma^N_{U^{m_N}}\) has the positive component \(t\lambda\otimes\lambda\). The remainder is invariant under \(F\times F\) with both marginals \((1-t)\lambda\). This differs from a fixed offset, which forces the actual graph measure rather than product.

The following uniform dephasing observation supplies the cross-term estimate. For fixed smooth tests \(a,c\), \(A_0=\operatorname{Op}_N(a)\), \(C_0=\operatorname{Op}_N(c)\), and \(A_h=\operatorname{Ad}(U)^h A_0\), we have
\[
 \|\Pi_U(C_0A_h-\operatorname{tr}_N(C_0A_h)I)\|_{2,N}
     \ll_{a,c,\tau}(\log N)^{-1/2}
                  \quad(|h|\le c_\tau\log N),                 \tag{1}
\]
where \(\Pi_U\) is orthogonal projection onto the full \(U\)-commutant. This holds also with the product order reversed. To see it, conjugate-average over a logarithmic corridor shorter by a fixed factor. The product and Egorov estimates approximate the finite HS Gram by the classical covariance Gram of \(c(a\circ F^{-h})\) with power-small uniform error. Decompose each factor into mean and centered parts. The separate one-centered components have summable covariance by mixing. The two-centered product has uniform summable covariance: for \(0<d\le |h|\) the earliest of dates \(0,d,|h|,|h|+d\) is a centered variable separated by gap \(d\) from the rest, so exponential Gibbs relative mixing gives \(O(e^{-c d})\), while the product of means is \(O(e^{-2c|h|})\). For \(d>|h|\) use the two word blocks separated by \(d-|h|\), obtaining \(O(e^{-c(d-|h|)})\) for the centered covariance. This two-block estimate follows by approximating the fixed smooth tests by cylinders of radius a fixed fraction of the isolating gap; their uniform error decays exponentially, and the relative mixing error is independent of the two block lengths. The argument applies to conjugate tests and either sign of \(h\) by stationarity. The triangle inequality on the norms of the three centered component averages avoids needing any mixed covariance proof. The average's norm is \(O((\log N)^{-1/2})\), and projecting leaves it unchanged. Only a fixed finite set of smooth tests is needed in each use; for any smooth Fourier mode the logarithmic corridor can be chosen uniformly in its frequency with constants depending on that fixed mode, using a fixed derivative order and the actual Egorov growth exponent. This suffices for dense test families.

Write \(r=m+h\), \(W=U^r=qI+Y\), \(q=q_r\). Then \(U^m=U^{-h}(qI+Y)\) and the graph coupling is the sum of: the term \(|q|^2\Gamma^N_{U^{-h}}\); the positive term \(\Gamma^N_Z\), \(Z=U^{-h}Y\); and two cross terms. For fixed smooth product tests each cross term reduces to dephasing \(C_0 A_h\) or \(A_h C_0\) paired with \(Y\) or \(Y^*\). Equation (1) controls it since \(Y\) is centered and commutes with \(U\), uniformly in \(m\). Anti-Wick may be replaced by fixed Weyl tests before conjugating, at \(o(1)\) cost. The first term tends to \(t\lambda^2\) by logarithmic Egorov and classical mixing at \(|h|\to\infty\). Since \(Z Z^*=Z^*Z=YY^*= (1-|q|^2)I-\bar q Y-q Y^*\), the residual has the claimed marginals by the ordinary fixed-observable dephasing bound, and invariance since \(Z\) commutes with \(U\). This proves the assertion.

Finite fixed-width extensions: select any fixed finite list of distinct signed offsets \(h_i=h_{i,N}\) in the corridor, with \(\max_{i\ne j}|q_{h_i-h_j}|\to0\) (state this hypothesis explicitly). Then all their graph or product charges can be simultaneously extracted in a single coupling. In fact project \(V=U^m\) in normalized HS onto the short powers \(\{U^{-h_i}\}\), obtaining \(V=\sum_i z_i U^{-h_i}+Z\) with \(\operatorname{tr}_N(U^{h_i} Z)=0\), \(z_i=q_{m+h_i}+o(1)\) and bounded operator norm of \(Z\). Mixed retained terms are \(\operatorname{tr}_N(C_0 A_{h_j}U^{h_j-h_i})=o(1)\) by (1) and the assumed short trace. Cross terms against the residual vanish because \(Z^*U^{-h_i}\) commutes with \(U\) and has exactly zero trace, allowing (1) again. The diagonal terms tend to the appropriate fixed graph or product, after extracting subsequences to separate bounded from drifting offsets. The positive residual has invariant area marginals of its remaining mass: \(Z^*Z,ZZ^*\) commute with \(U\) and have uniformly bounded HS, so fixed-test dephasing separates their trace. No multiple-offset statement without the Gram condition is needed.

In particular for one drifting offset (without any Gram condition) and \(c_{\min}=-c_0+D_{\rm dyn}^2/2\),
\[
 (1-t)c_{\min}\le\lim C_{m_N}\le (1-t)c_0
\]
on subsequences along which the echo converges. This is native but does not estimate an offset \(h\) of order \(N\) without additional information.

## 2. Exact arbitrary-shift signed and positive weighted comparison

At any signed integers \(h,m\), take \(r=m+h\), \(q=q_r\), \(t=|q|^2\), \(Y=U^r-qI\) and
\(\epsilon_N=\|\Pi_U(A^2-c_0I)\|_{2,N}\), where \(c_0=\operatorname{tr}_N A^2\) is the exact native constant at sufficiently large \(N\). Then
\[
 \boxed{\quad |C_m-t C_h|
           \le c_0(1-t)+2\sqrt{t(1-t)}(\sqrt{P_h}+\epsilon_N)\quad .} \tag{2}
\]
Indeed \(C_m=\operatorname{tr}_N(A_h(qI+Y) A(\bar q I+Y^*))\) with \(A_h=U^h A U^{-h}\). The cross term \(2\Re(\bar q\operatorname{tr}_N(A_h Y A))\) is bounded by \(2\sqrt{t(1-t)P_h}\), since \(\operatorname{diag}(A A_h)_{aa}=e^{-ih\theta_a}\sum_b |A_{ab}|^2e^{ih\theta_b}\), and \(Y\) is diagonal of normalized HS norm \(\sqrt{1-t}\). The residual by HS Cauchy has modulus at most \(\operatorname{tr}_N(A^2YY^*)\): the two squared norms are \(\operatorname{tr}_N(A_h^2 YY^*)\) and \(\operatorname{tr}_N(A^2Y^*Y)\), equal by normality and actual commutation. The exact formula for \(YY^*\) controls this by \(c_0(1-t)+2\sqrt{t(1-t)}\epsilon_N\). This proof requires only eigenbasis diagonals, not simple phases.

On the *lower signed side* the residual can be improved from \(-c_0(1-t)\) to \(c_{\min}(1-t)-o_\tau(1)\) uniformly over all \(m,h\) (no corridor), by applying the residual joining argument to \(Z=U^{-h}Y\). It commutes with \(U\), its norm is bounded, and its marginals tend to the mass times area by the same exact \(YY^*\) identity. Along any subsequence it has an actual invariant residual joining, so its Hamiltonian pairing is bounded below by the dynamical transport cost.

There is also a no-sign two-hop norm refinement:
\[
 \boxed{\quad \sqrt{P_m}\le\sqrt t\,\sqrt{P_h}
   +\left[c_0^2(1-t)+2(c_0+\|A\|^2)\epsilon_N\sqrt{1-t}\right]^{1/2}
            \quad .}                                         \tag{3}
\]
In each row, use \(U^m=q U^{-h}+U^{-h}Y\) and Minkowski in the row norm. The weighted row Cauchy remainder squared is at most \(N^{-1}\sum_{a,b} s_a w_{ab}|Y_{bb}|^2\), where \(w_{ab}=|A_{ab}|^2\), \(s_a=\sum_b w_{ab}\), and \(W=(w_{ab})\) is real symmetric. Write \(s=c_0\mathbf1+\delta\). Then \(Ws=c_0^2\mathbf1+(c_0 I+W)\delta\), \(\|\delta\|_{\ell^2,N}\le\epsilon_N\), \(\|W\|_{\ell^2\to\ell^2}\le\|A\|^2\) by symmetric row sums, and \(\||\operatorname{diag}Y|^2\|_{\ell^2,N}\le2\sqrt{1-t}\). Substitute to get (3).

In particular, at any actual *quiet difference* \(h_N\) with \(P_{h_N}=o(1)\) (which also implies \(C_{h_N}=o(1)\)), a nonzero limiting signed echo or positive two-hop signal at \(m_N\) strictly bounds \(|q_{m_N+h_N}|^2\) away from one, even if \(|h_N|\asymp N\). Quantitatively it gives \(t\le1-\lim P_{m_N}/c_0^2\) when the limit exists, and the sharper one-sided signed alternatives from (2) and the dynamical lower bound. Conversely a coherent \(q_{m+h}\) near one plus a large signal at \(m\) forces a large two-hop signal at the difference. Native density-one quiet difference clocks are known, but the differences between designated early Pell clocks are sparse and have not been proved quiet. No claimed direct decay at a designated early Pell clock, no two-hop Heisenberg energy upper, and no solution to the canonical unmarked limit.
