# Uniform complete Weyl-coordinate cross Gram of the actual all-Bloch returns

**Registry:** BGS-TRACE-1254.


**Theorem.** Use the literal fixed-map \(U_N=e^{i\tau N A_N}M_N\), \(\tau=10^{-80}\), odd N, and all invariant Bloch twists at period m. The return on a twisted fibre is \(U_{\xi,m}\), and \(D_m\) is the full number of twists. Write \(V_l^\xi=W(-Jl/N)\) restricted to that fibre in the exact midpoint Weyl convention. Let \(\mathcal R_N=\{-(N-1)/2,\ldots,(N-1)/2\}^2\) be one centered representative per Weyl residue. The actual cross Gram
\[
 G_{N,m}(l,k)=D_m^{-1}\sum_{\xi\in\operatorname{Fix}B^m}
       \operatorname{Tr}(V_l^\xi U_{\xi,m})\,
       \overline{\operatorname{Tr}(V_k^\xi U_{\xi,m})},
 \qquad l,k\in\mathcal R_N,
\]
where \(B=S^T\) in the consistent dual twist convention, satisfies
\[
 |G_{N,m}(l,k)-\mathbf 1_{l=k}|
 \le C e^{.1|l-k|_*-.14(m-1)},\qquad
 \|G_{N,m}-I\|_{\mathrm{op}}\le C N^2 e^{.1N-.14(m-1)}.       \tag{1}
\]
Here \(|v|_*=\max(|v_q|,|v_p|/\sqrt2)\), and C is independent of N,m,l,k. In particular the full \(N^2\)-dimensional matrix Gram converges to identity exponentially at every clock \(m\ge N\), uniformly over all Weyl coefficient combinations, including N-dependent combinations. This is an actual uniform matrix-inserted periodic trace result, rather than fixed-dimension mixing with unknown resolvent constants. It is isotropy in the fibrewise canonical global Weyl Hilbert–Schmidt coordinates, not automatically a unitary 1-design in a common algebra trivialization of every fibre. It does not evaluate any one distinguished twist.

## 1. Exact full-twist marked trace as untruncated integer lift

Use the exact plane Bloch character selection and lift of physical_logarithmic_blank_winding_suppression_2026-12-04.md §§1–3, and the audited untruncated all-period extension native_zero_deck_untruncated_all_period_trace_contraction.md. The insertion \(D_{l,k}:X\mapsto V_l X V_k^*\) in the adjoint trace on End gives exactly the product of the two marked traces on each fibre. In the zero-fibre chart transported by the fractional Weyl \(W(z)\), where \(Nz\) ranges over the full invariant twist group, this insertion has the untwisted Weyl monomial and the additional character \(e((l-k)\cdot z)\). This is the same ordinary Weyl translation covariance as each generator mode \(g(x+z)\). The character from a complete kick sequence with net propagated jump \(\nu=\sum_{j=0}^{m-1}A^{m-1-j}u_j\), and starting Weyl representative w, is now
\[
 e((\nu+d+(A^m-I)w)\cdot z),\qquad d=l-k,\ A=S^T .
\]
Indeed the terminal return Weyl contributes \(e(k_{\rm term}\cdot w/N)\) with \(k_{\rm term}=N(S^m-I)z\); the internal kick factors yield \(e(\nu\cdot z)\), and the additional final insertion contributes \(e(d\cdot z)\). A finite closed marked loop requires \(\nu+d+(A^m-I)w\in N\mathbb Z^2\). The normalized full twist average selects its quotient by N to lie in \((A^m-I)\mathbb Z^2\). Thus the unique integer relift of w by an N-multiple makes \(\nu+d+(A^m-I)w=0\) as an exact integer identity. There is now an exact closed integer path, with the single final marked jump d; the endpoint Weyl sign cancels because there is no residual deck shift. Conversely every such integer path gives one selected finite marked loop by its unique residue and relift. No coprimality assumption on N and D_m enters.

On the lifted lattice define \(T_N=e^{\tau G_N}D_A\) exactly as in the audited untruncated proof, with \(G_N(w+u,w)=2N\widehat g_u\sin(\pi\omega(u,w)/N)\) in its fixed sign convention. The final lifted mark \(D_{l,k}\) maps \(e_w\) to a unit-modulus scalar times \(e_{w+d}\), by exact symmetric Weyl multiplication (not reduction modulo N). For d=0 that scalar at w=0 is one, because \(V_l I V_l^*=I\). The finite marked Dyson series is absolutely summable at fixed N,m by unchanged generator norm bound; the extra single Weyl monomial has norm one and introduces no additional infinite expansion. The relift preserves the exact coefficients, including the marked Weyl phase. The weighted bound below proves absolute convergence of the untruncated closed lifted trace. Hence the exact identity is
\[
                    G_{N,m}(l,k)=\operatorname{Tr}_{\mathbb Z^2}(D_{l,k}T_N^m).       \tag{2}
\]
The trace here is the absolutely convergent integer-closed path sum, equivalently that of the weighted nuclear lattice operator below. No replacement of a physical fibre by an approximation is made.

