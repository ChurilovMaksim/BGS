# Nonseparable anisotropic fractal uncertainty in any fixed dimension: the sharp linear slow-block condition

This strengthens the maintained separable nonlinear FUP, TRACE1425, by removing phase separability. The algebraic mechanism is a Schur-complement factorization using **slow-coordinate shears**, not fast-coordinate shears, so the anisotropic holes are retained. For constant bilinear phases the stated transversality condition is necessary for a universal FUP on this class of porous sets. The result is a Euclidean operator theorem; its application to the original stopped native exterior support still requires the separate microlocal propagation and actual chart transversality/domain checks. It is not a trace estimate at Heisenberg time.

## Theorem

Fix dimension \(d\ge2\), \(0<\alpha<1\), \(\sigma>1/2\), and \(\nu>0\). Split \(x=(x_1,x_s)\), \(y=(y_1,y_s)\), with \(d-1\) slow coordinates. Bounded measurable \(X_h,Y_h\subset\mathbb R^d\) are uniformly anisotropically porous along their respective first axes on scales \(h^\sigma\le l\le1\): in every segment parallel to the first axis of length \(l\) there is a center of an empty box whose first side is \(\nu l\) and all slow sides \(\nu l^\alpha\). This is Definition 4.7 / Remark 4.12 in Jin–Zhang–Zhang, *Anisotropic 2D FUP and quantum open baker's map*, arXiv:2606.23160, in this natural fixed-dimensional box version (balls in the transverse hyperplane are equivalent up to dimension constants).

Let \(\Phi(x,y)\) be a fixed smooth real phase on fixed open neighborhoods of a compact product region, and \(a(x,y)\) a smooth compactly supported amplitude. On its support, suppose the full mixed matrix \(A=\partial_x\partial_y\Phi\) is invertible and its slow-slow block \(B=\partial_{x_s}\partial_{y_s}\Phi\) is invertible, with both smallest singular values uniformly bounded below by \(c_0>0\). Then there are \(C,\beta>0\), uniform in \(h\) and the permitted porous sets, such that
\[
 \left\|\mathbf1_{X_h}(2\pi h)^{-d/2}
        \int e^{i\Phi(x,y)/h}a(x,y)\mathbf1_{Y_h}f(y)\,dy\right\|_{L^2_x}
       \le Ch^\beta\|f\|_{L^2_y}.
\tag{1}
\]
The constants may depend on fixed phase/amplitude seminorm bounds, support size, dimension, porosity and transversality constants. For constant bilinear \(\Phi=x^TAy\) with invertible \(A\), if \(B\) is singular, then for every fixed \(1/2<\sigma<1\) and sufficiently small fixed porosity constant there exist allowed bounded anisotropically porous sets and test functions for which a bound of type (1) with \(\beta>0\) fails. This necessity is for the universal class of sets, not a claim about a particular fixed physical stratum when the pivot vanishes.

## 1. Slow shears and anisotropic thickening

For bounded coefficients \(s\in\mathbb R^{d-1}\), the volume-preserving shear \(S(x_1,x_s)=(x_1,x_s+s x_1)\) preserves the anisotropic porosity, with smaller uniform constants and a fixed-factor enlargement of the lower scale. Here is the query-line detail: a horizontal segment in transformed coordinates pulls back to a slanted segment of bounded slope. Use the horizontal line through its pulled-back center, take its central subsegment of length \(\eta l\), and find the original empty box there. The transformed height of that center differs from the requested horizontal line by at most \(\|s\|\eta l/2\). Choose \(\eta>0\) sufficiently small depending only on the shear bound and \(\nu,\alpha,d\); because \(l\le1\), \(\|s\|\eta l\ll\nu(\eta l)^\alpha\) uniformly. A smaller transformed axis-aligned box centered at the same first coordinate on the requested horizontal segment has inverse lying in the original empty box: fast width is reduced by a uniform factor, slow height error is the preceding shift plus bounded slope times the fast width. Its side lengths are fixed fractions of \(l,l^\alpha\). Apply the original porosity at scale \(\eta l\ge h^\sigma\). This explicitly treats the slanted preimage and does not assume sheared holes alone suffice for line porosity.

Choose \(A_0>1/2\) close enough to \(1/2\) that \(A_0<\sigma\), and write \(B_0=\alpha A_0\). Choose
\[
 \max\{B_0,(d+2)/(2(d+3))\}<\theta<1-A_0.
\tag{2}
\]
This is possible since \(\alpha<1\) and both lower endpoints are strictly below \(1/2\) when \(A_0\) tends to \(1/2\). In particular \(\theta<1/2<A_0\). Smooth masks equal to one on the respective sets, bounded between zero and one and supported in their \(O(h^{A_0})\) fast/\(O(h^{B_0})\) slow thickening, follow from convolution of slightly enlarged indicators with rescaled compact mollifiers. A derivative with \(j\) fast and \(k\) slow factors costs at most \(C_{jk}h^{-A_0 j-B_0 k}\). After any of the bounded slow shears above the support of such a mask lies in a fixed-multiple anisotropic thickening of the original sheared set: \(h^{A_0}\le h^{B_0}\), so the additional slow thickness from the shear is harmless. No derivative estimate on the transformed masks is needed in the small-block argument.

