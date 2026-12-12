# Annular Bessel estimates through the physical square-root frequency

12 December 2026. Working proof for independent audit. Write M for **bgs_20261212_raw_mesoscopic_commutant.md**, R for **bgs_20261212_raw_synchronized_analytic.md**, E for **bgs_20261212_raw_synchronized_weyl_escape.md**, W for **bgs_20261212_exact_wiener_sector_harmonics.md**, C for **bgs_20261212_raw_synchronized_critical.md** (in particular C8's independent-date algebra); all conventions and physical inputs as there. The direct cone propagation below also specializes **bgs_20261212_raw_angular_rank_frontier.md** §2 to the unmasked commutant. We use the original fixed literal zero-character map in the results, with odd N tending to infinity.

## B1. Two statements and the distinction between annuli and balls

For \(\|X\|_{2,\mathrm{av}}^2=N^{-1}\operatorname{Tr}(X^*X)\) let \(QX=U_N X U_N^*\). The integer Weyls \(W_n\) in the square frequency window are orthonormal. For every fixed \(0<\delta<1\), every \(1\le R\le N^{1-\delta}\), and every \(QX=X\),
\[
 \sum_{R\le |n|\le2R} |N^{-1}\operatorname{Tr}(X W_n)|^2
               \le \frac{C_\delta}{\log N}\,\|X\|_{2,\mathrm{av}}^2.          \tag{B1}
\]
In fact (B1) holds when \(QX=\xi X\) with any unit scalar \(\xi\). Here \(|\cdot|\) denotes Euclidean length. The bound includes arbitrary integer powers \(X=U_N^m\). It uses no window in m.

For the actual **physical** coefficients \(\beta(HX)\), \(X\in Z_m\), put
\[
         a_n=N^{-1}\sum_{X\in Z_m}\beta(HX)\,e(n\cdot HX),
          \qquad e(t)=\exp(2\pi i t),\qquad m\asymp N .
\]
Then for every fixed \(A>0\),
\[
 \boxed{\displaystyle
    \sup_{1\le R\le A\sqrt N}\sum_{R\le |n|\le2R}|a_n|^2
                                 \le \frac{C_A}{\log N}.}                 \tag{B2}
\]
Constants in (B2) may depend on the compact Heisenberg clock band. By duality the **raw** physical sum against a trigonometric test of Fourier \(\ell^2\) norm at most one in one such annulus is \(O_A(N/\sqrt{\log N})\). A union of \(o(\log N)\) such annuli still gives \(o(N)\). For a full nonzero ball of radius R the squared estimate is only \(O_A((1+\log R)/\log N)\). In particular no decay is asserted by this estimate on the entire growing ball up to a fixed positive power of N. The zero frequency \(a_0\) is not bounded by these improvements.

## B2. Summable off-diagonal Gram blocks

Use the zero-character quantum-to-classical embedding of R5 and M, and the classical transfer \({\cal U}f=f\circ F^{-1}\). For fixed sufficiently small \(\kappa,\eta>0\), \(0\le j\le\kappa\log N\), and band radii \(1\le R\le N^\eta\), the entire band compression of \(Q^j\) differs in operator norm by \(O(N^{-c})\) from the classical one. Here radii up to a fixed multiple of R are included. Indeed for a unit band input, the reference classical orbit including the intermediate kick has \(H^a\) norms \(\le C_a^{j+1}(1+R)^a\) by the chain rule. The metaplectic wrap costs \(O(N^{-a}\|f\|_{H^a})\) since it is exact away from frequencies \(\ge cN\), and the kick comparison of R5 costs \(O(N^{-2}\|f\|_{H^3}+N^{1-a}\|f\|_{H^a})\). The latter bound uses the fixed finite-shift generator, interior cubic sine error, and the fixed-width window seam layer. Unitarity telescopes these estimates; take \(a=10\) and small \(\kappa,\eta\). Negative j follow by adjoints.

For the nonconstant compression use R15 with Gaussian width \(C_0 R\) for a fixed sufficiently large \(C_0\), **subtracting the constant before undoing the Gaussian weights**. The positively weighted sum of squared Fourier entries over all nonzero input and output frequencies is exactly the area-product kernel integral minus 1. Indeed the untwisted kernel is its own positive periodization and the only entry involving a zero frequency is the constant-constant entry, equal to 1. Area-product mixing as in R15 therefore bounds this weighted sum by \(C R^6 e^{-c'|j|}\), and on the desired band the weight is bounded below by a positive constant. Thus for any projection P onto a subset of the nonzero band,
\[
          \|P Q^j P\|\le C R^3 e^{-c'|j|/2}+C N^{-c}.                      \tag{B3}
\]

We next use the exact high-frequency dynamics. Put \(u_\pm=n_q\pm n_p/\sqrt2,\ r=\max(|u_+|,|u_-|)\), and take the forward cone \(|u_+|\ge |u_-|\) and its backward complement. The metaplectic step sends these two coordinates to \(\lambda u_+,\lambda^{-1}u_-\), \(\lambda=3+2\sqrt2\), before modular reduction. For a set in the forward cone with \(L\le r\le U\le N/100\), \(L\ge1\), applying Q lands in the forward cone at \(5L\le r\le7U\) up to operator-norm leakage \(Ce^{-cL}\). In the backward cone the same holds for \(Q^*\).

For detail use E (E3). A term with k shifts in the kick expansion is a weighted permutation per sequence of shifts. On input radius r for the entire step, every Euclidean frequency **during the kick** is bounded by \(20(r+k)\), including after reduction, and the per-shift multiplier is bounded by \(10^4\tau |g_n|(r+k)\). Exclude the paths with \(k>10^{-4}r\) on each input column. Their total operator norm is \(O(e^{-c L})\): for a fixed sequence restricted to such columns bound \(r<10^4 k\), use the resulting uniform multiplier bound and the permutation norm, sum using \(\sum|g_n|\le6/5\), divide by \(k!\), then sum \(k>10^{-4}L\). The good paths have shift displacement in each \(u_\pm\) at most \(.002r\) before any subsequent inverse linear map, and no wraps since all coordinates stay below \(12r<N/2\). Thus in the expanding cone the expanding component ends between \(5r\) and \(7r\) in modulus and dominates the other; do the kick first in reverse time. This proves both claims.

Take now an r-annulus \([R,2R]\), split into the two cones with projections \(P_\pm\). For \(1\le R\le C N^{1-\delta}\) choose \(q=\lfloor c_\delta\log N\rfloor\) with \(c_\delta>0\) small enough that \(2R\,7^q<N/100\) and \(q\le\kappa\log N\). Iterating the previous propagation by projections to the successively enlarged allowed sets and using unitarity gives
\[
       \|P_+ Q^j P_+\|+\|P_- (Q^*)^j P_-\|
            \le C\sum_{i<j} e^{-c\,5^i R}\le C'e^{-cR},
                     \qquad 1\le j\le q .                                 \tag{B4}
\]
The allowed output sets are disjoint from the original annulus at every positive j. By adjoints either time direction works in these compressed bounds.

For \(R>N^\eta\), (B4) is summable over j through q with bounded total. For \(R\le N^\eta\) use (B4) up to \(C_1\log(2R)\) and then (B3); the row sum is bounded uniformly since \(e^{-cR}\log(2R)\) is bounded and \(C_1\) can be fixed large. The block Gram of the q isometries \(Q^j\) restricted to either one of the two projected subspaces, \(0\le j<q\), consequently has operator norm \(O(1)\). Bessel against X gives \(q\|P_\pm X\|_{2,\mathrm{av}}^2\le C\|X\|_{2,\mathrm{av}}^2\) when \(QX=\xi X\), \(|\xi|=1\). The Euclidean and r radii are equivalent, so a Euclidean annulus is covered by a bounded number of these annuli. Tiny nonzero radii \(r<1\) in the lowest Euclidean annulus are covered directly by (B3) at bounded R with the same Gram argument. Reversing n to identify the trace coefficient proves (B1).

## B3. Factor out the carrier before using any Wiener norm

To prove (B2) take a single **unsmoothed** Weyl insertion \(W_n\) at date zero in R6 on one copy. Denote its exact sector coefficient by \(\beta^n(X)\), so \(\beta^0(X)=\beta(HX)\). Use the phase convention of the uninserted trace. The translation has every required fixed-N displacement moment. By R6, for each character \(\chi\) of \(Z_m\),
\[
         b_{n,\chi}=N^{-1}\sum_X\chi(X)\beta^n(X)
\]
is, up to a unit scalar, the normalized trace of the corresponding unitary return times \(W_n\) on that fibre. In particular, on any index set \({\cal I}\) with distinct residues modulo N,
\[
                  \sum_{n\in{\cal I}} |b_{n,\chi}|^2\le1 .                 \tag{B5}
\]
This is ordinary Bessel for the Weyl basis on the single fixed return fibre. Therefore, if \(D_n(X)\) are arbitrary varying weights,
\[
 \left\|\left(N^{-1}\sum_X\beta^n(X)D_n(X)\right)_{n\in{\cal I}}\right\|_2
                 \le \sum_\chi\sup_{n\in{\cal I}}|\widehat D_n(\chi)| .   \tag{B6}
\]
The order of summation and supremum matters. For an analytic family \(D(\nu,\cdot)\) on a fixed complex polydisc of radius \(2M\), bounded by B in the Wiener norm, the right side with \(D_n=D(\sqrt h\,n,\cdot)\), \(|\sqrt h\,n|\le M\), is at most \(4B\) by the Taylor series in two variables and Cauchy's bound in Wiener norm. If \(D(0,\cdot)=0\), one gains \(O_M(\max |\sqrt h\,n|)\) for a smaller set of frequencies. All statements also apply to families on the full bare torus restricted to \(Z_m\), since restriction contracts Wiener norm.

Write \(s=\sqrt h,\ \nu=(\nu_1,\nu_2)=s n\), and \({\cal S}\) for the generating function of R7. At the physical base \(x=HX=(q,p)\), let \(F x=(Q,P')\), \(E_x=(Q,q)\); then \(p=-{\cal S}_q(E_x)\). Write \(E_x+s\zeta\) for the deformed edge, with \(\zeta=(1-i)(y',y)\) on the straight part of W's contour. Divide the inserted edge kernel by the **carrier** \(e(n\cdot x)\) before taking any spatial norms. In R7 this replaces the amplitude by \(B_h(E_x+s\zeta-2\pi s\nu_2 e_q)\), where \(e_q\) shifts the second edge variable, and leaves the additional exponential \(e^{i\Psi}\) with
\[
 \Psi=2\pi\nu_1\zeta_q-2\pi^2\nu_1\nu_2
       -\frac{2\pi\nu_2}{s}\int_0^1
       [ {\cal S}_q(E_x+s\zeta-2\pi t s\nu_2 e_q)
                     -{\cal S}_q(E_x)]\,dt .                               \tag{B7}
\]
This identity follows by integrating the q-shift in R7; the formal scaled variable \(\nu\) may now be continued to any **fixed** complex polydisc for all sufficiently small s. The formula is periodic in the physical base even for noninteger \(\nu/s\), since the affine deck change of \({\cal S}_q\) cancels in the difference and the amplitude has the same deck law as the uninserted one. No noninteger-frequency trace identity is needed.

Denote the divided transverse kernel by \(K_s^\nu\) with the same scalar normalization as W. On each fixed polydisc it is analytic in \(\nu\) and
\[
  K_s^\nu=K_0^\nu+O_M(s),\qquad
  K_0^\nu=K_0\,\exp\{i[2\pi\nu_1\zeta_q-2\pi^2\nu_1\nu_2
      -2\pi\nu_2 {\cal S}''_{q,\bullet}(E_x)\zeta
      +2\pi^2\nu_2^2 {\cal S}_{qq}(E_x)]\}                                  \tag{B8}
\]
in the bare Wiener norm with trace-class values. The formula for \(K_0^\nu\) is **pointwise kernel multiplication** on the straight contour. Indeed on W's fixed physical strip \(|\Psi|\le C_M(1+|\zeta|)\) by the bounded Hessian. On the straight region (B7) differs from its displayed limit by \(O_M(s(1+|\zeta|)^2)\), with the same type of bound for the needed scaled derivatives. The shifted amplitude differs from its leading value by \(O_M(s(1+|\zeta|))\). The Gaussian coercivity in W dominates every polynomial times \(e^{C_M(1+|\zeta|)}\) there. On the saturated tails the same extra factor is absorbed by \(\exp(-.4a\max(|y|,|y'|)/s)\) for W's fixed \(a=10^{-5}\), since \(|\zeta|\le C\max(|y|,|y'|)\). The fixed-derivative trace-class estimate GC (4.2) and W's strip pullback now give (B8), uniformly and analytically on fixed polydiscs. Neither this estimate nor its error has a factor \(e^{C|n|}\).

