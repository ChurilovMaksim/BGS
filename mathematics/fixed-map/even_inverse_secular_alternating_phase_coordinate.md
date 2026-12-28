# The missing coordinate for ordered even-dimensional reciprocal secular amplitudes

**Candidate, exact finite scope.** The odd inverse theorem BGS-TRACE-2072 does not extend to an unaugmented even-dimensional inverse. Here the defect is exactly one dimension everywhere; a single fixed and explicit angular coordinate removes it globally, not only near a regular spectrum. This is separate from reconstructing a spectrum using ordinary spectral weights or its gap-maximum curvature.

For \(N=2m\ge4\), fix \(0=t_1<t_2<\cdots<t_N<2\pi\), \(t_{N+1}=2\pi\), and set \(z_j=e^{it_j}\), \(P(z)=\prod_j(z-z_j)\), \(A_j=|P'(z_j)|^{-1}/\sum_l|P'(z_l)|^{-1}\). Odd labels and even labels alternate in positive order. Define the normalized admissible amplitude polytope
\[
 {\cal A}_N=\{A:\ A_j=B_{j-1}+B_j,\ B_i>0,\ \sum_i B_i=1/2\},
\]
using cyclic indices and the image of the **open** edge simplex. This is relatively open and convex in \(\sum A_i=1,\ \sum_{j\ {\rm odd}}A_j=\sum_{j\ {\rm even}}A_j\), of dimension \(N-2\). Indeed the adjacent-sum linear map on the full cycle has one-dimensional alternating kernel, its image is the parity-balanced hyperplane, and restriction to the affine half-mass slice has rank \(N-2\). The representation \(B\) is not asserted unique. Also let
\[
 \sigma=\sum_{l=1}^m(t_{2l}-t_{2l-1})\in(0,2\pi).
\]
**Theorem.** The map
\[
 (t_2,\ldots,t_N)\longmapsto (A,\sigma)
\]
is a real analytic diffeomorphism onto \({\cal A}_N\times(0,2\pi)\). In particular all fibers of the unaugmented \(A\) map are real analytically parameterized by the whole interval of \(\sigma\), without other branches, not merely generically. Replacing \(A\) by the root probability \(p_i=|P'(z_i)|^{-2}/\sum_j|P'(z_j)|^{-2}\) is equivalent by \(A_i=\sqrt{p_i}/\sum\sqrt{p_j}\). The extra coordinate cannot simply be omitted: two rotated, interlacing regular \(m\)-clocks have equal normalized \(A_j\) for any \(\sigma\), while their labeled union varies. At \(N=2\) one has \(A=(1/2,1/2)\) and \(\sigma=t_2\), so the conclusion extends.