The projection onto the fast axis of the portion of a sheared thickened set lying in any slow box of side \(O(h^\theta)\) is uniformly porous on all scales \([C h^{A_0},1]\). Apply the sheared porosity to a requested fast segment on the middle slow plane of this box (first shrink centrally by a fixed factor to ensure the hole lies inside the segment). For \(l\ge C h^{A_0}\), sufficiently large fixed \(C\) makes the fast hole width dominate the fast thickening. Its slow sides \(\gtrsim l^\alpha\) dominate both the slow box and the slow thickening since \(\theta>B_0\). The shrunken hole projects to a fast subinterval omitted by the entire support in the box. All original required scales exceed \(h^\sigma\) for small \(h\).

## 2. A nonseparable block becomes a product by a slow Schur-complement shear

Split the fixed support into finitely many compact product patches sufficiently small that the full mixed Hessian differs from one fixed invertible matrix there by less than half its smallest singular value. The slow block stays invertible with uniform bounds as well. A fixed partition of the amplitude takes care of these patches. Partition **all** coordinates on both shores into smooth overlapping isotropic cells of side \(O(h^\theta)\), with uniformly bounded overlap. Multiply the smoothed porous masks by the corresponding cell cutoffs; derivatives cost at most \(h^{-A_0}\) per factor by (2). Let \(T_{j\ell}\) denote the resulting cell-pair operator of the original phase and amplitude.

For one cell pair centered at \(x_0,y_0\) freeze the mixed Hessian \(A_*=\partial_x\partial_y\Phi(x_0,y_0)\), and remove the pure separated terms \(\Phi(x,y_0)+\Phi(x_0,y)-\Phi(x_0,y_0)\) by unitary multiplication. The remaining phase is
\[
       (x-x_0)^T A_*(y-y_0)+O(h^{3\theta})
\]
by integrating the mixed derivative over the two line segments. Replace the amplitude by its constant value at the centers, with error \(O(h^\theta)\) inside the cells. The Hilbert–Schmidt errors of these two replacements are respectively
\[
    O(h^{(d+3)\theta-(d/2+1)}),\qquad O(h^{(d+1)\theta-d/2}),
\tag{3}
\]
since the cell-pair volume has square root \(O(h^{d\theta})\) and the kernel normalization is \(h^{-d/2}\). Both exponents are positive by (2).