## 2. Sharper universal contraction constant on nonzero lattice labels

Use the same diagonal weight \(Q(w)=e^{-\sigma(|w_u|-|w_s|)}\), \(\sigma=.1\), in the eigenframe \(w=(w_u+w_s,\sqrt2(w_u-w_s))\). The exact cat weight ratio, before the kick, is
\[
 Q(Aw)/Q(w)=e^{-\sigma E(w)},\qquad E(w)=(\lambda-1)|w_u|+(1-\lambda^{-1})|w_s| .
\]
The previous untruncated Dyson majorant at fixed input \(Aw\) has weighted \(\ell^1\) absolute column bound \(e^{1200\tau|Aw|_*}\le e^{7200\tau |w|_*}\). Thus the nonnegative weighted path majorant \(B_N\) for \(QT_NQ^{-1}\) obeys
\[
 \sum_{w'} B_N(w',w)\le e^{-\sigma E(w)+7200\tau|w|_*}.       \tag{3}
\]
There is a stronger lower bound \(E(w)\ge\sqrt2\) for every nonzero integer w. Indeed \(E(w)\ge (1-\lambda^{-1})|w|_*\). If \(|w|_*\ge \sqrt2/(1-\lambda^{-1})=(1+\sqrt2)/\sqrt2\approx1.7072\), this suffices. Otherwise \(|w_q|\le1, |w_p|\le2\). By common sign reversal it suffices to check w_q=0 or 1. For w_q=0, nonzero w_p gives \(E=2|w_p|\ge2\). For w_q=1 and w_p=-1,0,1, the value is \(E=(2+w_p)\sqrt2\) by substituting the two eigencomponents. For w_q=1,w_p=-2, the value is 2; for w_p=2 it is larger than 2. This proves the stated minimum. Since \(\tau=10^{-80}\), (3) then gives nonscalar \(\ell^1\) column norm at most \(\rho=e^{-.14}<1\), and the summable bound \(e^{-.07|w|_*}\) remains valid. More explicitly \(7200\tau |w|_*\le7200\tau E(w)/(1-\lambda^{-1})\), and \((.1-7200\tau/(1-\lambda^{-1}))\sqrt2>.14\). The scalar zero label is isolated exactly, including at every elementary Dyson move.

Consequently \(QT_NQ^{-1}=P_0+R_N\), where \(P_0\) is the scalar coordinate projector, \(\|R_N\|_{\ell^1\to\ell^1}\le\rho\), \(R_NP_0=P_0R_N=0\), and \(\sum_{w\ne0}\|R_N e_w\|_1\le C_0:=\sum_{w\ne0}e^{-.07|w|_*}<\infty\). The stronger majorant taking absolute values before grouping Dyson moves obeys the same inequalities. These are weighted sequence-space matrix statements; no assertion of bounded similarity on unweighted infinite \(\ell^2\) is needed.

## 3. Uniform trace of the full marked product

The lifted weighted mark has the exact bound
\[
 \|QD_{l,k}Q^{-1}\|_{1\to1}\le e^{\sigma |d|_*}
\]
because its single shifted output coefficient has absolute value \(Q(w+d)/Q(w)\le e^{\sigma(|d_u|+|d_s|)}\). The scalar trace contribution is \(\operatorname{Tr}(QD_{l,k}Q^{-1}P_0)=1\) when d=0 and zero otherwise. The complete remaining absolute diagonal sum is at most
\[
 \sum_{w\ne0}\|(QD_{l,k}Q^{-1})R_N^m e_w\|_1
 \le e^{\sigma|d|_*}\rho^{m-1}\sum_{w\ne0}\|R_Ne_w\|_1
 \le C_0 e^{.1|d|_*-.14(m-1)} .
\]
Weights telescope on the entire closed marked path. As the nuclear column summability holds, this proves (2) with the claimed interpretation and the entrywise estimate (1) even with all Dyson multiplicities retained. On centered reps \(|d|_*\le N-1\). The spectral norm of the error matrix is at most \(N^2\) times its maximal entry (by row/column Schur), giving the second estimate. Thus for arbitrary coefficients \(c_l\) the average squared modulus of the corresponding linear combination of marked traces is \((1+O(N^2e^{-.04N}))\sum_l|c_l|^2\) uniformly \(m\ge N\). Replacing the representatives by their negatives merely permutes the covariance; the basis \(\{V_l^\xi/\sqrt N\}\) is orthonormal in the ordinary Hilbert–Schmidt metric on each fibre. The normalized trace Gram is isotropic in these specified global coordinates. It is not asserted that their identification across fibres respects multiplication, so a stronger common-unitary-design claim is not made.

**Boundary.** This complete Weyl coefficient Gram is genuinely uniform and matrix-marked, unlike previously fixed-N marked transfer. However it averages over all \(D_m\) invariant twists. Since \(D_m\sim\lambda^m\), an individual exceptional fibre with energy up to \(N^2\) is compatible with it. It does not evaluate the fixed zero-twist return or its high-clock statistic. The new full uniform operator estimate may be used if a physical finite sampling/frame argument transfers this average to the distinguished fibre.
