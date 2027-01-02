# Full Gaussian geometric covariance spectral law after removing the unmarked identity

**Native companion.** Use the literal full Gaussian Planck mark frame of c23b0ddc and 31839797, with weight \(w(\xi)=e^{-\pi|\xi|^2}\), geometric positive comparator \(D_g\), signed covariance \(R_g=ll^*-D_g\), and exact identity coordinate \(e_0\). As in those sources, all Gaussian aliases/tails can be retained as trace-class products or removed at superpolynomial cost before taking a finite mark grid. Write \(P=I-e_0e_0^*\), \(D_c=P D_g P\), \(R_c=P R_g P\). Use all proportional clocks \(AN\le m\le BN\). Then for every bounded Lipschitz \(g\) with \(g(0)=0\),
\[
 \boxed{
 \begin{split}
 \lim_N N^{-1}\operatorname{Tr}g(D_c)
 &=\int_{\mathbb T^2\times\mathbb R^2}
       \frac{w(\xi)}{S_w(x,\xi)}g(S_w(x,\xi))\,dx\,d\xi,\\
 \lim_N N^{-1}\operatorname{Tr}g(R_c)
 &=\int_{\mathbb T^2\times\mathbb R^2}
       \frac{w(\xi)}{S_w(x,\xi)}g(-S_w(x,\xi))\,dx\,d\xi,
 \end{split}
 }\tag{1}
\]
where \(\widehat F(x,\xi)=(Fx,DF(x)^{-T}\xi)\) and
\[
 S_w(x,\xi)=\sum_{j\in\mathbb Z} e^{-\pi|\mathrm{pr}_{\xi}\widehat F^j(x,\xi)|^2}.
\]
The same bounded-test formulas hold with \(D_g,R_g\) instead of \(D_c,R_c\), since the excluded identity/mixed exceptional modes affect only finitely many spectral labels at this normalization. This is the full Gaussian extension of the compact-away-zero cotangent-orbit law 2f799d37 (independently reviewed). The limit has a canonical first moment and finite higher moment integrals below; bounded-test convergence is not an assertion of unproved second-moment UI of the actual quantum comparator or signed matrices. The unknown scalar \(l_0\) and its positive exceptional direction remain outside the conclusion.

## 1. Positive trace deficits remove the noncompact weight and the unmarked label

The actual full geometric baseline 9c91098d and c23b0ddc gives
\[
 \operatorname{Tr}D_g=N+m+o(N).
\]
Its exact unmarked entry is \(m+o(N)\): for primitive roots every geometric orbit contributes its \(m\)-fold coherent sum with same cyclic scalar weight; the ordinary squared-root total is \(1+o(1)\); the proper-period overcount is exponentially negligible as proved in 9c91098d. Equivalently this entry is also explicit in 31839797. Hence
\[
 D_c\ge0,\qquad \operatorname{Tr}D_c=N+o(N).
\tag{2}
\]
No projection onto the unknown signed vector \(l\) is used.

Choose smooth functions \(0\le \chi_L\le1\) on the \(\xi\)-plane with compact support avoiding zero, converging pointwise to one for almost every \(\xi\ne0\) (for example 1 on \(L^{-1}\le|\xi|\le L\), with smoothed margins). Let \(C_L\) be the diagonal coefficient multiplier \(\chi_L(k/\sqrt N)\), zero at \(k=0\). Then \(D_L=C_LD_c C_L\) is exactly the compact Planck weighted geometric comparator for \(w_L=w\chi_L^2\). Its square root \(e^{-\pi|\xi|^2/2}\chi_L\) is smooth compactly supported away zero as required in 2f799d37. The bounded support can be an arbitrarily large **fixed** Planck square before \(N\to\infty\): the bounded-\(\xi\) specialization of the Planck terminal expansion and the actual uniform coefficient estimates hold for each such fixed square (constants may depend on \(L\)); all coherent Gaussian tails used in the full-frame source are stronger. The weighted trace theorem e448a07e gives
\[
 \operatorname{Tr}D_L/N\longrightarrow\int w_L(\xi)d\xi.
\]
There is no uniform \(L\)-estimate required, because the order is first \(N\to\infty\) at fixed \(L\), then \(L\to\infty\). The trace deficit \(\operatorname{Tr}D_c-\operatorname{Tr}D_L=\operatorname{Tr}[(I-C_L^2)D_c]\ge0\), by exact positivity.