Write the block matrix of the frozen bilinear phase as
\[
      A_*=\begin{pmatrix}a_*&b_*^T\\ c_*&B_*\end{pmatrix}.
\]
The exact identity
\[
 x^TA_* y
  =(a_*-b_*^TB_*^{-1}c_*)x_1y_1+
     (x_s+B_*^{-T} b_* x_1)^T B_*
                       (y_s+B_*^{-1}c_* y_1)
\tag{4}
\]
uses only slow shears of the kind above. The scalar Schur complement \(a_*-b_*^TB_*^{-1}c_*\) is uniformly nonzero since \(\det A_*=\det B_*\) times that scalar; all shear coefficients are uniformly bounded. Apply the linear shears, translating at the cell centers. They preserve Lebesgue volume. The images of the cells have isotropic coordinate extent \(O(h^\theta)\) with bounded constants. By §1, their respective projected fast support sets are one-dimensionally porous at scales \([C h^{A_0},1]\). The tensor product in (4), after insertion of these fast projections, bounds the norm of the original masked bilinear block. The slow Fourier factor is \(L^2\)-bounded (Plancherel with invertible matrix \(B_*\)); no loss from Hilbert–Schmidt integration in slow variables is taken. In the fast factor rescale each cell by \(h^\theta\). Its effective Planck parameter is \(h'=h^{1-2\theta}/|a_*-b_*^T B_*^{-1}c_*|\). Choose
\[
       \tfrac12<q<\min(1,(A_0-\theta)/(1-2\theta)).
\]
The rescaled fast sets are porous at scales \([(h')^q,1]\) for small \(h\), because the strict exponent inequality absorbs the fixed constants. The relaxed-scale one-dimensional FUP of Dyatlov–Jin–Nonnenmacher, *Control of eigenfunctions on surfaces of variable curvature*, arXiv:1906.08923, Proposition 2.10, applies on the two shores with lower scale exponent \(q\) and upper exponent 0; their complementary exponent intervals have overlap \(2q-1>0\). Thus each bilinear block has \(O(h^{\beta_1})\) norm for some uniform \(\beta_1>0\). The errors (3) yield
\[
                         \|T_{j\ell}\|\le C h^{\beta_2}
\tag{5}
\]
for a fixed \(\beta_2>0\).

## 3. Cotlar for the original nonseparable phases

In \(T_{j\ell}^*T_{j'\ell'}\), the output cells \(j,j'\) must be within a fixed index distance on each coordinate or the product is zero. When the input cells are far at index distance \(D\), their points satisfy \(|y-y'|\ge c D h^\theta\). On the chosen small product patch, the full mixed matrix is uniformly close to a fixed invertible matrix, so
\[
       |\nabla_x[\Phi(x,y')-\Phi(x,y)]|\ge c|y-y'|.
\]
This follows by integrating the mixed Hessian along the \(y\)-segment inside the patch, using the fixed-matrix lower singular value. The analogous estimate for the gradient in \(y\) holds on interchanging the shores by the same reasoning. Higher \(x\) derivatives of the phase difference are \(O(|y-y'|)\); thus the coefficients and fixed-order derivatives of the nonstationary integration-by-parts vector field
\(\nabla_x[\Phi(x,y')-\Phi(x,y)]/|\nabla_x[\Phi(x,y')-\Phi(x,y)]|^2\)
are \(O(|y-y'|^{-1})\). All intermediate mask derivatives cost at most \(h^{-A_0}\) per factor. With \(h^{-d}\) kernel prefactor, compact supports and \(M_0\) integrations by parts give norm bound
\[
       C_{M_0}h^{-d}(h^{1-\theta-A_0}/D)^{M_0}.
\tag{6}
\]
Schur integration on the fixed compact region gives the norm estimate. This treats the true coupled phase and does not select a coordinate whose derivative may cancel. Analogously \(T_{j\ell}T_{j'\ell'}^*\) vanishes for far input indices and satisfies (6) for far output indices. The positive exponent \(1-\theta-A_0\) from (2) permits arbitrarily high power decay in \(h\) and index separation. For bounded index distance use (5). The square-root sums required by Cotlar–Stein over the \(2d\)-dimensional indices are \(O(h^\beta)\) for some \(\beta>0\): in either product the overlapping cell indices in one shore have bounded multiplicity, and the other shore is summable by taking \(M_0\) sufficiently large. This bounds the sum of all cells. Sum the original finitely many product patches. Finally restrict to \(X_h,Y_h\), where the smoothed masks are one. This proves (1).

## 4. Sharp linear failure at a singular slow pivot

Take constant invertible \(A\) with \(\det B=0\). Then \((A^{-T})_{11}=0\) by the cofactor formula. Fix \(\sigma\in(1/2,1)\) and boxes
\(X_h=Y_h=[-\gamma_0 h^\sigma,\gamma_0 h^\sigma]\times[-1,1]^{d-1}\)
with sufficiently small constant \(\gamma_0\). They meet the given anisotropic porosity for some fixed positive porosity constant at every scale \(l\in[h^\sigma,1]\): on any horizontal segment, the occupied fast width is at most \(2\gamma_0 h^\sigma\le 2\gamma_0 l\), leaving an empty subinterval of fixed fractional width, and all slow coordinates there are empty. Choose normalized input \(h^{-\sigma/2}g(y_1/h^\sigma)\,q(y_s)\) with fixed smooth compactly supported normalized factors supported inside these boxes. Its usual semiclassical Fourier transform concentrates as \(h\to0\) on momentum scales \(\xi_1=O(h^{1-\sigma})\), \(\xi_s=O(h)\), in the sense that any fixed sufficiently large multiple of these rectangles captures arbitrarily high mass. The bilinear operator with constant \(A\) is this transform evaluated at \(A^T x\), up to a constant determinant normalization. Because \((A^{-T})_{11}=0\), the output fast coordinate is \(O(h)\) on these momentum rectangles, inside \(X_h\) eventually; its slow coordinates are \(O(h^{1-\sigma})\), also inside. Thus the product of the original input projection, bilinear transform and output projection has norm bounded below by a positive constant (indeed approaching its unrestricted normalization). One fixed smooth amplitude equal to one on the product of these bounded supports suffices. For \(\sigma\ge1\) the theorem's positive part still follows by choosing \(A_0<1\); the sharp failure is asserted already on the practically relevant interval \(1/2<\sigma<1\), not every stricter scale range.

The preceding result therefore removes the mathematical separability restriction of TRACE1425 when the actual chart transitions have an invertible complementary slow block, and identifies the linear obstruction to dropping this matching condition entirely. No unproved smooth straightening of the native invariant foliations, no microlocal propagation through adaptive stopping, and no actual full cold BGS or J₂ conclusion is part of this theorem.
