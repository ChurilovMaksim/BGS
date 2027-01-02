# Explicit cotangent-orbit spectral law for the actual geometric Planck signed covariance

**Statement.** For the same literal native model and corrected Planck mark as e448a07e and 20873fd1, take a fixed nonnegative weight \(w=\chi^2\), where \(\chi\) is real smooth compactly supported in a bounded validated Planck square away from \(\xi=0\). Denote by \(D^{geo}\) the actual positive same-geometric-orbit comparator and \(R^{geo}=ll^*-D^{geo}\) the actual signed distinct-geometric-orbit covariance on its nonidentity weighted Weyl frame, precisely as in e448a07e. Put \(h=N^{-1/2}\), and denote the actual classical cotangent lift by
\[
 \widehat F(x,\xi)=(F x,(DF(x))^{-T}\xi),\qquad
 S_w(x,\xi)=\sum_{j\in\mathbb Z} w\bigl(\mathrm{pr}_{\xi}\widehat F^j(x,\xi)\bigr).
\]
Except on a set of \(dx\,d\xi\)-measure zero, \(S_w\) is a finite sum (proof below). For every fixed bounded Lipschitz real or complex test \(g\) with \(g(0)=0\), uniformly at proportional clocks \(AN\le m\le BN\),
\[
 \boxed{
 \begin{split}
 \frac1N\operatorname{Tr}g(D^{geo})
     &\longrightarrow
       \int_{\mathbb T^2\times\mathbb R^2}
         \frac{w(\xi)}{S_w(x,\xi)}g(S_w(x,\xi))\,dx\,d\xi,\\
 \frac1N\operatorname{Tr}g(R^{geo})
     &\longrightarrow
       \int_{\mathbb T^2\times\mathbb R^2}
         \frac{w(\xi)}{S_w(x,\xi)}g(-S_w(x,\xi))\,dx\,d\xi .
 \end{split}
 }\tag{1}
\]
The integrand is defined as zero when \(w(\xi)=0\), including points where \(S_w=0\). The null-set possible infinite values can be assigned arbitrarily. This explicitly determines the nonzero empirical negative spectral law of the actual signed **geometric** covariance, not only its extensive mass and count. Normalization is by \(N\); tests vanishing at zero avoid dependence on whether one includes extra zero rows in the mark frame. The law concerns the covariance spectrum and allows a genuinely uncontrolled positive rank-one exceptional mode. It is not a trace statistic of \(U_N\)'s eigenphases and proves neither \(J_2\) nor Sine₂.

The proof uses the actual geometric diagonal construction and common-halo terminal mark transfer of e448a07e, and the classical two-ended leaf-overlap bound of 20873fd1 to control long shifted Gram tails. The fixed-clock Fourier calculus used in §2 below is elementary; its statements are proved there to avoid any unstated smoothness assumption on actual stable chirp beyond the already checked \(C^1\).

## 1. Reduce to fixed cyclic offsets and remove the terminal chirp

Use the proof of e448a07e and 20873fd1: the stability-weighted full cyclic Gram sum dominates the geometric comparator after removing exponentially rare imprimitive extra copies; restoring exact terminal marks from common halo costs \(o(1)\) in HS summed over all \(m=O(N)\) shifts. The positive actual squared-weight comparison changes the geometric comparator by \(o(\sqrt N)\) in HS: indeed the two positive geometric comparators with exact and stability weights satisfy \(-\delta_N D\le D_{\rm actual}-D\le\delta_N D\), \(\delta_N=O(N^{-1})+O(e^{-cm})\). For a Hermitian sandwich \(-B\le X\le B\), write \(X=B^{1/2}J B^{1/2}\), \(\|J\|_{op}\le1\), on the supporting subspace; Schatten-4 Hölder gives \(\|X\|_{HS}\le\|B\|_{HS}\). The geometric comparator HS bound is \(O(\sqrt N)\) from 20873fd1. The imprimitive extra Gram also has exponentially small trace and HS norm, since each root's weighted mark vector norm squared is \(O(N)\), there are at most \(m\) copies, and total improper stability mass is exponentially small (9c91098d).

