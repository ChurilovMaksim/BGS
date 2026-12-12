# An exposed winding frequency for all clocks, including bare scalar returns

**BGS-TRACE-618.** 12 December 2026. **Exact scalar arithmetic, not an asymptotic size estimate.** This uses the genuine four compatible one-step fibres, not a phase average, a norm comparison, or a perturbative expansion in the coupling. It includes every odd dimension at least three and every positive integer clock. A [separate interpolation lemma](physical_native_rational_admissible_tests.md) produces fixed admissible tests arbitrarily close to the canonical first test. It does not show that the canonical undeformed Fourier samples are algebraic or that an exact nonzero scalar survives in a limit.

## 1. Statement

Use the raw modular Weyl convention of the [signed four-fibre identity](physical_native_four_fibre_cross_color.md). For \(a,b\in\{0,1\}\) let
\[
 A_{ab}=\sum_{k,l}c_{kl}(-1)^{ak+bl}T_N(l,k),\qquad
 K_{ab,m}(t)=\left|\mathrm{Tr}\,(e^{iNt A_{ab}}M_N)^m\right|^2
\]
for real \(t\), and define the full-root signed cross-color subtotal
\[
 D_m(t)=\tfrac34 K_{00,m}(t)-\tfrac14(K_{01,m}(t)+K_{10,m}(t)+K_{11,m}(t)).
\tag{1}
\]
The two bits in \(ab\) are the **position and momentum half-shifts** in that order. In the winding-character convention the corresponding character is \((b,a)\); the common metaplectic and half-translation phases drop out of each squared trace. The pin is \(00\). For any real \(t\) the expressions are algebraic-coefficient exponential polynomials, with the conjugated factor continued by its opposite frequencies if a complex parameter is considered. Their physical periodic-orbit interpretation is needed only at the literal coupling.

**Theorem.** For every odd \(N\ge3\) and every nonzero real algebraic \(t\), in particular \(t=10^{-80}\), the family
\[
                         1,\ D_1(t),D_2(t),\ldots
\tag{2}
\]
is linearly independent over \(\overline{\mathbb Q}\). More strongly, any finite algebraic linear combination of the \(D_m(t)\) with last nonzero coefficient at \(m=M\) lies outside the algebraic linear span of
\[
              1,\quad K_{00,j}(t),\ K_{01,j}(t),\qquad 1\le j\le M.
\tag{3}
\]
There are no restrictions on \(S^m\bmod N\), prime factors of \(N\), or the size of \(m\).

In particular, for a nonzero admissible TRACE-005 test \(b_0\) with \(|\widehat b_0(r)|^2\in\overline{\mathbb Q}\) for all rational \(r\), the actual scalar
\[
 N^{-2}\sum_{m\ge1}|\widehat b_0(m/N)|^2D_m(10^{-80})
\tag{4}
\]
is transcendental for every such \(N\) with at least one participating positive clock, thus for all sufficiently large odd \(N\). This is the exact smoothed four-color difference of the four normalized pair tests; the self-label and finite-CUE terms cancel in the difference. Since \(b_0\ge0\), \(\widehat b_0(0)>0\) and \(m=1\) participates eventually. One may also delete any clocks or restrict to the Heisenberg band provided some positive weight remains. The theorem does not establish a sign, a lower bound uniform in \(N\), a nonzero primitive-only sum, or a failure of signed TRACE-005 cancellation.

## 2. A strict separation of the two generator widths

Write \(\Delta_a=\lambda_{\max}(A_{a0})-\lambda_{\min}(A_{a0})\). We prove
\[
                     \Delta_1-\Delta_0>1/N^2.
\tag{5}
\]
For either \(a\), flipping \(b\) negates each off-diagonal entry along the Jacobi path or paths, without changing the diagonal. The bond at \(j\) uses the raw modular midpoint \((j+\overline2)/N\), with \(\overline2=(N+1)/2\); the common bond at midpoint \(0\bmod1\) vanishes in both \(a\) cases. Thus the graph is a forest of paths and an alternating diagonal sign gauge gives exact unitary equivalence within each \(a\) group. The \(a=1\) graph is a **single path even if \(7\mid N\)**: its raw midpoint amplitude is proportional to \((1+\cos7\theta)(1-\cos\theta)\) on the odd grid, with first factor strictly positive and the second zero only at 0.