## B4. Gaussian inversion is uniform through \(A\sqrt N\)

Use W's right and left sections \(E_s,\ell_s\), normalized by \(\ell_s E_s=1\), leading scalar \(\gamma_s\), and complementary operators. The notation for a section is unrelated to the base edge \(E_x\). On \(Z_m\), replacing one kernel in the exact cyclic product gives the exact identity
\[
       \beta^n(X)=\beta(HX)e(n\cdot HX)\,C_{s,m}(\nu,X).
\]
Here \(C_{s,m}\) is the ratio of cyclic transverse traces with \(K_s^\nu\) at date zero to the uninserted trace. By (W4), (B8), and graph contraction at s and zero,
\[
       C_{s,m}(\nu,X)=
       C_*(\nu,X)+O_M(s+.22^{m-1}),\qquad
       C_*=\ell_0(LX)\,(K_0^\nu(X)/\gamma_0(X))\, E_0(X) .                  \tag{B9}
\]
All errors are analytic in fixed \(\nu\)-polydiscs in Wiener norm. In fact the normalized product on the other \(m-1\) dates consists of the endpoint rank-one section plus a tail of norm at most \(.22^{m-1}\); the denominator after division by the product of scalars is \(1+O(.22^m)\). Sections at s differ by \(O(s)\) from those at zero in this algebra, by W's contraction. The formula also defines \(C_{0,m}\) by the trace at parameter zero with scaled insertion retained.

