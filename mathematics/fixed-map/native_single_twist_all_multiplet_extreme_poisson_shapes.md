# Poisson limits of simultaneous rare multiplet shapes across an actual, single-twist Floquet tower

Use the single-rooted-twist joint coupling of native_single_twist_all_level_independent_whole_cue_spectra.md, SHA256 fad43f2bf3f9312b79fc73948bd30b650b2688a79363e0bbf28be8510cfff4e6 (J). In particular there is one literal coupling \(10^{-80}\), one common compatible clock \(m\), and **one** twist \(\theta\) sampled in the physical periodic grid \(\Theta_m\) conditioned on an arbitrary sharp rectangle of widths at least \(w\). Let \(n_1<\cdots<n_L=M\) be distinct sufficiently large levels \(41^j\), with \(L\to\infty\). Take the parameters in J(1) with
\[
                        M(LM)^{1/3}e^{-x}\longrightarrow0.                \tag{1}
\]
For example J's explicit \(m\ge\lceil(1+\log(1/w))\exp\exp(M^{12})\rceil\) permits this. No independently selected twists at the different levels and no spectral origins are required for the spacing-and-level conclusion below.

Fix any finite set \(\mathcal K\) of integers \(k\ge2\). At each level \(n=n_j\), order *all actual eigenphases* on the circle, in turns; extend periodically by \(\phi_{i+n}=\phi_i+1\). Ignore \(n<k\). For each \(i=1,\ldots,n\) form the \(k\)-point shape of \(k\) **consecutive** phases
\[
 b_{n,k}=n(Ln)^{1/(k^2-1)},\qquad
 \mathbf y=b_{n,k}(\phi_{i+1}-\phi_i,\ldots,\phi_{i+k-1}-\phi_i).
\]
Its marks are the level \(u=j/L\) and its order \(k\). In the moving limit the resulting processes, one for each \(k\in\mathcal K\), converge **jointly to mutually independent Poisson point processes**, with intensities on the (closed) ordered positive shape chamber
\[
 du\,c_k\,\Delta(0,y_2,\ldots,y_k)^2\,dy_2\cdots dy_k,\qquad
 c_k=\frac{(2\pi)^{k(k-1)}}{k!\prod_{p=0}^{k-1}(p!)^2}
                      \int_{[0,1]^k}\Delta(v)^2\,dv,\quad 0\le u\le1.  \tag{2}
\]
Here \(\Delta(t)=\prod_{a<b}(t_b-t_a)\). One may in addition mark a shape by its left endpoint on the circle if one first supplies one fresh uniform spectral origin *per level*, these origins independent across levels and independent of the twist; the intensities in (2) acquire the factor \(dz\), normalized Lebesgue measure on the circle. The unmarked angular version is invariant under separate phase shifts so it needs no such auxiliary origins. The physical eigenphase arrays need not have independent global scalar phases.

In particular for \(k=2\), \(c_2=\pi^2/3\): the smallest \(L^{1/3}n^{4/3}\)-rescaled nearest-neighbor gap across **all** these levels has limiting survival function \(\exp(-\pi^2 t^3/9)\) for \(t\ge0\). More generally if \(A_k=c_k\int_{0<y_2<\cdots<y_k<1}\Delta(0,\mathbf y)^2d\mathbf y\), the smallest \(b_{n,k}\)-rescaled consecutive \(k\)-span has survival \(\exp(-A_k t^{k^2-1})\). These minima for distinct fixed orders have independent limiting laws. This resolves arbitrarily fixed multiplet orders simultaneously at their *different* critical extra \(L^{-1/(k^2-1)}\) scales. It is not an extremal assertion for a single fixed zero twist, or a Heisenberg-clock assertion.