Let \(D_{N,L}\) be the area Gram summing only the fixed signed shifts \(|d|\le L\), with the leading chirped synthesis \(A_\epsilon^w\) from e6254c3e. All spaces can be embedded in the full ordinary Fourier-index Hilbert space, by zero outside the selected weight. Then
\[
 \limsup_N N^{-1/2}\|D^{geo}-D_{N,L}\|_{HS}\le C\lambda_*^{-L/2}.
\tag{2}
\]
Indeed the middle cyclic times have total Gram HS \(o(1)\) by the true two-window periodic mixing and \(o(\epsilon)\) area mean vector. The short cyclic offsets with \(L<|d|\le C\log N\) have area Gram HS bounded by \(C(N^{1/4}+\sqrt N\lambda_*^{-|d|/2}+1)\) per offset by 20873fd1, with exponentially small periodic-area entrywise errors; their total normalized limit is at most \(C\lambda_*^{-L/2}\). For each fixed \(L\) restoration of the leading instead of corrected halo marks at the finitely many offsets costs \(O_L(1)\) in HS (correction synthesis norm \(O(\epsilon)\) over \(O(N)\) columns). This proves (2). For any Lipschitz test with \(g(0)=0\), Hermitian Hoffman–Wielandt and Cauchy--Schwarz give
\[
 \left|N^{-1}\operatorname{Tr}g(D^{geo})
         -N^{-1}\operatorname{Tr}g(D_{N,L})\right|
 \le C_w\,\operatorname{Lip}(g)N^{-1/2}\|D^{geo}-D_{N,L}\|_{HS},
\tag{3}
\]
using that the selected index dimension is \(O(N)\).

Let \(\chi_h=\chi(hD)\) be the ordinary real Fourier multiplier (symbol \(\chi(hk)\) in the \(e^{2\pi ikx}\) convention). Let \(A_h\) be the full unit-modulus periodic \(\xi\)-extension synthesis in e6254c3e, with \(A_h e_k=a(x,hk)e_k\). That source proved \(\|A_h^*A_h-I\|_{op}=O(h)\) by Fourier translation decomposition. The same computation for \(A_h A_h^*=\sum_{\ell,j}M_{a_\ell}T_{h(\ell-j)/L_0}M_{\bar a_j}\), moving the right multiplication through the translation, gives \(\|A_hA_h^*-I\|_{op}=O(h)\). The error bound is \(O(h\sum_{\ell,j}(|\ell|+|j|)\|a_\ell\|_{C^1}\|a_j\|_{C^1})=O(h)\), and the main symbol is exactly \(|a(x,\xi)|^2=1\). Thus the unitary polar factor \(W_h=A_h(A_h^*A_h)^{-1/2}\) satisfies \(\|W_h-A_h\|_{op}=O(h)\). Invertibility follows from both near-isometry and near-coisometry.

Translations commute with \(\chi_h\); multiplication satisfies \(\|[M_f,\chi_h]\|_{op}\le C h\|f\|_{C^1}\) by the periodized smooth compact Fourier multiplier kernel and its first absolute moment \(O(h)\). Consequently the summable translation series gives \(\|[A_h,\chi_h]\|_{op}=O(h)\), and the same for \(W_h\). Identify the Fourier-index space with \(L^2(dx)\). With the classical Koopman unitary \(T_d h=h\circ F^d\), the leading Gram is (up to an irrelevant transpose-conjugate convention)
\[
 D_{N,L}=\chi_h A_h^*\left(\sum_{|d|\le L}T_d\right)A_h\chi_h.
\]
Replacing by the polar unitary and commuting it beyond \(\chi_h\) shows this is \(O_L(h)\) in op norm away from the unitary conjugate of
\[
 C_{h,L}=\chi_h\left(\sum_{|d|\le L}T_d\right)\chi_h .
\tag{4}
\]
All operators here have rank at most \(O(N)\) (or a fixed multiple in their difference) because of the finite \(\chi_h\) support and unitary conjugation. Thus (4) has the same normalized asymptotic trace against bounded Lipschitz \(g(0)=0\) at each fixed \(L\). This removes the **unit-modulus true terminal chirp** only in the area Gram law by its operator structure; it does not replace signed oscillating roots by positive Gaussians.

## 2. Finite-shift torus Fourier calculus and trace