Let \(P_2(\nu,X)\) be the homogeneous quadratic Taylor term of \(C_*\) in \(\nu\) at zero. Then
\[
 C_{s,m}=\exp(P_2)+O_M(s+.22^{m-1}),\qquad
 C_{s,m}^{-1}=\exp(-P_2)+O_M(s+.22^{m-1}).                                  \tag{B10}
\]
To see the first identity, at each real periodic base the uninserted zero-parameter product trace is a convergent centered Gaussian integral in the m real transverse coordinates with negative definite exponent, up to its amplitude constants. The real-part coercivity is that of W, and at parameter zero (straight contour) the Hessians are real. Formula (B8) adds a linear form in these coordinates linear in \(\nu\), and a constant quadratic in \(\nu\). Integrating the Gaussian and dividing by the uninserted value gives exactly the exponential of a homogeneous quadratic. Its quadratic exponent equals the quadratic Taylor term of \(C_{0,m}\). By (B9) and Cauchy, that term differs from \(P_2\) by \(O_M(.22^{m-1})\) in the finite-group Wiener norm. Exponentiation gives the first identity. The second follows by Neumann inversion around the explicit inverse \(\exp(-P_2)\) on any fixed polydisc. This argument does not require pointwise bounds to imply Wiener inversion or a convergence rate for a finite-section Wiener lemma. All families in (B10) are bounded in the required norms uniformly on each fixed polydisc. At \(\nu=0\) the inverse equals 1 exactly.

