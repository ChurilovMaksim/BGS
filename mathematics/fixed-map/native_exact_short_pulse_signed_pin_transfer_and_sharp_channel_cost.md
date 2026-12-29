# An exact, clock-independent signed short pulse for the unmarked pin, with sharp full-channel cost

Let \(U=U_N\) be the actual zero-twist propagator, \(N=41^n\). Fix a short native \(K=41\) high-mark/adjacent-bit pulse of length \(\ell=\lceil C(\log(2N))^2\rceil\), \(C>0\) fixed, and write \(Y=Y_\ell\) for its genuine chronological marked product. Use its open fair law, or any of its exactly conditioned laws for which the all-fixed-order native design theorem supplies the same moment estimates. Precisely, for each fixed balanced degree \(j\) assume
\[
 \|\mathbb E_\mu R_{j,j}(Y)-\Pi_{j,j}\|_{\mathrm{op}}=O_j(N^{-\infty}). \tag{1}
\]
Here \(O_j(N^{-\infty})\) means better than every power for each fixed \(j\), without uniformity in \(j\); \(\Pi\) is the Haar moment. No rate at \(j\) growing with \(N\) is used. Only degrees up to two are needed for the unweighted Gram construction, all fixed degrees for the sharp norm below. Write \(D=N^2-1\), \(\chi(H)=|\operatorname{Tr}H|^2-1\). All conclusions are for sufficiently large \(N\).

**Exact signed native transfer.** For *any* prescribed \(V\in U(N)\), there is an explicit real signed density \(w_V(Y)\) of mean one such that
\[
                  \mathbb E_\mu[w_V(Y)\operatorname{Ad}_Y]
                                  =\operatorname{Ad}_V.             \tag{2}
\]
Here \(\operatorname{Ad}_H:X\mapsto HXH^*\) is the complete one-copy conjugation channel on the full matrix algebra, not just one trace. The unique minimum-\(L^2(\mu)\) density is given by the inverse of an actual finite covariance matrix in (5) below. Uniformly in \(V,Y\),
\[
 \begin{split}
 w_V(Y)&=1+D\,\chi(V^*Y)+O(N^{-\infty}),\\
 \mathbb E_\mu w_V^2&=1+D^2+O(N^{-\infty}),\qquad
 \mathbb E_\mu|w_V|=(2/e+o(1))D.                                   \tag{3}
 \end{split}
\]
Independently, optimizing *essential supremum* instead of mean square yields the sharp cost
\[
 \inf_{\substack{\mathbb Ew=1\\\mathbb E[w\operatorname{Ad}_Y]=\operatorname{Ad}_V}}
               \|w\|_\infty=(1/\log 2+o(1))D,                      \tag{4}
\]
uniformly over every target \(V\). The optimal capped witness need not be the minimum-square density in (3). Every exact witness with polynomial essential supremum has \(\mathbb E|w|\ge N^{2-o(1)}\); (3) attains this exponent. Every *uniformly* \(O(D)\)-capped witness actually has \(\mathbb E|w|\ge cD\), with \(c>0\) depending on that cap constant.

For the literal pin take \(V=U^\ell\), *not* \(U^m\): the **same short-prefix weight**, computed before the long clock is known, gives the exact entire channel of \(U^m\) after replacing its first \(\ell\) dates by \(Y\), simultaneously for every \(m\ge\ell\). It also works with arbitrary deterministic surrounding left/right factors. Section 2 identifies one signed marked covariance sum equivalent to the original canonical pinned scalar. The genuine long deterministic evolution remains present in its observed tail. This is a constructive transfer in the previously unbounded signed sector, not a proof of the required covariance asymptotic or of BGS.

## 1. The finite signed dual frame