For a fixed smooth torus symbol \(a(x,\xi)\) compactly supported in \(\xi\), use the ordinary left Fourier quantization
\[
 \mathrm{Op}_h(a)e_k=a(x,h k)e_k .
\]
It has finite rank \(O(h^{-2})\) and bounded op norm, since writing \(a=\sum_\ell a_\ell(\xi)e^{2\pi i\ell x}\) gives summable \(\sum_\ell\|a_\ell\|_\infty\). For two fixed such symbols, the same expansion proves
\(\|\mathrm{Op}_h(a)\mathrm{Op}_h(b)-\mathrm{Op}_h(ab)\|_{op}=O(h)\):
on the Fourier coefficient with shift \(\ell\) from \(b\), the subsequent \(a\)-factor has argument \(hk+h\ell\) instead of \(hk\). Bound the difference by \(h|\ell|\) times the summable \(\xi\)-derivative norms of \(a\)'s Fourier coefficients and sum the rapidly decaying \(b_\ell\). The rank of the difference stays \(O(h^{-2})\).

For each fixed iterate \(\Phi=F^d\), a smooth area-preserving diffeomorphism, the torus kernel Poisson formula is
\[
 K_{a,h}(x,y)=h^{-2}\sum_{\ell\in\mathbb Z^2}
                     \check a(x,(x-y+\ell)/h).
\]
The conjugated \(T_d\mathrm{Op}_h(a)T_{-d}\) has kernel \(K_{a,h}(\Phi x,\Phi y)\) by preservation of area. For short differences use a local lift and
\(\Phi x-\Phi y=D\Phi(x)(x-y)+O(|x-y|^2)\).
The symbol \(a\circ\widehat F^d\) has inverse transform in \(\xi\) equal to \(\check a(\Phi x,D\Phi(x)(x-y)/h)\), because the determinant is one. On a sufficiently small fixed neighborhood, every segment between actual and linear vector differences has magnitude at least \(c|x-y|\) by invertibility and the quadratic remainder. Hence the kernel difference is bounded by
\[
 C_M h^{-2}\frac{|x-y|^2}{h}(1+|x-y|/h)^{-M}
\]
there, for arbitrary fixed \(M\), plus an off-neighborhood \(O(h^J)\) Schwartz-tail error for any fixed \(J\). Both row and column integrals are \(O(h)\), so Schur's test gives
\[
 T_d\mathrm{Op}_h(a)T_{-d}
          =\mathrm{Op}_h(a\circ\widehat F^d)+O_{op}(h).
\tag{5}
\]
Each difference still has rank \(O(h^{-2})\) for each fixed iterate and symbol.

If \(D\) is a fixed nonzero integer, the trace of \(\mathrm{Op}_h(a)T_D\) equals \(\int K_{a,h}(x,F^{-D}x)dx\) (the operator is finite rank with continuous kernel). Multiply by \(h^2\); the absolute integrand is bounded by \(C_M(1+\mathrm{dist}(x,F^{-D}x)/h)^{-M}\). The actual Anosov map has finitely many fixed points for each nonzero iterate, so dominated convergence gives
\[
 h^2\operatorname{Tr}(\mathrm{Op}_h(a)T_D)\to0\ (D\ne0),
 \qquad h^2\operatorname{Tr}\mathrm{Op}_h(a)\to\iint a(x,\xi)\,dx\,d\xi .
\tag{6}
\]
The last statement is the ordinary frequency Riemann sum. No logarithmic or larger time is inserted into (5)–(6).

## 3. Fixed-offset moment formula and orbit fiber description

Cyclically collapse the two cutoff factors between every occurrence of \(T_{d_j}\) in the trace of a power of (4), with \(w=\chi^2\). For each fixed integer \(p\ge1\), the finite sum over \(|d_j|\le L\) is a trace of products of \(w(hD)\) and \(T_{d_j}\). Use (5) and the elementary product calculus, then (6). Every accumulated op-norm error is \(O_{L,p}(h)\) of rank \(O_{L,p}(h^{-2})\), hence negligible after multiplication by \(h^2=1/N\). Only total time zero survives. Thus
\[
 \lim_{N\to\infty}\frac1N\operatorname{Tr}C_{h,L}^p
 =\int \sum_{\substack{|d_1|,\dots,|d_p|\le L\\
                         d_1+\cdots+d_p=0}}
      \prod_{j=0}^{p-1}
         w(\mathrm{pr}_{\xi}\widehat F^{\,d_1+\cdots+d_j}(x,\xi))\,dx\,d\xi .
\tag{7}
\]
The empty sum in the exponent at \(j=0\) is zero.