For any positive trace-class \(A\) and diagonal positive contraction \(0\le C\le I\), the elementary trace-norm bound
\[
 \|A-CAC\|_1
 \le 2\big(\operatorname{Tr}A\,
                 \operatorname{Tr}[(I-C^2)A]\big)^{1/2}
\tag{3}
\]
follows by writing \(A-CAC=(I-C)A+CA(I-C)\), splitting each \(A\) into its two positive square roots, using HS product inequality, and \((I-C)^2\le I-C^2\). Thus (2)–(3) give
\[
 \limsup_N N^{-1}\|D_c-D_L\|_1
       \le 2\sqrt{1-\int w_L}.
\tag{4}
\]
Since \(\int_{\mathbb R^2}e^{-\pi|\xi|^2}d\xi=1\), this tends to zero as \(L\to\infty\). This handles the complete noncompact Gaussian frame with the **actual trace deficit**, not an unproved bound on the operator high tail of a signed root family. For selfadjoint trace-class operators, ordered eigenvalue \(l^1\) variation is bounded by the trace norm (finite-dimensional Lidskii/Mirsky, extend by finite-rank approximation); hence the difference of normalized traces of fixed Lipschitz \(g(0)=0\) is bounded by its Lipschitz constant times (4).

## 2. Take the cotangent cutoff limit

For fixed \(L\), use 2f799d37 on \(D_L\). Its limiting integral is
\[
 \int \frac{w_L(\xi)}{S_{w_L}(x,\xi)}g(S_{w_L}(x,\xi))\,dx\,d\xi,\qquad
 S_{w_L}=\sum_j w_L(\mathrm{pr}_{\xi}\widehat F^j).
\]
The invariant hyperbolic cotangent lines are the annihilators of the two tangent lines. At each base point their union has Lebesgue measure zero in the fiber. For a covector with nonzero components in both invariant lines, one component grows in each time direction uniformly exponentially (with a fixed angle separation); in particular \(|\mathrm{pr}_\xi\widehat F^j|\to\infty\) exponentially as \(j\to\pm\infty\). Thus \(S_w\) is finite for almost every \((x,\xi)\). Since \(0\le w_L\le w\) and \(w_L\to w\) except at \(\xi=0\), termwise dominated summation gives \(S_{w_L}\to S_w\) on this same full-measure set. The integrands converge pointwise there, and for Lipschitz \(g(0)=0\),
\[
 \left|\frac{w_L}{S_{w_L}}g(S_{w_L})\right|
       \le \operatorname{Lip}(g) w_L
       \le \operatorname{Lip}(g)e^{-\pi|\xi|^2};
\]
define zero if \(w_L=0\). This integrable majorant proves convergence of the integrals. Together with (4), it proves the first formula in (1). The nonzero limiting law is locally finite away zero (apply the same majorant to nonnegative Lipschitz tests supported away zero); we do not claim a finite total number density of arbitrarily small nonzero eigenvalues of the infinite full Gaussian frame.

For the centered signed covariance, \(R_c=(Pl)(Pl)^*-D_c\) is a positive rank-one update of \(-D_c\). The base positive comparator has trace \(O(N)\), so its eigenvalue tails beyond a fixed scale \(H\) have normalized count at most \(C/H\). Rank-one interlacing implies the same bound on the negative tail count of \(R_c\); at most one positive eigenvalue is exceptional. For a bounded Lipschitz test first restrict it smoothly to \([-H,H]\); its total variation is finite and the empirical distribution counting functions differ by at most one label, so the normalized compact-test trace difference between \(R_c\) and \(-D_c\) is \(O_H(N^{-1})\). The omitted tail of the nonexceptional eigenvalues costs \(O(\|g\|_\infty/H)\), plus the exceptional bounded value \(O(\|g\|_\infty/N)\); pass \(N\to\infty\) then \(H\to\infty\). This is also valid for an infinite trace-class Gaussian comparator by finite-rank approximation of compact tests vanishing at zero. Thus the second formula in (1) follows.