Choose a real Hilbert--Schmidt orthonormal basis \(H_i\), \(1\le i\le D\), of the Hermitian traceless matrices; let \(O(Y)\) be the real orthogonal matrix of their conjugation action, and put
\[
 a(Y)=(1,\sqrt D\,\mathrm{vec}\,O(Y))\in\mathbb R^{1+D^2},\qquad
 G=\mathbb E_\mu a(Y)a(Y)^{\mathsf T},\qquad
 w_V(Y)=a(V)^{\mathsf T}G^{-1}a(Y).                                \tag{5}
\]
The complexified conjugation representation on traceless matrices is irreducible: a conjugation-invariant complex subspace is an ideal of \(\mathfrak{sl}_N(\mathbb C)\) by differentiation, hence trivial or full. Schur orthogonality therefore gives \(\mathbb E_H aa^{\mathsf T}=I\) under actual Haar measure, including the trivial coordinate. Also \(\|a(Y)\|^2=1+D^2\) identically. Each product of at most \(k\) coordinates of \(a\) is a matrix coefficient, up to scale at most \(D^{k/2}\), in some \(R_{j,j}\), \(j\le k\): embed the Hilbert--Schmidt unit basis into the natural vectorized matrix space; tensor unit matrix coefficients. Consequently (1) gives \(\|G-I\|_{\mathrm{op}}=O(N^{-\infty})\) by bounding each entry and multiplying by \(1+D^2\). Thus (5) is defined and \(\mathbb E[w_V a(Y)]=a(V)\) *exactly*. The first coordinate gives normalization; the others imply (2), also on complex matrices by linearity. On a finite marked ensemble (5) is an actual finite sum, not a formal inverse of an infinite dephasing channel. Its Gram uses only the first two balanced moment matrices of the short pulse. They can be accumulated from the step averages, or by keeping the finite Weyl endpoint when conditioning on exact closure; no Heisenberg-time \(U^m\) is an input.

Any other exact real weight differs by a function orthogonal to every coordinate of \(a(Y)\), while (5) is in their span; Pythagoras proves the minimum-square assertion and uniqueness up to null sets. In particular \(\mathbb Ew_V^2=a(V)^{\mathsf T}G^{-1}a(V)\). Replacing \(G^{-1}\) by \(I\) in (5) costs \(O(N^{-\infty})\) pointwise since both feature norms are polynomial. The resulting inner product is \(1+D\operatorname{Tr}(O(V)^TO(Y))=1+D\chi(V^*Y)\); this proves the first two formulas in (3). Under Haar, \(Z=|\operatorname{Tr}(V^*Y)|^2\) has every fixed moment \(j!\) once \(N\ge j\), since that moment is the rank of the Haar fixed-tensor projection in \(R_{j,j}\). Under (1) these moments differ by \(O_j(N^{-\infty})\), uniformly in \(V\), by left multiplication and a trace bound \(N^{2j}\). Moment determinacy gives \(Z\Rightarrow\mathrm{Exp}(1)\) with uniform integrability of each fixed power. Hence \(\mathbb E|Z-1|\to 2/e\), as used in (3).

For any exact real weight, testing (2) against \(O(V)\) gives \(\mathbb E[w\chi(V^*Y)]=D\). The absolute moments of \(\chi(V^*Y)\) of every fixed order are uniformly bounded. If \(\|w\|_\infty\le N^A\), Hölder for \(r>1\) bounds \(D\) by \(C_r N^{A/r}(\mathbb E|w|)^{1-1/r}\). Taking fixed \(r\) large excludes a fixed saving in the variation exponent below two. If \(\|w\|_\infty\le CD\), the same inequality at \(r=2\) gives \(\mathbb E|w|\ge c D\). This is a strictly stronger constraint than preserving just one clock-average number with a specially fitted scalar density.

## 2. A single corrector for all Heisenberg clocks and trace products

Left multiply (2) by \(\operatorname{Ad}_{U^{m-\ell}}\) and set \(V=U^\ell\):
\[
 \operatorname{Ad}_{U^m}
     =\mathbb E_\mu[w_{U^\ell}(Y)\operatorname{Ad}_{U^{m-\ell}Y}]
 \quad\text{for every }m\ge\ell.                                    \tag{6}
\]
This holds before taking any trace; one can likewise multiply on either side by arbitrary deterministic channels. Thus the positive native pulse measure is kept, with one *signed observable* of a shared short prefix, rather than a pretended positive replacement of the physical operator. For the actual weights \(v_m=16(1-4|m/N-3/2|)_+^2\), putting \(T_N=\sum_m v_m\), (3),(6) give
\[
 \begin{split}
 V_N&=N^{-2}\sum_m v_m|\operatorname{Tr}U^m|^2\\
 &=T_N/N^2+\frac{D}{N^2}\sum_m v_m\,\mathbb E_\mu
       [\,\chi(U^{-\ell}Y)\,\chi(U^{m-\ell}Y)\,]+O(N^{-\infty}).   \tag{7}
 \end{split}
\]
Indeed \(\mathbb E[w_{U^\ell}\chi(U^{m-\ell}Y)]=\chi(U^m)\); (3) is pointwise to superpolynomial precision, while the unweighted \(\mathbb E\chi(U^{m-\ell}Y)\) is itself \(O(N^{-\infty})\) uniformly by the first moment. The two character observations in (7) are on the *same* marked draw. The reference character \(\chi(U^{-\ell}Y)\) has only \(\ell\) interaction-picture marks; the exterior \(U^{m-\ell}\) in the second observation is long. For Haar the expectation at a single clock would be exactly \(\chi(U^m)/D\) by Schur orthogonality. Consequently evaluating this expectation merely by Haar integration would be circular as a proposed proof of the pin. The nontrivial problem in (7) is the collective signed, short-reference/long-tail covariance: \(T_N/N^2=o(1)\), \(D/N^2\to1\), so its weighted sum must approach \(8/3\), not zero.