For every phase point \(\eta=(x,\xi)\), write \(w_j=w(\mathrm{pr}_\xi\widehat F^j\eta)\). On \(\ell^2(\mathbb Z)\) define the real symmetric bounded band operator
\[
 (B_L(\eta))_{ij}=\sqrt{w_iw_j}\,{\bf1}_{|i-j|\le L}.
\]
It has op norm at most \((2L+1)\|w\|_\infty\) by the row sum bound, so the finite-\(L\) functional calculus is unambiguous. The integrand in (7) is exactly \(\langle e_0,B_L(\eta)^p e_0\rangle\), by the closed index walk expansion with successive step lengths \(d_j\). Therefore for every continuous \(g\) on the common bounded spectral range with \(g(0)=0\),
\[
 \lim_N N^{-1}\operatorname{Tr}g(C_{h,L})
   =\int\langle e_0,g(B_L(\eta))e_0\rangle\,d\eta .
\tag{8}
\]
Prove this by uniform polynomial approximation with zero constant term (subtract its value at zero); the finite-rank side has \(O(N)\) nonzero labels, while the integral side is zero whenever \(w_0=0\), as then \(B_L e_0=0\). Thus both errors are bounded by a fixed constant times the uniform approximation error on the common finite spectral interval. The integrals are over a fixed finite-volume \(\xi\)-support for \(w_0\).

## 4. Infinite-offset orbit law and true geometric negative spectrum

The stable and unstable cotangent lines of the hyperbolic lift are the two annihilator line fields. Each nonzero covector not in either line has nonzero components in both; uniform hyperbolicity and uniform angle separation imply \(|\mathrm{pr}_\xi\widehat F^j\eta|\to\infty\) as \(j\to+\infty\) and as \(j\to-\infty\). The exceptional two lines per base point, and \(\xi=0\), have zero \(dx\,d\xi\)-measure. Hence for almost every \(\eta\) the sequence \(w_j\) has finite support. For \(L\) exceeding the span of this finite support, \(B_L(\eta)\) is exactly the rank-one outer product \((\sqrt{w_j})_j(\sqrt{w_j})_j^*\), with eigenvalue \(S_w(\eta)\) (or identically zero at no visit). Consequently for \(g(0)=0\),
\[
 \langle e_0,g(B_L(\eta))e_0\rangle
   \longrightarrow \frac{w_0}{S_w(\eta)}g(S_w(\eta)).
\]
It is bounded in absolute value by \(\|g\|_\infty\) on the fixed support of \(w_0\), and zero elsewhere. Dominated convergence therefore applies to the integral in (8) for every bounded Lipschitz \(g\). Combine it with (2)–(4) and take the sequential limits \(N\to\infty\), \(L\to\infty\) to prove the first law of (1). No uniform infinite moment assertion is needed.

For the second law, \(R^{geo}\) is the rank-one positive update of \(-D^{geo}\). Remove the single top eigenvalue of the updated matrix (the candidate uncontrolled positive direction). The remaining ordered eigenvalues interlace those of \(-D^{geo}\); the sum of their possible positive shifts is bounded by the spectral diameter \(\|D^{geo}\|_{op}=O(\log N)\) from e448a07e, by telescoping the adjacent intervals. Thus their normalized trace against bounded Lipschitz \(g\) differs by \(O(\operatorname{Lip}(g)\log N/N)\), and the exceptional top and missing base value cost at most \(2\|g\|_\infty/N\). Applying the first law to \(x\mapsto g(-x)\) proves the second law. Equivalently a rank-one perturbation changes the empirical CDF by at most one label; the preceding direct estimate keeps the bounded tests explicit.

Formula (1) is a geometric covariance law from classical cotangent orbit classes: its finite-mass nonzero spectrum is the pushforward of \((w_0/S_w)dx\,d\xi\) by \(S_w\) (or by \(-S_w\) for the signed covariance). It is compatible with every possible scalar exceptional-mode value and does not by itself solve the actual native centered Planck energy or original BGS target.