Removing or adding the \(e_0\) row/column changes either Hermitian matrix by rank at most two, and \(D_g\) still has trace \(O(N)\); \(R_g\) remains a positive rank-one update of \(-D_g\). The same compact-test interlacing and negative-tail count argument extends (1) to the full matrices. This proves bounded nonzero spectral law without silently throwing away a possible macroscopic signed atom's **mass**. In fact the full signed matrix has precisely the extra rank-two negative-mass relation of 31839797; its macroscopic exceptional mass can escape every bounded spectral test divided by \(N\).

The centered comparator's first trace divided by \(N\) equals \(1+o(1)\). Also 31839797 gives \(\|P D_g P\|_{op}=o(\sqrt N)+O(\log N)=o(N)\). Hence the negative trace mass of \(R_c\) lies between \(\operatorname{Tr}D_c-\|D_c\|_{op}\) and \(\operatorname{Tr}D_c\) by rank-one interlacing, and its normalized first negative moment tends to 1. The limiting law in (1) has first moment \(\int w=1\) (see below); thus the centered positive/negative spectral laws have first-moment UI in the usual equivalent sense of truncated first-tail mass, not necessarily higher moment UI.

## 3. Finite explicit moment integrals of the limiting law

Let \(\zeta_+,\zeta_-\) be the magnitudes of the two invariant hyperbolic cotangent components of \(\xi\) at \(x\) (terms may be labeled by the growing forward/backward directions). Uniform angle separation and uniform exponential expansion along the respective expanding direction show, for generic \(\xi\),
\[
 S_w(x,\xi)\le
 C\left[1+\log^+(1/\zeta_+)+\log^+(1/\zeta_-)\right].
\tag{5}
\]
Indeed for \(j\ge0\) its norm is at least \(c\lambda_*^j\zeta_+\), so the sum of Gaussian weights is at most \(C[1+\log^+(1/\zeta_+)]\) by splitting where \(\lambda_*^j\zeta_+\) reaches one and summing the superexponential tail. The backward case is identical with the other component. The component coordinates are a uniformly nonsingular linear change of fiber variables; \(e^{-\pi|\xi|^2}\) thus dominates them by an integrable Gaussian, and every fixed power of the logarithms is integrable near the two axes. This proves that every fixed positive integer power moment of the limiting nonzero spectral law is finite.

For \(p\ge1\), its positive-side moment is
\[
 \begin{split}
 M_p&=\int dx\,d\xi\; w(\xi) S_w(x,\xi)^{p-1}\\
    &=\sum_{j_1,\ldots,j_{p-1}\in\mathbb Z}\int_{\mathbb T^2}
        \det\left(I+\sum_{a=1}^{p-1}
            DF^{j_a}(x)^{-1}DF^{j_a}(x)^{-T}\right)^{-1/2}\,dx .
 \end{split}\tag{6}
\]
Every summand is nonnegative, so Tonelli is legitimate by (5); the inner Gaussian integral in two dimensions gives exactly the displayed determinant. Empty sum at \(p=1\) gives \(M_1=1\). In particular
\[
 M_2=\sum_{j\in\mathbb Z}\int_{\mathbb T^2}
      \frac{1}{\sigma_j(x)+\sigma_j(x)^{-1}}\,dx ,
\tag{7}
\]
where \(\sigma_j\ge1\) is the larger singular value of the actual \(DF^j(x)\). This uses determinant one: eigenvalues of \(DF^j(x)^{-1}DF^j(x)^{-T}\) are \(\sigma_j^{2},\sigma_j^{-2}\), and \(\sqrt{(1+\sigma_j^2)(1+\sigma_j^{-2})}=\sigma_j+\sigma_j^{-1}\). The \(j=0\) term is \(1/2\); the remaining series converges exponentially by actual hyperbolicity. The negative-side law is the sign-reflected law, so its absolute moments are the same \(M_p\). These are explicit classical cotangent integrals for the **limiting spectral law**. For \(p>1\) they are not automatically the limits of \(N^{-1}\operatorname{Tr}(D_c)^p\) or normalized signed negative moments: such actual convergence requires tail control not supplied by bounded tests and first trace alone. One can infer lower-limit inequalities for positive moments by bounded truncation and (1), but no unproved higher UI.

Thus the entire nonzero Gaussian-weighted geometric covariance law, even after retaining the exact unmarked root as a separate finite exceptional sector, is governed by the classical cotangent orbit partition. This adds no estimate on the actual native scalar trace or centered Weyl energy themselves.