**Moment equations.** Lagrange interpolation gives \(\sum_j z_j^h/P'(z_j)=0\), \(0\le h\le N-2\). Factoring each difference into its oriented sine and half-angle phase gives, with \(\epsilon_j=(-1)^j\),
\[
 \sum_j\epsilon_j A_j e^{ikt_j}=0,\qquad -m+1\le k\le m-1.
 \tag{1}
\]
The usual complex Vandermonde argument gives column independence for any at most \(2m-1\) distinct nodes in this consecutive band: multiply column \(j\) by \(z_j^{m-1}\), then use the initial square Vandermonde minor. We use BGS-TRACE-2071's positive adjacent-edge representation for actual \(A\), not convexity of an arbitrary reciprocal vector. Consequently any consecutive odd-length block has strictly positive alternating sum starting and ending with positive sign: it is the sum of its two boundary \(B\)'s.

**A positive interpolating polynomial.** Let \(v(t)=(1,e^{it},\ldots,e^{i(m-1)t})^T\). By (1),
\[
 T=\sum_{j\ {\rm even}}2 A_j v(t_j)v(t_j)^*
  =\sum_{j\ {\rm odd}}2 A_j v(t_j)v(t_j)^* .
\]
This \(m\times m\) matrix is positive definite, since either parity class gives an invertible square Vandermonde matrix and positive weights. The real trigonometric polynomial \(K(t)=v(t)^*T^{-1}v(t)\) is positive everywhere and has frequencies \(|k|\le m-1\). Within each parity class the matrix \(D\) with columns \(\sqrt{2A_j}\,v(t_j)\) is square invertible, \(T=DD^*\). Thus \(D^*T^{-1}D=I\) separately in each parity, i.e.
\[
 K(t_j)=1/(2A_j)\text{ for all }j,\qquad K_0=\operatorname{tr}(T^{-1})>0
 \tag{2}
\]
with normalized Fourier constant \(K_0=(2\pi)^{-1}\int_0^{2\pi}K(t)\,dt\). This is only elementary discrete quadrature linear algebra; no external inverse theorem is invoked.

**Everywhere invertible differential.** Suppose a tangent velocity \(h_j\), \(h_1=0\), has \(\dot A=0,\dot\sigma=0\). Differentiating (1) at \(k\ne0\) gives \(\sum_j\epsilon_j A_j h_j e^{ikt_j}=0\). Hence for every trigonometric polynomial \(f\) of degree at most \(m-1\),
\[
 \sum_j\epsilon_j A_j h_j f(t_j)= f_0 \sum_j\epsilon_j A_j h_j .
\]
In particular by (2),
\[
 \tfrac12\dot\sigma=\tfrac12\sum_j\epsilon_j h_j
   = K_0\sum_j\epsilon_j A_j h_j.
\]
Therefore the missing zeroth moment of the velocity vanishes as well. The full Vandermonde band has rank \(N-1\), and its kernel is spanned by the nonzero vector \((\epsilon_j A_j)_j\) by (1). Thus \(h_j\) is constant; anchoring gives \(h=0\). The derivative between equal dimensions is invertible, so the map is a local real analytic diffeomorphism.

**Properness and degree.** Consider any convergent subsequence of targets whose limit is inside the stated target, and pass to a subsequence of compact closed gap coordinates in the source. If at least one collision occurs, there are \(r\le N-1\) distinct limiting locations on the circle. Equation (1) forces the alternating signed mass sum on every coincident cluster to vanish, by the Vandermonde independence just proved. Cyclic clusters which cross the origin are viewed as one cyclic interval; integer frequencies and even \(N\) make sign and wrapping consistent. No cluster can be odd by the strict odd-block positivity at the interior target. Thus all clusters have even cardinality, including the possibility of just one cluster at the cut. In cyclic gap coordinates the positive limiting gaps then all have the same parity: between their endpoint cuts the number of repeated labels is even, so all surviving gap indices are congruent modulo two. In the one-cluster case the only positive gap has length \(2\pi\). As the total of all gaps is \(2\pi\), the limit of \(\sigma\), the odd-index gap sum, is either \(0\) or \(2\pi\), contradiction. Therefore no collision occurs and every preimage sequence with such convergent targets has an interior convergent subsequence. This proves properness. The image is nonempty, relatively open and relatively closed in a connected target, so the proper local diffeomorphism is onto. It is a covering: fibers are discrete compact, hence finite; shrink inverse neighborhoods at a fiber and use properness to exclude any remaining preimages approaching that same value. The target is convex, hence simply connected, and the domain is connected. The covering has one sheet. Local analytic inverses patch to the global inverse.

**Corollary for paired probes of an actual unitary.** For any \(m\)-dimensional simple \(U\), cyclic unit \(v\), and \(0<\phi<2\pi\), let \(U_\phi=(I+(e^{i\phi}-1)vv^*)U\). Write \(P_0(z)=\det(z-U)\), \(P_\phi(z)=\det(z-U_\phi)\). The elementary rank-one formula in the companion peak-curvature proof, also obtainable directly by the determinant lemma, gives exactly one perturbed root in each forward gap of the original spectrum. Label original nodes odd, perturbed even. The alternating gap sum is \(\phi\) by the determinant quotient and its range \((0,2\pi)\). The ordered reciprocal derivatives of the union polynomial \(P_0 P_\phi\) therefore determine both spectra up to a common scalar rotation, with no free missing angle once \(\phi\) is fixed. This applies when the unperturbed dimension is odd, including the actual simple native tower; the union has even dimension \(2m\).

More explicitly if \(w_i\) are the ordinary spectral weights of \(v\) at \(U\), define its **dual** masses
\[
 d_i=\frac{1/(w_i |P'_0(z_i)|^2)}
             {\sum_l 1/(w_l |P'_0(z_l)|^2)}
\]
and similarly \(d'_k\) at \(U_\phi\). They are the deterministic part of the terminal inverse-weight transform, not the ordinary masses. Evaluating the determinant quotient at a simple pole gives \(|P_\phi(z_i)|=2\sin(\phi/2)\,w_i|P_0'(z_i)|\); in the reverse direction the analogous identity holds at \(U_\phi\). Hence each unnormalized union reciprocal derivative is the corresponding unnormalized dual weight divided by the **same** \(2\sin(\phi/2)\). The two parity totals are equal by the zeroth equation in (1). Consequently the normalized union \(A\) is exactly \((d_1/2,d'_1/2,\ldots,d_m/2,d'_m/2)\). At fixed \(\phi\) the two ordered terminal-dual mass lists identify both spectra, and the ordinary original cyclic weights are then uniquely recovered by the displayed determinant residue. The admissibility condition for two arbitrary positive candidate **dual** lists is exactly the adjacent-sum polytope criterion on their half-interleaving: the necessity has been shown. For sufficiency, reconstruct the allowed interlacing support pair by the theorem. To realize the pair as a rank-one perturbation, let \(z_i\) be the odd nodes and \(\zeta_k\) the others. The residues
\[
 w_i=-\frac{P_\phi(z_i)}{(e^{i\phi}-1) z_i P'_0(z_i)}
\]
are positive real: write each chord as \(2i e^{i(t+s)/2}\sin((t-s)/2)\) in the ordered lifts. At the \(i\)-th odd node the sine quotient has one more negative factor above it in \(P_\phi\) than in \(P'_0\), and the complex factor before this signed sine quotient in \(P_\phi(z_i)/(z_iP'_0(z_i))\) is \(2i e^{i\phi/2}\). Dividing by \(-(e^{i\phi}-1)\) yields a positive real number. Partial fractions at \(\infty\) give \(P_\phi(z)/P_0(z)=1-(e^{i\phi}-1)\sum_i w_i z_i/(z-z_i)\), and evaluating at \(z=0\) gives \(\sum_i w_i=1\) since \(P_\phi(0)/P_0(0)=e^{i\phi}\). Hence \(U=\operatorname{diag}(z_i)\), \(v_i=\sqrt{w_i}\) realize precisely this pair by the determinant lemma. Its computed dual lists agree with the inputs by the preceding formula. This inverse assertion does NOT state that arbitrary candidate lists arise from the particular fixed nonlinear map; it is a finite unitary realizability classification.

**Scope and contrast.** Full amplitude positivity, parity balance, and the ancillary alternating gap phase are essential; an arbitrary probability simplex is not the even dual target. These dual data are not the two ordinary observer mass lists of the peak-curvature theorem; for ordinary masses there is a separate, unconstrained product-simplex inverse. No microscopic statistics, numerical value of native weights, uniform inverse stability at collision faces, external refereeing, or award-level novelty is inferred here.