There is an exact finite-degree version. Fix finitely many tensor bidegrees \((p,q)\) of total order \(\le s\), include conjugates and the trivial representation, and assume superpolynomial fixed moment approximation for the mixed degrees needed for their Gram products (balanced-only inputs suffice for a purely balanced family). Take the real-valued span of real and imaginary parts of the chosen unitary matrix coefficients; degree-zero is included. In an orthonormal basis in Haar \(L^2\), its evaluation vector \(\Phi(Y)\) has *constant* squared norm \(M\), the dimension of this real space, by simultaneous left translation and Haar invariance (integrate the diagonal kernel to get \(M\)). Equivalently after decomposing the finite tensor representations into distinct unitary irreducibles, the complex basis consists of \(\sqrt{d_\lambda}\) times ordinary unit-vector coefficients, and \(M=\sum_\lambda d_\lambda^2=O_s(N^{2s})\); since the family is closed under conjugation its complexification has that same dimension. Passing to real coordinates costs at most a polynomial dimension factor. These coefficient bases inherit polynomial error from the given moment matrices: each irreducible is a unitary subrepresentation of an included tensor degree, with isometric inclusions, and each normalization is at most \(O_s(N^{s/2})\). Thus the actual real Gram is again \(I+O_s(N^{-\infty})\). Its exact dual \(\Phi(V)^T(\mathbb E\Phi\Phi^T)^{-1}\Phi(Y)\) simultaneously reproduces *all* these tests with minimum squared norm \(M+O_s(N^{-\infty})\) and pointwise absolute value at most \(M+O_s(N^{-\infty})\). For \(V=U^\ell\), any fixed-order polynomial trace product in deterministic long tails and simple prefix slots \(U^\ell,(U^\ell)^*\) can replace **every such slot by the same \(Y,Y^*\)** with this single signed density before expectation. In particular it works for fixed Fourier trace products after splitting long positive/negative powers at a common \(\ell\); smaller powers can be left untouched as deterministic factors. It is not a uniform assertion about tensor order growing with dimension.

## 3. Uniform \(L^1\) comparison over the complete, growing coefficient space

We prove the sharp cap (4), for the one-adjoint channel. For unit \((c,A)\in\mathbb R\oplus\mathbb R^{D\times D}\) with \(c^2+\|A\|_{\mathrm{HS}}^2=1\), put \(f(Y)=c+\sqrt D\langle A,O(Y)\rangle_{\mathrm{HS}}\). Haar orthogonality gives \(\mathbb E_H f^2=1\). We claim
\[
 \sup_{c,A}\big|\mathbb E_\mu|f|-\mathbb E_H|f|\big|=o(1),
 \qquad \inf_{c,A}\mathbb E_H|f|\ge c_0>0.                        \tag{8}
\]
The uniformity over arbitrary \(N\)-dependent matrix coefficients here is essential: a scalar trace limit alone would not prove (4).