For \(1\le R\le N^{1/5}\), (B6) and (B10) show that the vector \((a_n)\) on the annulus differs from \((b_{n,1})\), the trivial-character vector, by \(O(sR)\) in \(\ell^2\). This and (B1) already prove (B2) there. The same reasoning gives an \(O(sR)\) error on any ball \(R=o(\sqrt N)\), without a dimension factor. To keep the full logarithmic saving at the top scale we next use the locality of \(P_2\).

## B5. Uniform probe insertion near the central mark

For a finitely supported string \(\ell=(\ell_j)_{j\in\mathbb Z}\) of integer pairs put
\[
  g_\ell(X)=\prod_j e(\ell_j\cdot H L^j X),\qquad
  d(\ell)=\sum_j|\ell_j|_1,\quad r(\ell)=\max_{\ell_j\ne0}|j|,\quad r(0)=0 .
\]
By C §C8 specialized to a single copy, \(\exp(-P_2)\) has a local expansion
\[
  \exp(-P_2(\nu,X))=\sum_\ell c_\ell(\nu)g_\ell(X),\qquad
    \sum_\ell \sup_{|\nu|\le M}|c_\ell(\nu)|
                e^{\delta_0(d(\ell)+r(\ell))}\le C_M                        \tag{B11}
\]
with some \(\delta_0>2\pi\|H-\mathrm{id}\|_{\mathcal A}\) fixed (use \(10^{-8}\) from C8). Indeed, before restriction to a trajectory the zero-parameter kernels and graphs of (B9) lie in the independent-date algebra of C8. Its proof uses the fixed one-date analytic strip, the Gaussian perturbation estimate and contraction in the norm weighted by the total harmonic degree and maximum date radius. The quadratic Taylor coefficients of \(K_0^\nu\) are a Gaussian times polynomials with analytic bounded coefficients on that same strip, so lie in the algebra by the same argument. Apply its bounded contractions and fixed shift to obtain \(P_2\), then the algebra exponential. The supremum inside the sum follows either from the power series in the quadratic polynomial with coefficient norms or Cauchy at a larger radius. Evaluation at \(X\in Z_m\) changes the Wiener norm per monomial by at most \(e^{2\pi\|H-\mathrm{id}\|_{\mathcal A}d(\ell)}\). This proves the assertion also for negative dates interpreted modulo m.