Classical background: [G. Ben Arous and P. Bourgade, *Extreme gaps between eigenvalues of random matrices*, Theorem 1.1](https://arxiv.org/abs/1010.1294) proves the single-Haar-matrix smallest-gap point-process law at \(n^{-4/3}\) in angular units. We do not claim that classical law or the use of determinant repulsion as new. A fixed-level weak limit alone cannot be summed over \(L\) levels at the new \(1/L\) probabilities. We give the needed uniform estimates, also separating coincident orders and overlapping clusters, directly from the finite CUE density, and then use J to return to the single physical twist.

## 1. Uniform finite-rank repulsion with the actual coefficient

For a single Haar \(U(n)\) matrix the \(q\)-point correlation density in turns is the determinant of the kernel \(\sum_{a=0}^{n-1}e^{2\pi i a(t-s)}\); this follows directly by integrating squared Fourier Vandermonde in Weyl's eigenangle density, using orthogonality of the Fourier modes. It vanishes when \(q>n\). For each fixed \(q\) and any points in an arc of diameter \(d\) with \(nd\le1\), subtract a common angle and lift into \([0,d]\). Then
\[
 \rho_{q,n}(\mathbf t)
   =n^{q^2}\Delta(\mathbf t)^2\,[c_{q,n}+O_q(nd)],\qquad
 c_{q,n}=\frac{(2\pi)^{q(q-1)}}{\prod_{p=0}^{q-1}(p!)^2}
       n^{-q}\sum_{0\le a_1<\cdots<a_q<n}\Delta(\mathbf a/n)^2.          \tag{3}
\]
In particular \(c_{q,n}\to c_q>0\) by an ordinary bounded Riemann sum (equal-index terms vanish), \(c_{q,n}\le C_q\), and \(\rho_{q,n}\le C_q n^{q^2}\Delta(\mathbf t)^2\). These are uniform up to arbitrary near collisions, not estimates that divide by the minimum gap.

For completeness, Cauchy--Binet gives a sum of squared \(q\)-row alternants \(\det(e^{2\pi i a_b t_j})\). Replace the \(j\)-th row by its divided difference on \(t_1,\ldots,t_j\): this extracts the exact determinant factor \(\Delta(\mathbf t)\). The divided difference of \(t^m\) is zero for \(m<j-1\) and is the complete homogeneous polynomial \(h_{m-j+1}(t_1,\ldots,t_j)\) otherwise. Indeed the divided difference of \(1/(1-tz)\) equals \(z^{j-1}/\prod_{h\le j}(1-t_hz)\), by induction, then compare powers. Hence \(|h_\nu|\le {j+\nu-1\choose j-1}d^\nu\). Applying the exponential series, and dividing row \(j\) by \(n^{j-1}\), its entries equal
\[
     (2\pi i\,a_b/n)^{j-1}/(j-1)!+O_q(nd)
\]
uniformly, because the whole nonconstant remainder after this scaling is bounded by \(C_q(e^{2\pi n d}-1)\). All scaled entries are bounded. By determinant multilinearity the squared scaled determinant differs from \((2\pi)^{q(q-1)}\Delta(\mathbf a/n)^2/\prod(p!)^2\) by \(O_q(nd)\), an **additive** bound not assuming separated frequencies either. Summing at most \(n^q\) terms and restoring \(\Delta(\mathbf t)^2 n^{q(q-1)}\) proves (3). Continuity covers collisions. This also supplies upper estimates at every union order used below.

## 2. One rare configuration per level, simultaneously for different orders

First use independent comparison Haar matrices at the distinct levels. For \(k\in\mathcal K\), temporarily count every positively circularly ordered \(k\)-tuple of distinct labels with span at most \(d_k=A/b_{n,k}\), where \(A\ge1\) is fixed. For sufficiently large \(L\), all these spans are below \(1/4\), so starting immediately after the unique large arc and then listing in increasing order counts an unordered short tuple just once, including across zero. Subtract the first point and write the other offsets as \(\mathbf y/b_{n,k}\). By the \(k-1\) volume variables and Vandermonde homogeneity, \(n^{k^2} b_{n,k}^{-(k^2-1)}=1/L\). Formula (3) thus gives the mean point intensity at a fixed level in these coordinates,
\[
 \frac1L \left(c_{k,n}+O_{k,A}\big((Ln)^{-1/(k^2-1)}\big)\right)
       \Delta(0,\mathbf y)^2\,d\mathbf y\,dz .                           \tag{4}
\]
There is no \(k!\) in this variable change because the other coordinates have been put in positive order; the \(1/k!\) already in \(c_k\) comes from ordering the Fourier frequencies. The smallest levels for which \(n<k\) have no such tuples and affect only finitely many summands for each fixed \(k\).

We bound the expected number of *ordered distinct pairs of short tuples*, in the same level, even for two different orders \(k\le h\) in \(\mathcal K\). For disjoint labels the positive-Gram principal determinant inequality \(\rho_{k+h}\le \rho_k\rho_h\) (Gram volumes or a Schur complement, with continuity for singular blocks) and (4) yield \(O_{\mathcal K,A}(L^{-2})\). For intersecting tuples let \(q\) be their total number of distinct labels. When \(k<h\) we have \(q\ge h>k\); when \(k=h\) the tuples are distinct and the small-arc ordering is unique, so \(q\ge k+1\). Anchor at a shared label. The \(k-1\) remaining points in the smaller-order tuple are within \(d_k\) of that anchor, and the other \(q-k\) within \(2d_h\), with \(d_k\le d_h\). The union lifts into one arc of length at most \(4d_h\); \(nd_h\to0\) uniformly. In (3) the \(k(k-1)/2\) internal differences of the small tuple are \(O(d_k)\), the rest \(O(d_h)\). After integrating the corresponding independent relative coordinates the resulting bound is
\[
 C n^{q^2}d_k^{\,k^2-1}d_h^{\,q^2-k^2}
     \le \frac C L (n d_h)^{q^2-k^2}
     \le C L^{-1-(q^2-k^2)/(h^2-1)} .                                   \tag{5}
\]
The possible choices/orderings/common labels cost fixed constants. No factor equal to the number of frequency levels or to a microscopic inverse spacing is lost. Shared lower-order patterns *inside* a larger rare cluster are included in this calculation; merely invoking independence of the Haar matrices would not separate different orders within a matrix. For all orders in the finite family there is a uniform \(\eta>0\) with the second factorial moment of the total short-tuple count at each level \(O(L^{-1-\eta})\). If a short ordered \(k\)-tuple is not consecutive in the whole spectrum, there is an extra eigenvalue between its extreme members. It then coexists with a different short \(k\)-tuple, obtained by substituting the extra point for one of its original members. Thus the expected number of discrepant tuples is at most that same factorial moment, and after summing all levels it tends to zero.

Now take any nonnegative continuous, compactly supported test on the disjoint union of the level, order, angle, and shape spaces, and let \(g=1-e^{-f}\). At one level the deficiency of its Laplace functional differs from the expected sum of \(g\) over all short tuples by at most their second factorial moment (the first two product Bonferroni inequalities). Deficiencies are \(O(1/L)\). Multiply these Laplace functionals over the **independent reference levels** and use (4)--(5). Since the levels are distinct, for each fixed \(k\), \(L^{-1}\sum_{j=1}^L |c_{k,n_j}-c_k|\to0\) (only boundedly many \(n_j\) can be small). Riemann sums in \(j/L\) give the exponential of minus the integral of \(g\) against (2) times \(dz\). This is the joint Poisson Laplace functional on a disjoint union, hence in particular gives independence of all the limiting orders. It gives vague point-process convergence including the boundary face \(y_2=0\), which has zero limiting mass.

## 3. Transfer of the entire extreme array to one physical twist

On J's simultaneous good event the full reference configurations at level \(n\) can be matched, after one rotation at that level, to the actual phases within \(\epsilon=e^{-x}\). With independent fresh origins per level, absorb these possibly spectrum-dependent rotations by conditional translation of an independent product-uniform vector, just as in J. Without angle marks the rotations cancel identically. On an additional event of probability \(1-o(1)\) every reference circular gap at *every* level is greater than \(4\epsilon\): indeed (3) for \(q=2\), applied to all near pairs, gives total unfavorable probability at most \(C\epsilon^3\sum_j n_j^4\le C M^4\epsilon^3=o(1)\) by the geometric tower and (1). Disjoint \(\epsilon\)-arcs then preserve the cyclic ordering under the simultaneous matching (and prohibit any physical ties on this event). Consecutive tuples match to consecutive tuples, even across a chosen seam. The angle mark costs at most \(\epsilon\); for each of the relative phase coordinates used in compact tests the discrepancy after scaling is at most \(2b_{n,k}\epsilon\le2M(LM)^{1/3}\epsilon=o(1)\). Equivalently lift all matched phases in cyclic order in the disjoint arcs; adjacent differences are then ordinary lift differences, including the cyclic copy. For a compactly supported test the number of relevant reference tuples in a fixed enlarged compact is tight by (4); any relevant physical tuple has its reference mate there. The modulus of continuity on that enlargement therefore shows convergence of the physical Laplace functional, despite the finite physical law being atomic. Boundedness of the Laplace functional suffices on the two exceptional events; no unsupported uniform high moments of the bad physical arrays are required.

For each fixed \(k\), integration on \(0\le y_2\le\cdots\le y_k\le t\) gives \(A_k t^{k^2-1}\) by homogeneity. Its boundary is null, so the no-point events for any finite list of such sets also converge. For \(k=2\), \(\int_{[0,1]^2}(v_2-v_1)^2dv=1/6\) gives the displayed constants. These are angular-spacing observables of a shared compatible physical base; there is no assertion of conditional-on-one-fixed-base randomness of the spacings themselves.