Here are details of the moment-determinacy estimate. Under Haar \(H\), \(X=\sqrt N\,\mathrm{vec}(H)\) satisfies \(\mathbb E XX^*=I\), by the first Haar matrix coefficient formula. Column vectorization gives \(f(H)=c+X^* B X\) with
\[
 B=(\sqrt D/N)\sum_{ij} A_{ij}H_j^{\mathsf T}\otimes H_i.
\]
It is Hermitian with \(\|B\|_{\mathrm{HS}}\le1\) since the tensor basis displayed is orthonormal. Every real \(L\)-Lipschitz function of \(X\) has a tail \(2\exp[-t^2/(12L^2)]\) around its mean: apply [E. and M. Meckes, *Spectral measures of powers of random matrices*, Appendix, Corollary 17 (from Theorem 15)](https://arxiv.org/pdf/1210.2681#page=13) to the function of \(H\), whose Hilbert--Schmidt Lipschitz constant is \(\sqrt N L\). In particular \(\mathbb E\|BX\|\le1\) and \(\Pr(\|BX\|>R)\le 2\exp[-c(R-1)^2]\). On \(\{\|BX\|\le R\}\) the real function \(f\) is \(2R\)-Lipschitz, by the difference-of-quadratic-forms identity and Cauchy. Extend from this set with that Lipschitz constant, then apply the same concentration bound. Explicitly \(\Pr(|f|\le2)\ge3/4\) by its unit second moment. For \(R\ge R_0\) the extension agrees there except on a set of mass \(\le1/8\), so its median is in \([-2,2]\) and its mean differs from its median by \(O(R)\) by the concentration inequality. Choosing \(R=\sqrt{t}\) for large \(t\) bounds \(\Pr_H(|f|>t)\le C e^{-ct}\), with absolute constants uniformly in \(N,c,A\). In particular all these Haar distributions have uniform exponential tails; their fourth moments are bounded, so interpolation with \(\mathbb E_H f^2=1\) gives the second part of (8).

For each *fixed* integer \(k\), \(\mathbb E_\mu f^k-\mathbb E_H f^k=O_k(N^{-\infty})\) uniformly: expand in at most \((1+D^2)^k\) products of coordinates of \(a(Y)\) and use (1), as in §1 (one can also use the polynomial \(\ell^1\) bound on the coefficients). Suppose the first part of (8) fails. Along a violating sequence of normalized coefficients, pass to a weak subsequence of both real laws by bounded second moments. Every fixed moment passes to these limits by the uniform higher even moments. The two limits have identical moments; the Haar limit has an exponential moment by the preceding tail bound, hence is moment-determinate, so the two laws coincide. Uniform integrability then forces their absolute first moments to agree, a contradiction. Combined with the positive lower bound, (8) gives *relative* \(1+o(1)\) comparison of these \(L^1\) norms uniformly over all nonzero real coefficient functions.

## 4. Sharp essential cap for the entire channel

For a fixed target \(V\), the exact minimum possible essential supremum of a real weight representing its full channel is
\[
 C_\mu(V)=\sup_{f\ne0}\frac{|f(V)|}{\mathbb E_\mu|f(Y)|},          \tag{9}
\]
over the linear coefficient space of §3. The lower bound is Hölder; for the matching upper bound extend the bounded real evaluation functional from that subspace of \(L^1(\mu)\) by Hahn--Banach. The pulse has finite support, so the extension is just a real weight bounded by (9) on its atoms and requires no countable-additivity qualifications. Testing the constant and all the \(O_{ij}\) gives (2) and normalization. By (8) the number (9) differs by relative \(o(1)\) from the Haar evaluation norm, uniformly over \(V\).

Left translation in Haar reduces \(V\) to \(I\). Now conjugation-average any test: \(f_0(Y)=\int f(HYH^*)\,dH=c+b\chi(Y)\) by irreducibility, \(f_0(I)=f(I)\), and \(\mathbb E_H|f_0|\le\mathbb E_H|f|\). Therefore the Haar supremum is achieved in this two-dimensional real subspace. With \(Z=|\operatorname{Tr}H|^2\), it is exactly
\[
 C_H=\max\left(1,\ \sup_{s\in\mathbb R}
             \frac{|N^2-s|}{\mathbb E_H|Z-s|}\right).              \tag{10}
\]
For \(N\to\infty\), \(Z\Rightarrow Z_\infty\sim\mathrm{Exp}(1)\) with uniform integrability, so the denominator converges uniformly on compact \(s\)-sets (each function is 1-Lipschitz in \(s\)). When \(|s|\to\infty\), \(\mathbb E|Z-s|\ge |s|-1\), and the ratio divided by \(N^2\) tends to zero. The minimum of \(\mathbb E|Z_\infty-s|\) is \(\log 2\), attained at the median \(s=\log 2\) (for \(s\ge0\), the value is \(s-1+2e^{-s}\)). Hence (10) is \((1/\log2+o(1))N^2\); since \(D/N^2\to1\) this proves (4).

**Scope and prior work.** This is a signed density preserving **all** one-adjoint tests simultaneously, uniformly over exterior factors, not optimization for one canonical value. The latter can have a linear, rather than quadratic, signed cap. The exact fixed-\(41\) pulse supplies (1); the single-state positive spectral readout of TRACE2011 instead marks *eigenstate weights* and recovers a weak law via nonlinearly transformed Laplace tests. Here the original operator channel and all fixed-degree polynomial observations themselves are reconstructed at finite \(N\) by a shared short physical pulse and a real signed weight. Such weights need not be physical W6 Gibbs weights; identifying the covariance (7) in that calculus remains a substantive gap. Haar concentration is the identified external input for the sharp-cap theorem; neither full concentration nor the limiting native pin is asserted to be formalized in Lean.