Below we use the exact raw coefficient cap \(\sum_{k,l}(|\Re c_{kl}|+|\Im c_{kl}|)=593/500<2\), with \(\max(|k|+|l|)=9\). This follows by expanding the raw symbol in [the fixed model](fixed_model_symmetry_theorem.md) §1, as in [the pinned Abel calculation](pinned_abel_second_order.md); the accompanying interval replay recomputes all 32 modes. Hence \(\|A_{ab}\|_{\rm op}\le593/500\) without any non-aliasing assumption.

### 2.1. A polynomial gain at the lower edge for \(N\ge1040\)

Use \(\theta=2\pi j/N\), \(c=1+\cos\theta\), \(u=1+\cos7\theta\), and \(\delta_7=1-\cos(7\pi/N)\). The unshifted diagonal is
\[
 d(\theta)=.9-(1-\cos7\theta)[1-(1+\cos\theta)(.1+.01\sin\theta)]\le.9.
\]
Thus \(d+1.1\ge u+.09(2-u)c\). Its two neighbouring absolute entries are \((1+\cos7(\theta\pm\pi/N))(1-\cos(\theta\pm\pi/N))/200\). Their sum is at most \(.02[1+\cos7\theta\cos(7\pi/N)]\le.02(u+\delta_7)\). The lower Gershgorin bound after adding \(1.1\) is therefore at least
\[
                    .98u-.02\delta_7+.09(2-u)c .
\]
When \(|\theta-\pi|\le\pi/7\) odd \(N\) implies \(u=1-\cos(7(\theta-\pi))\ge\delta_7\). The display is then at least \(.96\delta_7>220/N^2\), by \(1-\cos z\ge z^2/2-z^4/24\) for \(0\le z\le1/40\). Otherwise \(c\ge1-\cos(\pi/7)\ge 2/49\). The display is increasing in \(u\) and its value at zero is at least \(.18(2/49)-.02(7\pi/N)^2/2>220/N^2\). The position-shifted diagonal at site 0 equals \(-1.1\), hence
\[
             \lambda_{\min}(A_{00})>-1.1+220/N^2,\qquad
             \lambda_{\min}(A_{10})\le-1.1.
\tag{6}
\]
The latter inequality holds for all odd \(N\ge3\).

### 2.2. The upper edge is insensitive to the half-position shift up to exponential error

For \(N\ge1040\) put \(H=A_{00},\ \Lambda=\lambda_{\max}(H)\). We first show \(\Lambda>.927\). Choose four sites \(\lfloor3N/7\rfloor+r\), \(r=-1,0,1,2\), with magnitudes \((1,2,2,1)/\sqrt{10}\) and phases aligning all three neighbouring hoppings. The mean square of \(r-\{3N/7\}\) under the squared magnitudes is at most \(.9\), by convexity and the two endpoints. The averaged diagonal is therefore at least \(.9-.9(14\pi)^2/(2N^2)>.899\). At the three ordinary midpoints the angles are within \(4\pi/N\) of \(6\pi/7\). Hence \(1+\cos7\theta>1.996\) and \(1-\cos\theta>1.8\) there. The Rayleigh quotient is \(>.899+(8/5)\cdot1.996\cdot1.8/200>.927\).