Set \(K=\lceil C_2\log\log N\rceil\) with a sufficiently large **fixed** \(C_2\). In the representation
\[
 a_n=N^{-1}\sum_X\beta^n(X) C_{s,m}^{-1}(s n,X)
\]
use (B10) and then (B11) truncated at \(d(\ell)+r(\ell)\le K\). By (B6) the total error in the annular \(\ell^2\) norm is \(O_M(s+(\log N)^{-2})\), taking \(M>2A\). The truncated scalar coefficients have sum of suprema \(O_M(1)\). Thus it suffices to bound, uniformly over those strings, the annular vector
\[
                   N^{-1}\sum_X\beta^n(X)g_\ell(X).                         \tag{B12}
\]

In (B12) insert actual Weyl probes at the nearby dates, with frequency \(n+\ell_0\) at date zero and \(\ell_j\) at the others. The resulting unweighted trace divided by N on the zero-character fibre differs from (B12) in annular \(\ell^2\) norm by \(O_M(s e^{C_M K})\). Here is the verification. In the transverse trace with all physical carriers removed, the central kernel changes from \(K_s^\nu\) to \(K_s^{\nu+s\ell_0}\) and each other affected kernel from \(K_s^0\) to \(K_s^{s\ell_j}\). Each change is \(O_M(s|\ell_j|)\) on a fixed enlarged polydisc by (B8) and Cauchy. After normalization by the uninserted leading scalars, the unmodified complementary arc has bounded operator norm by W4; every other factor in the window of length \(2K+1\) has bounded trace-class norm. Telescoping and dividing by the normalized uninserted trace gives a difference \(O_M(s e^{C_M K})\) in the ratio (B9), in Wiener norm and holomorphically in \(\nu\). Multiply this difference by the inverse in (B10) and by \(g_\ell\), costing at most \(C_M e^{C K}\). Thus the original difference is \(\beta^n\) times an analytic weight of norm \(O_M(s e^{C_M K})\); apply (B6). Exact inserted traces are R6 with unsmoothed finite Weyl frequencies and the same common scalar as the original amplitudes.

## B6. Finite-side unitary words do not spend the annular saving

It remains to estimate the inserted vector just obtained, for \(N^{1/5}\le R\le A\sqrt N\). By cyclically placing the central insertion at the end of the trace the matrix expression is, up to a common scalar,
\[
                 N^{-1}\operatorname{Tr}
                        (P U_N^m P' W_{n+\ell_0}).                         \tag{B13}
\]
Here P and \(P'\) are unitary products of at most \(2K\) factors \(Q^j W_l\), \(|j|\le K,\ |l|\le K\), independent of n. Indeed one may pull the first K dated insertions through their short adjacent powers to one end and the last K to the other, leaving the undisturbed power \(U_N^m\) between them.

In operator norm each such factor is within \(O(N^{-1/2})\) of a Weyl polynomial of frequencies \(\le N^{1/10}\), uniformly. Use the two-direction fixed-derivative Weyl estimate of C §C2, before anti-Wick smoothing. The single-step error is \(O(N^{-2}\|f\|_{C^8})\); the iterated symbols through \(|j|\le K\) have \(C^8\)-norm at most \(C^{K+1}(1+K)^8=N^{o(1)}\). The same estimate in reverse follows by applying the forward estimate to the inverse pullback. The absolute Fourier tail beyond \(N^{1/10}\) is \(O(N^{-6/10+o(1)})\) by summing the \(C^8\) bound in dimension two. Replace P and \(P'\) by the resulting products. Their operator norms are \(\le1+o(1)\), their frequency radii are at most \(2K N^{1/10}\), and the replacement costs \(O(K N^{-1/2})\) in the vector \(\ell^2\) norm by Weyl orthogonality and normalized Hilbert–Schmidt domination by the operator norm.

The remaining projection in (B13) uses only the frequencies of \(U_N^m\) in \([R/2,3R]\): the shifts from the two products and \(\ell_0\) total \(o(R)\), and the output is deep inside the square window, so no remote wrap contributes. By (B1), the normalized Hilbert–Schmidt norm of this portion of \(U_N^m\) is \(O(1/\sqrt{\log N})\). Multiplication on its two sides costs at most \(1+o(1)\) in that norm, **not** the growing Fourier \(\ell^1\) norms of the products. Orthogonality gives the same bound for (B13). This finishes (B2).

The bound concerns a single square-root frequency annulus, or another bounded number of dyadic layers, even for all clocks in the Heisenberg band. It does not estimate the original scalar trace, give a bound at every individual phase-space point, or prove a microscopic spectral law.
