# Conditional single-ray positive transfer from eigenindex-uniform integrability

**Companion to BGS-TRACE-1843.** Conditional positive single-ray per parity transfer, assuming native eigenindex UI; no claimed UI or canonical limit.

Assume only for this corollary the following positive microscopic **input** at the literal pin. For the actual eigenangles $\varphi_a$ of $U_N$, let
$$ L_{N,a}=\sum_{b=1}^N(1+N^2\operatorname{dist}(\varphi_a-\varphi_b,2\pi\mathbb Z)^2)^{-1}. $$
Require uniform integrability of these nonnegative numbers under uniform eigenindex: $\lim_{A\to\infty}\sup_N N^{-1}\sum_{L_{N,a}>A}L_{N,a}=0$. This is an averaged local-occupation condition, not an independence or CUE hypothesis; a uniform bound on their $(1+\epsilon)$ moments suffices. It is not established by the recentered interpolation or by macroscopic diagonal quantum ergodicity.

For parity $p$, set $V_{N,p}=\sum_{m\in I_N,p} w(m/N)|\operatorname{tr}_N U^m|^2$ and $H_{N,j,p}=\sum_{m\in I_N,p}w(m/N)|\operatorname{tr}_N T_{j,m}|^2$. Both are nonnegative, and $V_N=V_{N,e}+V_{N,o}$. For each fixed $j\ne0$ the endpoint alignment and this input imply
$$ H_{N,j,p}=|\kappa_{j,p}|^2 V_{N,p}+o(1). $$
In particular one actual nonzero marked ray per parity suffices as a **positive** canonical test under the input:
$$ V_N=H_{N,1,e}/|\kappa_{1,e}|^2+H_{N,1,o}/|\kappa_{1,o}|^2+o(1). $$
The two denominators at label $j=1$ are nonzero: $|H_p(x)|<1000\tau$ implies $\operatorname{Re}\kappa_{1,p}\ge\cos(1000\tau)>0$ at the literal coupling. No nonvanishing assertion for unbounded mark labels is required. No CUE limit for any of the quantities in these equations is claimed.

**Proof.** Two discrete summations by parts and the bounded variation of $w'$ give $|\sum_{m\in\mathbb Z} w(m/N)e^{imt}|\le C N/(1+N^2\operatorname{dist}(t,2\pi\mathbb Z)^2)$: near zero use the trivial $O(N)$ bound, and away from zero use $\sum_m|\Delta^2 w(m/N)|=O(N^{-1})$. For arbitrary diagonal coefficients $d_a$ this yields
$$ N^{-2}\sum_{m\in\mathbb Z}w(m/N)\Big|\sum_a d_a e^{im\varphi_a}\Big|^2\le \frac C N\sum_a |d_a|^2 L_{N,a}. $$
Expand the square and compare $|d_a d_b|$ to $(|d_a|^2+|d_b|^2)/2$. The full band bounds the parity subband by positivity; it is important *not* to apply the full-band Fourier kernel to a parity-filtered sum, which has an antipodal alias. Choosing $d_a=1$ gives $V_N=O(1)$. Choose $d_a=\langle\psi_a,K_{N,j,p}\psi_a\rangle-\kappa_{j,p}$. They are bounded by two and have normalized mean square $o(1)$ by native diagonal QE. For fixed $A$ the right side from $L_{N,a}\le A$ tends to zero; its complementary part is at most $4C N^{-1}\sum_{L_{N,a}>A} L_{N,a}$. Let $A\to\infty$. The compensated endpoint approximation has exponentially small uniform normalized error in $I_N$, whose weighted band norm vanishes. The two band vectors $\sqrt w\operatorname{tr}_N T_{j,m}$ and $\sqrt w\kappa_{j,p}\operatorname{tr}_N U^m$ thus differ by $o(1)$ in $\ell^2$. The latter has bounded norm since $V_N=O(1)$, proving the displayed conclusions. A shifted integer clock has uniformly bounded $L_{N,a}$ but zero canonical band in this support; the stated positive input alone therefore has no universal CUE consequence.