Use momentum indices \(p\bmod N\) in the basis \(e(pj/N)\) with \(e(x)=\exp(2\pi ix)\). Put \(e^{i\alpha_0}=(-3+4i)/5\) and
\[
 W(q)=2\sin(\pi q)\cos(7\pi q)=\sin(8\pi q)-\sin(6\pi q),\qquad
 C=\tfrac12(e^{-i\alpha_0}S_++e^{i\alpha_0}S_-),
 \quad (S_+u)(j)=u(j+1),\quad S_-=S_+^*.
\]
Then \(W(q)^2=(1+\cos14\pi q)(1-\cos2\pi q)\) and
\[
 H=d+\tfrac1{100} W C W+E,\qquad \|E\|_{\rm op}\le 10/N^2 .
\tag{7}
\]
Here \(W\) acts by multiplication in position. Indeed, the exact off-diagonal uses \(W((j+1/2)/N)^2\); the product uses \(W(j/N)W((j+1)/N)\). At \(x=(j+1/2)/N,\ h=1/(2N)\) the difference is bounded by
\[
 \big|W(x-h) W(x+h)-W(x)^2\big|
 \le(\|W\|_\infty\|W''\|_\infty+\|W'\|_\infty^2)h^2
 \le 396\pi^2 h^2 ,
\]
using the central second difference plus the product of the two first differences. Multiplication by \(1/200\) per off-diagonal followed by the row-sum bound proves (7).

Let \(\beta=\alpha_0/(2\pi)+1/2\bmod1\), and \(I=\{p:\|p/N-\beta\|_{\mathbb R/\mathbb Z}\le1/4-4/N\}\). For a vector supported on \(I\) in momentum, \(W\) shifts support by at most 4 sites and \(C\) is nonpositive on this enlarged arc. By (6) and (7), the compression \(H_I\) has spectrum in \([-1.1,.901]\).

Every term of \(H\) shifts momentum by \(k\) with \(|k|\le9\). Put the cut at \(p_*=\lfloor N\beta\rfloor\) and choose representatives \(p_*,\ldots,p_*+N-1\). Let \(J\) multiply by \((-1)^p\) in that branch. Off the cut, \(JHJ\) multiplies the \(k\)-shift by \((-1)^k\), the exact new coefficient in \(A_{10}\). Across the cut both endpoints are within cyclic distance 9 of \(p_*\). With \(P\) the projection onto this latter strip, \(A_{10}-JHJ=P(A_{10}-JHJ)P\), of norm at most 4.

For an exact unit top eigenvector \(v\) of \(H\) take \(K=\lfloor N/40\rfloor\). Since \(9K+10+4\le N/4\), every product path of length at most \(K\) arriving in \(P\) remains entirely within \(I\). Thus for every polynomial \(R\) of degree \(\le K\),
\[
                 R(\Lambda)Pv=P R(H_I)P_Iv .
\]
Use \(R(x)=T_K((2x+.199)/2.001)\), the first-kind Chebyshev polynomial after mapping the compression interval onto \([-1,1]\). Its modulus there is at most 1, while \((2\Lambda+.199)/2.001>2053/2001>(5/4+4/5)/2\). Therefore \(R(\Lambda)>(5/4)^K/2\), so \(\|Pv\|\le2(4/5)^K\). Testing \(A_{10}\) at \(Jv\) gives
\[
          \Lambda-\lambda_{\max}(A_{10})\le16(4/5)^{2K}
                                    <\frac{200}{N^2}\qquad(N\ge1040).
\tag{8}
\]
For the last strict inequality check \(16(4/5)^{52}(40\cdot27)^2<200\); for \(K\ge26\) the analogous expression \(16(4/5)^{2K}(40(K+1))^2\) decreases since \((4/5)^2(28/27)^2<1\). Combining (6) and (8) gives the stronger gain \(20/N^2\) on this range. This analytical branch does not depend on the finite interval computation.

### 2.3. Exact interval validation for \(3\le N<1040\), \(N\) odd

Here is the complete error budget for the [accompanying standard-library integer replay](../../computations/verification/replay_native_four_fibre_all_odd.py). It returns an exact lower bracket for \(N^2(\Delta_1-\Delta_0)\) strictly exceeding 1 in all 519 cases, with minimum bracket \(21090841018317/15625000000000\) at \(N=3\). No floating-point eigensolver or unproved eigenvalue table enters.

Set \(S=10^{16}\). The replay brackets \(\pi\) between \(p=31415926535897932384626/10^{22}\) and \(p+10^{-22}\) by the alternating series in Machin's identity \(\pi=16\arctan(1/5)-4\arctan(1/239)\). The degree-34 Taylor polynomials of sine and cosine at \(2p/N\) have evaluation error relative to \(2\pi/N\) bounded by \(10^{-22}+2.1^{35}/35!<1/S\) per coordinate. After flooring \(S\) times each value and dividing by \(S\), the complex root error is at most \(3/S\). Starting at 1, successive complex multiplication by this approximate root and flooring each coordinate to the same grid gives errors \(e_{j+1}\le(1+3/S)e_j+5/S\). Hence \(e_j\le6j/S\) for \(j\le1040\) by induction.

For \(h=+1,-1\) the diagonal in raw grid coordinates uses \(u=h\cos7\theta,\ c=h\cos\theta,\ y=h\sin\theta\):
\[
 u-.1+(1-u)(1+c)(.1+.01y).
\]
The bond magnitude uses \((1-u)(1+c)/200\) at \(k=j+(N+1)/2\bmod N\) in place of \(j\). Starting just after the common zero bond gives the exact tridiagonal path after removing phases. Over \([-2,2]\) in each variable the diagonal and bond polynomials have sums of absolute partial derivatives below \(3\) and at most \(.03\), respectively. The replay evaluates each at the approximate roots by exact integers, flooring only the final value to the same grid. Thus each matrix has operator error bounded by the maximum row sum of errors, at most \((4\cdot6\cdot1040+3)/S<10^{-10}\). Additional zero bonds when \(7\mid N\) cause no problem; even perturbing a zero bond by this bound is allowed.

For the resulting integer matrix (multiply by \(S\)), with diagonal \(d_j\) and squared bonds \(t_j^2\), start at integer \(x\) and form \(p_0=x-d_0\), then
\[
                p_j=x-d_j+\left\lfloor -t_{j-1}^2/p_{j-1}\right\rfloor
\]
while the preceding pivot is positive. If all pivots are positive, the exact pivots of \(xI-H_{\rm int}\) dominate them by monotonicity on the positive half-line, so \(\lambda_{\max}(H_{\rm int})<x\). Otherwise the exact pivots at \(x-1\) are no larger than their computed counterparts until the first nonpositive pivot, by the same monotonicity and the one-unit slack. Hence \(\lambda_{\max}(H_{\rm int})\ge x-1\) in this case. Bisection starts at \([-2S,2S]\), valid by the coefficient cap and perturbation bound, uses these two updates, and terminates at width \(\le10^8\); endpoints are padded by \(S10^{-10}\) for the matrix error.

Take the padded upper brackets \(a,b\) for \(S\lambda_{\max}(A_{00})\) and \(S\lambda_{\max}(-A_{00})\), and the padded lower bracket \(c\) for \(S\lambda_{\max}(A_{10})\). Negating the matrix does not affect the bond squares. Using the second inequality of (6), the exact test is \(N^2(c+1.1S-a-b)>S\), which succeeds throughout the finite range. Together with the analytical branch this proves (5).

## 3. The two coefficients at the exposed edge cannot cancel

The following is the one-entry non-Archimedean degeneration of frozen_algebraic_spectral_simplicity.md §§1,3, here rechecked for the half-position shift and extended to the sum of the two momentum signs. Denote \(A=A_{10}\) and order its single path to give \(A_{11}=DAD\), \(D_{jj}=(-1)^j\), \(0\le j<N\). This irreducible Hermitian path has simple eigenvalues, by the elementary three-term recurrence. For an eigenvalue \(a\) let \(P_a\) be its algebraic spectral projector, and let \(C=M_N\) or \(M_N^*\) in this same path order. We show
\[
 \mathrm{Tr}(P_a C)\ne0,\qquad
 \frac{\mathrm{Tr}(P_a D C D)}{\mathrm{Tr}(P_a C)}
                        \equiv 1 \pmod{\mathfrak m}
\tag{9}
\]
at a common valuation above \(1+2i\), with residue characteristic 5. The adjoint case is proved directly, not by assuming complex conjugation preserves the chosen place.

Normalize the valuation \(\nu(5)=1\) and work in a finite extension containing all relevant entries, eigenvalues and a scalar \(\sigma\) of valuation \(-3/4\). In the increasing path order \(B=1000 A\) has upper and lower entries \((-3-4i)r_j,(-3+4i)r_j\) of valuations \(\nu(r_j),2+\nu(r_j)\), and diagonals of valuation at least 1. For the nonmissing bonds
\[
 r_j=-\frac{(z^7+1)^2(z-1)^2}{4z^8},
 \qquad z=e((x_j+\overline2)/N)\ne1,\qquad 0\le\nu(r_j)\le1/2.
\]
Indeed \(z^7+1\) is a unit since the reduction of \(z\) has odd order. For \(z-1\) the valuation is zero unless \(z\) has order \(5^s\), when it is \(1/(4\cdot5^{s-1})\). This follows by reduction of the prime-to-five part or, in the pure case, the product of the primitive \(5^s\)-th factors evaluated at 1. No exclusion of \(7\mid N\) remains.

Let \(G=\mathrm{diag}(g_j)\) with \(g_0=1,\ g_{j+1}=g_j/(\sigma B_{j,j+1})\). Its valuations strictly increase by at least \(1/4\). Then \(B'=\sigma G^{-1}BG\) is integral and reduces to the single upper nilpotent shift. Its eigenvalues reduce to zero. Choose corresponding right and left eigenvectors \(x,y^T\) with integral entries and nonzero reductions separately. They reduce to unit multiples of \(e_0,e_{N-1}^T\), respectively. Since the eigenvalue is simple, \(y^Tx\ne0\) and \(P_a=Gxy^TG^{-1}/(y^Tx)\). Every entry of \(\sqrt N C\) is a valuation unit. The matrix \(g_{N-1}G^{-1}(\sqrt N C)G\) reduces to a single nonzero entry at row \(N-1\), column 0. Contracting with \(y^T,x\) gives a nonzero reduction. Inserting \(D\) on both sides preserves that reduction since \((-1)^{N-1}=1\). This proves (9).

Let \(a_+,a_-\) be the largest and smallest eigenvalues of \(A\). For \(C\) define
\[
 h(C)=\mathrm{Tr}(P_{a_+} C)\,\mathrm{Tr}(P_{a_-} C^*).
\]
In the squared trace the maximal frequency \(Nm\Delta_1\) requires \(m\) copies of the top eigenvalue and \(m\) copies of the bottom one, a unique choice on each side. For each rank-one spectral projector \(P_a\), one has \(\mathrm{Tr}((P_a C)^m)=(\mathrm{Tr}(P_a C))^m\) by direct multiplication. Thus its coefficient in (1) is exactly
\[
 -\tfrac14\big(h(M_N)^m+h(DM_ND)^m\big).
\tag{10}
\]
The two terms with \(a=0\) cannot reach this frequency by (5); the shifted projectors for the second term with \(a=1\) are \(D P_a D\). By (9), \(h(M_N)\ne0\) and \(h(DM_ND)/h(M_N)\equiv1\bmod\mathfrak m\). Hence the parenthesis divided by \(h(M_N)^m\) reduces to \(2\ne0\) for **every** \(m\). This proves that the upper frequency survives exactly.

## 4. Scalar consequence at the fixed literal coupling

With last coefficient at clock \(M\), the exposed frequency \(NM\Delta_1\) exceeds all upper frequencies of earlier \(D_m\)'s and of (3). Its coefficient is nonzero by (10). Group all equal frequencies of the remaining terms: they are algebraic, and their coefficients algebraic. At any nonzero algebraic \(t\), the numbers \(i t\nu\) for distinct frequencies \(\nu\) are distinct algebraic numbers. Lindemann–Weierstrass in the distinct-exponent form used in physical_native_four_fibre_cross_color.md proves (2)–(4), including any algebraic additive constant. This is independence over the algebraic numbers, **not algebraic independence**. It says nothing about approximate cancellation among the clocks or the asymptotic value of (4). The frequency separation in this proof refers to the coupling variable, not a lower gap bound for the Floquet eigenphases.
